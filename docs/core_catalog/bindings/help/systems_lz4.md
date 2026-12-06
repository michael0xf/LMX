# systems:lz4 — method reference

Pinned source version: `v1.11.1`. License: BSD-2-Clause.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

<a id="method-capi_90399fc52058e896"></a>
## `LZ4F_cctx_size`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `cctx` | `const LZ4F_cctx *` | Parameter of the source C declaration. |

```c
LZ4FLIB_STATIC_API size_t LZ4F_cctx_size ( const LZ4F_cctx * cctx )
```

Context size inspection : v1.11.0+ These functions return the total memory footprint of the provided context.

**Native result:** `size_t`.

**Call shape:**

```lm2
archive\lz4\LZ4F_cctx_size(cctx := input_cctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lz4frame.h:902](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L902) · [lz4frame.h:905](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L905)


<a id="method-capi_2e464b35b2defd0e"></a>
## `LZ4F_compressBegin`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `cctx` | `LZ4F_cctx *` | Parameter of the source C declaration. |
| `dstBuffer` | `void *` | Parameter of the source C declaration. |
| `dstCapacity` | `size_t` | Parameter of the source C declaration. |
| `prefsPtr` | `const LZ4F_preferences_t *` | Parameter of the source C declaration. |

```c
LZ4FLIB_API size_t LZ4F_compressBegin ( LZ4F_cctx * cctx , void * dstBuffer , size_t dstCapacity , const LZ4F_preferences_t * prefsPtr )
```

will write the frame header into dstBuffer. Success is guaranteed when dstCapacity >= LZ4F_HEADER_SIZE_MAX bytes. Actual header size is between LZ4F_HEADER_SIZE_MIN and LZ4F_HEADER_SIZE_MAX, depending on preferences, and only this size is required. Arguments are validated first : rejecting them (ex: dstCapacity too small) doesn't modify `cctx`, so that a frame in progress continues. Other failures (ex: allocation) invalidate it (see LZ4F_compressUpdate()). `prefsPtr` is optional : NULL can be provided to set all preferences to default.

**Result:** : number of bytes written into dstBuffer for the header
or an error code (which can be tested using LZ4F_isError())

**Call shape:**

```lm2
archive\lz4\LZ4F_compressBegin(cctx := input_cctx; dstBuffer := input_dstBuffer; dstCapacity := input_dstCapacity; prefsPtr := input_prefsPtr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lz4frame.h:375](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L375) · [lz4frame.h:386](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L386)


<a id="method-capi_6e734cddaa8451e5"></a>
## `LZ4F_compressBegin_usingCDict`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `cctx` | `LZ4F_cctx *` | Parameter of the source C declaration. |
| `dstBuffer` | `void *` | Parameter of the source C declaration. |
| `dstCapacity` | `size_t` | Parameter of the source C declaration. |
| `cdict` | `const LZ4F_CDict *` | Parameter of the source C declaration. |
| `prefsPtr` | `const LZ4F_preferences_t *` | Parameter of the source C declaration. |

```c
LZ4FLIB_API size_t LZ4F_compressBegin_usingCDict ( LZ4F_cctx * cctx , void * dstBuffer , size_t dstCapacity , const LZ4F_CDict * cdict , const LZ4F_preferences_t * prefsPtr )
```

stable since v1.10 Inits streaming dictionary compression, and writes the frame header into dstBuffer. Success is guaranteed when @dstCapacity >= LZ4F_HEADER_SIZE_MAX bytes (see LZ4F_compressBegin()). is optional : one may provide NULL as argument, note however that it's the only way to insert a @dictID in the frame header. must outlive the compression session.

**Result:** : number of bytes written into dstBuffer for the header,
or an error code, which can be tested using LZ4F_isError().

**Call shape:**

```lm2
archive\lz4\LZ4F_compressBegin_usingCDict(cctx := input_cctx; dstBuffer := input_dstBuffer; dstCapacity := input_dstCapacity; cdict := input_cdict; prefsPtr := input_prefsPtr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lz4frame.h:731](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L731) · [lz4frame.h:740](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L740)


<a id="method-capi_bf973f07b73f3eb5"></a>
## `LZ4F_compressBegin_usingDict`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `cctx` | `LZ4F_cctx *` | Parameter of the source C declaration. |
| `dstBuffer` | `void *` | Parameter of the source C declaration. |
| `dstCapacity` | `size_t` | Parameter of the source C declaration. |
| `dictBuffer` | `const void *` | Parameter of the source C declaration. |
| `dictSize` | `size_t` | Parameter of the source C declaration. |
| `prefsPtr` | `const LZ4F_preferences_t *` | Parameter of the source C declaration. |

```c
LZ4FLIB_API size_t LZ4F_compressBegin_usingDict ( LZ4F_cctx * cctx , void * dstBuffer , size_t dstCapacity , const void * dictBuffer , size_t dictSize , const LZ4F_preferences_t * prefsPtr )
```

stable since v1.10 Inits dictionary compression streaming, and writes the frame header into dstBuffer. Success is guaranteed when @dstCapacity >= LZ4F_HEADER_SIZE_MAX bytes (see LZ4F_compressBegin()). is optional : one may provide NULL as argument, however, it's the only way to provide dictID in the frame header. must outlive the compression session.

**Result:** : number of bytes written into dstBuffer for the header,
or an error code (which can be tested using LZ4F_isError())
With independent blocks, each block uses the dictionary, as with a CDict (LZ4F_compressBegin_usingCDict()),
also with linked blocks when nbWorkers >= 1 (multi-threaded compression).
Linked blocks with nbWorkers == 0 employ the dictionary as history, preceding the first block.
The dictionary is digested at each frame start, for its compression level : faster than LZ4F_createCDict(),
but less thoroughly at fast levels (frames can be slightly larger than with a CDict, or smaller at level 2).
To compress multiple frames, prefer a CDict.

**Call shape:**

```lm2
archive\lz4\LZ4F_compressBegin_usingDict(cctx := input_cctx; dstBuffer := input_dstBuffer; dstCapacity := input_dstCapacity; dictBuffer := input_dictBuffer; dictSize := input_dictSize; prefsPtr := input_prefsPtr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lz4frame.h:656](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L656) · [lz4frame.h:672](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L672)


<a id="method-capi_6d7e0d1c4c02c5e9"></a>
## `LZ4F_compressBound`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `srcSize` | `size_t` | Parameter of the source C declaration. |
| `prefsPtr` | `const LZ4F_preferences_t *` | Parameter of the source C declaration. |

```c
LZ4FLIB_API size_t LZ4F_compressBound ( size_t srcSize , const LZ4F_preferences_t * prefsPtr )
```

Provides minimum dstCapacity required to guarantee success of LZ4F_compressUpdate(), given a srcSize and preferences, for a worst case scenario. Smaller capacities are allowed, but then the operation may fail. When srcSize==0, LZ4F_compressBound() provides a dstCapacity for LZ4F_flush() and LZ4F_compressEnd() instead : in single-threaded mode, their output remains strictly below it, so that a single invocation completes them ; with nbWorkers >= 1, each invocation emits at least one job, see LZ4F_preferences_t.nbWorkers. Note that the result is only valid for a single invocation of LZ4F_compressUpdate(). When invoking LZ4F_compressUpdate() multiple times, if the output buffer is gradually filled up instead of emptied and re-used from its start, one must check if there is enough remaining capacity before each invocation, using LZ4F_compressBound().

LZ4F_compressBound() :

**Result:** is always the same for a srcSize and prefsPtr.
prefsPtr is optional : when NULL is provided, preferences will be set to cover worst case scenario.
tech details :
if automatic flushing is not enabled, counts (srcSize / blockSize + 1) blocks, stored uncompressed :
internal buffer might already be filled by up to (blockSize-1) bytes, emitted as a separate partial block
when switching between compressed and uncompressed input, or remaining from an incomplete LZ4F_flush().
With nbWorkers >= 1 (and no autoFlush), jobs replace blocks : it counts ceil(srcSize / jobSize) jobs (1 job if srcSize == 0),
see LZ4F_preferences_t.nbWorkers.
It also includes frame footer (ending + checksum), since it might be generated by LZ4F_compressEnd().
doesn't include frame header, as it was already generated by LZ4F_compressBegin().

minimum capacity of dstBuffer for a given srcSize to handle worst case scenario.
LZ4F_preferences_t structure is optional : if NULL, preferences will be set to cover worst case scenario.
This function cannot fail.

**Call shape:**

```lm2
archive\lz4\LZ4F_compressBound(srcSize := input_srcSize; prefsPtr := input_prefsPtr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lz4frame.c:1123](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.c#L1123) · [lz4frame.h:390](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L390) · [lz4frame.h:412](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L412)


<a id="method-capi_956619cc8a84e6e8"></a>
## `LZ4F_compressEnd`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `cctx` | `LZ4F_cctx *` | Parameter of the source C declaration. |
| `dstBuffer` | `void *` | Parameter of the source C declaration. |
| `dstCapacity` | `size_t` | Parameter of the source C declaration. |
| `cOptPtr` | `const LZ4F_compressOptions_t *` | Parameter of the source C declaration. |

```c
LZ4FLIB_API size_t LZ4F_compressEnd ( LZ4F_cctx * cctx , void * dstBuffer , size_t dstCapacity , const LZ4F_compressOptions_t * cOptPtr )
```

To properly finish an LZ4 frame, invoke LZ4F_compressEnd(). It will flush whatever data remained within `cctx` (like LZ4_flush()) and properly finalize the frame, with an endMark and a checksum. Each invocation fills dstBuffer, or completes the frame (v1.11.0+) : while it returns dstCapacity, output may remain : invoke LZ4F_compressEnd() again, with any dstCapacity. In single-threaded mode, a single invocation completes the frame when dstCapacity >= LZ4F_compressBound(0, prefsPtr). Until completion, only LZ4F_compressEnd() can continue the frame (LZ4F_compressBegin() abandons it). `cOptPtr` is optional : NULL can be provided, in which case all options will be set to default.

LZ4F_compressEnd() :
When you want to properly finish the compressed frame, just call LZ4F_compressEnd().
It will flush whatever data remained within compressionContext (like LZ4_flush())
but also properly finalize the frame, with an endMark and an (optional) checksum.
The invocation fills @dstBuffer, or completes the frame :
as long as it returns @dstCapacity, output may remain : invoke LZ4F_compressEnd() again.
LZ4F_compressOptions_t structure is optional : you can provide NULL as argument.

**Result:** : nb of bytes written into dstBuffer,
or an error code if it fails (which can be tested using LZ4F_isError())
dstCapacity == 0 is rejected (LZ4F_ERROR_dstCapacity_tooSmall), without modifying the frame.
Once completed, or after an error, `cctx` is available again for another compression task.

**Call shape:**

```lm2
archive\lz4\LZ4F_compressEnd(cctx := input_cctx; dstBuffer := input_dstBuffer; dstCapacity := input_dstCapacity; cOptPtr := input_cOptPtr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lz4frame.c:2645](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.c#L2645) · [lz4frame.h:452](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L452) · [lz4frame.h:466](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L466)


<a id="method-capi_4c9e983d4377eba2"></a>
## `LZ4F_compressFrame`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dstBuffer` | `void *` | Parameter of the source C declaration. |
| `dstCapacity` | `size_t` | Parameter of the source C declaration. |
| `srcBuffer` | `const void *` | Parameter of the source C declaration. |
| `srcSize` | `size_t` | Parameter of the source C declaration. |
| `preferencesPtr` | `const LZ4F_preferences_t *` | Parameter of the source C declaration. |

```c
LZ4FLIB_API size_t LZ4F_compressFrame ( void * dstBuffer , size_t dstCapacity , const void * srcBuffer , size_t srcSize , const LZ4F_preferences_t * preferencesPtr )
```

Compress srcBuffer content into an LZ4-compressed frame. It's a one shot operation, all input content is consumed, and all output is generated.

Note : it's a stateless operation (no LZ4F_cctx state needed).
In order to reduce load on the allocator, LZ4F_compressFrame(), by default,
uses the stack to allocate space for the compression state and some table.
If this usage of the stack is too much for your application,
consider compiling `lz4frame.c` with compile-time macro LZ4F_HEAPMODE set to 1 instead.
All state allocations will use the Heap.
It also means each invocation of LZ4F_compressFrame() will trigger several internal alloc/free invocations.
Multi-threaded compression (preferencesPtr->nbWorkers >= 1) also allocates worker threads, states and job buffers.

Success is guaranteed when @dstCapacity >= LZ4F_compressFrameBound(srcSize, preferencesPtr).
A smaller @dstCapacity is allowed : compression is attempted,
and fails with LZ4F_ERROR_dstCapacity_tooSmall if the frame doesn't fit.
is optional : one can provide NULL, in which case all preferences are set to default.

LZ4F_compressFrame() :
Compress an entire srcBuffer into a valid LZ4 frame, in a single step.
Success is guaranteed when dstCapacity >= LZ4F_compressFrameBound(srcSize, preferencesPtr).
Otherwise, compression fails with dstCapacity_tooSmall if the frame doesn't fit.
The LZ4F_preferences_t structure is optional : you can provide NULL as argument. All preferences will be set to default.

**Result:** : number of bytes written into dstBuffer.
or an error code if it fails (can be tested using LZ4F_isError())

**Call shape:**

```lm2
archive\lz4\LZ4F_compressFrame(dstBuffer := input_dstBuffer; dstCapacity := input_dstCapacity; srcBuffer := input_srcBuffer; srcSize := input_srcSize; preferencesPtr := input_preferencesPtr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lz4frame.c:641](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.c#L641) · [lz4frame.h:264](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L264) · [lz4frame.h:284](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L284)


<a id="method-capi_edec6f0d099544d1"></a>
## `LZ4F_compressFrameBound`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `srcSize` | `size_t` | Parameter of the source C declaration. |
| `preferencesPtr` | `const LZ4F_preferences_t *` | Parameter of the source C declaration. |

```c
LZ4FLIB_API size_t LZ4F_compressFrameBound ( size_t srcSize , const LZ4F_preferences_t * preferencesPtr )
```

Returns the maximum possible compressed size with LZ4F_compressFrame() given srcSize and preferences. `preferencesPtr` is optional. It can be replaced by NULL, in which case, the function will assume default preferences. Note : this result is only usable with LZ4F_compressFrame(). It may also be relevant to LZ4F_compressUpdate() _only if_ no flush() operation is ever performed.

**Native result:** `size_t`.

**Call shape:**

```lm2
archive\lz4\LZ4F_compressFrameBound(srcSize := input_srcSize; preferencesPtr := input_preferencesPtr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lz4frame.h:288](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L288) · [lz4frame.h:294](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L294)


<a id="method-capi_315fd6294166b280"></a>
## `LZ4F_compressFrame_usingCDict`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `cctx` | `LZ4F_cctx *` | Parameter of the source C declaration. |
| `dst` | `void *` | Parameter of the source C declaration. |
| `dstCapacity` | `size_t` | Parameter of the source C declaration. |
| `src` | `const void *` | Parameter of the source C declaration. |
| `srcSize` | `size_t` | Parameter of the source C declaration. |
| `cdict` | `const LZ4F_CDict *` | Parameter of the source C declaration. |
| `preferencesPtr` | `const LZ4F_preferences_t *` | Parameter of the source C declaration. |

```c
LZ4FLIB_API size_t LZ4F_compressFrame_usingCDict ( LZ4F_cctx * cctx , void * dst , size_t dstCapacity , const void * src , size_t srcSize , const LZ4F_CDict * cdict , const LZ4F_preferences_t * preferencesPtr )
```

stable since v1.10 Compress an entire srcBuffer into a valid LZ4 frame using a digested Dictionary. must point to a context created by LZ4F_createCompressionContext(). If @cdict==NULL, compress without a dictionary. Success is guaranteed when @dstCapacity >= LZ4F_compressFrameBound(srcSize, preferencesPtr). A smaller @dstCapacity is allowed : compression is attempted, and fails with LZ4F_ERROR_dstCapacity_tooSmall if the frame doesn't fit. The LZ4F_preferences_t structure is optional : one may provide NULL as argument, but it's not recommended, as it's the only way to provide @dictID in the frame header.

LZ4F_compressFrame_usingCDict() :
Compress srcBuffer using a dictionary, in a single step.
cdict can be NULL, in which case, no dictionary is used.
Success is guaranteed when dstCapacity >= LZ4F_compressFrameBound(srcSize, preferencesPtr).
Otherwise, compression fails with dstCapacity_tooSmall if the frame doesn't fit.
The LZ4F_preferences_t structure is optional : you may provide NULL as argument,
however, it's the only way to provide a dictID, so it's not recommended.

**Result:** : number of bytes written into dstBuffer.
or an error code if it fails (can be tested using LZ4F_isError())
Note: for larger inputs generating multiple independent blocks,
this entry point uses the dictionary for each block.

: number of bytes written into dstBuffer,
or an error code if it fails (can be tested using LZ4F_isError())

**Call shape:**

```lm2
archive\lz4\LZ4F_compressFrame_usingCDict(cctx := input_cctx; dst := input_dst; dstCapacity := input_dstCapacity; src := input_src; srcSize := input_srcSize; cdict := input_cdict; preferencesPtr := input_preferencesPtr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lz4frame.c:570](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.c#L570) · [lz4frame.h:711](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L711) · [lz4frame.h:725](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L725)


<a id="method-capi_5b4eef8c2c74fc46"></a>
## `LZ4F_compressUpdate`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `cctx` | `LZ4F_cctx *` | Parameter of the source C declaration. |
| `dstBuffer` | `void *` | Parameter of the source C declaration. |
| `dstCapacity` | `size_t` | Parameter of the source C declaration. |
| `srcBuffer` | `const void *` | Parameter of the source C declaration. |
| `srcSize` | `size_t` | Parameter of the source C declaration. |
| `cOptPtr` | `const LZ4F_compressOptions_t *` | Parameter of the source C declaration. |

```c
LZ4FLIB_API size_t LZ4F_compressUpdate ( LZ4F_cctx * cctx , void * dstBuffer , size_t dstCapacity , const void * srcBuffer , size_t srcSize , const LZ4F_compressOptions_t * cOptPtr )
```

LZ4F_compressUpdate() can be called repetitively to compress as much data as necessary. Success is guaranteed when dstCapacity >= LZ4F_compressBound(srcSize, prefsPtr). A smaller dstCapacity is allowed : compression is attempted, and fails with LZ4F_ERROR_dstCapacity_tooSmall if the output doesn't fit. After an error, the frame is invalidated : it can't be continued, and subsequent operations fail, until a new frame is started with LZ4F_compressBegin(). With cOptPtr->uncompressed == 1 (v1.11.0+), src is stored as uncompressed blocks instead. A switch between compressed and uncompressed input first flushes buffered data, as a separate block. With linked blocks, in single-threaded mode, blocks compressed after uncompressed input don't reference anything before them (compression ratio can be slightly lower). `cOptPtr` is optional : NULL can be provided, in which case all options are set to default.

LZ4F_compressUpdate() :
LZ4F_compressUpdate() can be called repetitively to compress as much data as necessary.
When successful, the function always entirely consumes @srcBuffer.
src data is either buffered or compressed into @dstBuffer.
With @compressOptionsPtr->uncompressed == 1, src data is stored as uncompressed blocks instead.
With linked blocks, blocks compressed next don't reference data preceding them (single-threaded mode),
or reference the uncompressed data (multi-threaded mode, see LZ4F_compressJob()).
A switch between compressed and uncompressed input first flushes buffered data.
Success is guaranteed when @dstCapacity >= LZ4F_compressBound(srcSize, preferencesPtr).
Otherwise, the operation fails with dstCapacity_tooSmall if its output doesn't fit.
is optional : provide NULL to mean "default".

**Result:** : number of bytes written into `dstBuffer` (it can be zero, meaning input data was just buffered).
or an error code if it fails (which can be tested using LZ4F_isError())

: the number of bytes written into dstBuffer. It can be zero, meaning input data was just buffered.
or an error code if it fails (which can be tested using LZ4F_isError())
After an error, the frame is invalidated, and must be restarted with LZ4F_compressBegin().

**Call shape:**

```lm2
archive\lz4\LZ4F_compressUpdate(cctx := input_cctx; dstBuffer := input_dstBuffer; dstCapacity := input_dstCapacity; srcBuffer := input_srcBuffer; srcSize := input_srcSize; cOptPtr := input_cOptPtr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lz4frame.c:2523](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.c#L2523) · [lz4frame.h:414](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L414) · [lz4frame.h:429](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L429)


<a id="method-capi_519ff7bfd8138dc3"></a>
## `LZ4F_compressionLevel_max`

### Arguments

No arguments.

```c
LZ4FLIB_API int LZ4F_compressionLevel_max ( void )
```

**Result:** maximum allowed compression level (currently: 12)

**Call shape:**

```lm2
archive\lz4\LZ4F_compressionLevel_max()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [lz4frame.h:297](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L297) · [lz4frame.h:300](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L300)


<a id="method-capi_3f7c1ab22daa31ba"></a>
## `LZ4F_createCDict`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dictBuffer` | `const void *` | Parameter of the source C declaration. |
| `dictSize` | `size_t` | Parameter of the source C declaration. |

```c
LZ4FLIB_API LZ4F_CDict * LZ4F_createCDict ( const void * dictBuffer , size_t dictSize )
```

stable since v1.10 When compressing multiple messages / blocks using the same dictionary, it's recommended to initialize it just once. LZ4_createCDict() will create a digested dictionary, ready to start future compression operations without startup delay. LZ4_CDict can be created once and shared by multiple threads concurrently, since its usage is read-only. can be released after LZ4_CDict creation, since its content is copied within CDict.

LZ4F_createCDict() :
When compressing multiple messages / blocks with the same dictionary, it's recommended to load it just once.
LZ4F_createCDict() will create a digested dictionary, ready to start future compression operations without startup delay.
LZ4F_CDict can be created once and shared by multiple threads concurrently, since its usage is read-only.
can be released after LZ4F_CDict creation, since its content is copied within CDict

**Result:** : digested dictionary for compression, or NULL if failed

**Call shape:**

```lm2
archive\lz4\LZ4F_createCDict(dictBuffer := input_dictBuffer; dictSize := input_dictSize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lz4frame.c:736](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.c#L736) · [lz4frame.h:703](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L703) · [lz4frame.h:708](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L708)


<a id="method-capi_2189444d6c02c9db"></a>
## `LZ4F_createCDict_advanced`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `customMem` | `LZ4F_CustomMem` | Parameter of the source C declaration. |
| `dictBuffer` | `const void *` | Parameter of the source C declaration. |
| `dictSize` | `size_t` | Parameter of the source C declaration. |

```c
LZ4FLIB_STATIC_API LZ4F_CDict * LZ4F_createCDict_advanced ( LZ4F_CustomMem customMem , const void * dictBuffer , size_t dictSize )
```

-*************************************************** Dictionary compression ***************************************************

**Native result:** `LZ4F_CDict *`.

**Call shape:**

```lm2
archive\lz4\LZ4F_createCDict_advanced(customMem := input_customMem; dictBuffer := input_dictBuffer; dictSize := input_dictSize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lz4frame.c:694](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.c#L694) · [lz4frame.h:900](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L900)


<a id="method-capi_5f4bfc960aab214d"></a>
## `LZ4F_createCompressionContext`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `cctxPtr` | `LZ4F_cctx * *` | Parameter of the source C declaration. |
| `version` | `unsigned` | Parameter of the source C declaration. |

```c
LZ4FLIB_API LZ4F_errorCode_t LZ4F_createCompressionContext ( LZ4F_cctx * * cctxPtr , unsigned version )
```

The first thing to do is to create a compressionContext object, which will keep track of operation state during streaming compression. This is achieved using LZ4F_createCompressionContext(), which takes as argument a version, and a pointer to LZ4F_cctx*, to write the resulting pointer into. provided MUST be LZ4F_VERSION. It is intended to track potential version mismatch, notably when using DLL. The function provides a pointer to a fully allocated LZ4F_cctx object. MUST be != NULL. If @return != zero, context creation failed. A created compression context can be employed multiple times for consecutive streaming operations. Once all streaming compression jobs are completed, the state object can be released using LZ4F_freeCompressionContext(). Note1 : LZ4F_freeCompressionContext() is always successful. Its return value can be ignored. Note2 : LZ4F_freeCompressionContext() works fine with NULL input pointers (do nothing).

LZ4F_createCompressionContext() :
The first thing to do is to create a compressionContext object, which will be used in all compression operations.
This is achieved using LZ4F_createCompressionContext(), which takes as argument a version and an LZ4F_preferences_t structure.
The version provided MUST be LZ4F_VERSION. It is intended to track potential incompatible differences between different binaries.
The function will provide a pointer to an allocated LZ4F_compressionContext_t object.
If the result LZ4F_errorCode_t is not OK_NoError, there was an error during context creation.
Object can release its memory using LZ4F_freeCompressionContext();

**Native result:** `LZ4F_errorCode_t`.

**Call shape:**

```lm2
archive\lz4\LZ4F_createCompressionContext(cctxPtr := input_cctxPtr; version := input_version)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lz4frame.c:776](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.c#L776) · [lz4frame.h:339](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L339) · [lz4frame.h:354](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L354)


<a id="method-capi_cc52dedfe58be919"></a>
## `LZ4F_createCompressionContext_advanced`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `customMem` | `LZ4F_CustomMem` | Parameter of the source C declaration. |
| `version` | `unsigned` | Parameter of the source C declaration. |

```c
LZ4FLIB_STATIC_API LZ4F_cctx * LZ4F_createCompressionContext_advanced ( LZ4F_CustomMem customMem , unsigned version )
```

-********************************* Advanced compression functions *********************************

**Native result:** `LZ4F_cctx *`.

**Call shape:**

```lm2
archive\lz4\LZ4F_createCompressionContext_advanced(customMem := input_customMem; version := input_version)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lz4frame.c:758](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.c#L758) · [lz4frame.h:898](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L898)


<a id="method-capi_8b2d0118f6b5ca8a"></a>
## `LZ4F_createDecompressionContext`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dctxPtr` | `LZ4F_dctx * *` | Parameter of the source C declaration. |
| `version` | `unsigned` | Parameter of the source C declaration. |

```c
LZ4FLIB_API LZ4F_errorCode_t LZ4F_createDecompressionContext ( LZ4F_dctx * * dctxPtr , unsigned version )
```

Create an LZ4F_dctx object, to track all decompression operations. provided MUST be LZ4F_VERSION. MUST be valid. The function fills @dctxPtr with the value of a pointer to an allocated and initialized LZ4F_dctx object. The @return is an errorCode, which can be tested using LZ4F_isError(). dctx memory can be released using LZ4F_freeDecompressionContext(); Result of LZ4F_freeDecompressionContext() indicates current state of decompressionContext when being released. That is, it should be == 0 if decompression has been completed fully and correctly.

LZ4F_createDecompressionContext() :
Create a decompressionContext object, which will track all decompression operations.
Provides a pointer to a fully allocated and initialized LZ4F_decompressionContext object.
Object can later be released using LZ4F_freeDecompressionContext().

**Result:** : if != 0, there was an error during context creation.

**Call shape:**

```lm2
archive\lz4\LZ4F_createDecompressionContext(dctxPtr := input_dctxPtr; version := input_version)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lz4frame.c:2764](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.c#L2764) · [lz4frame.h:490](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L490) · [lz4frame.h:500](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L500)


<a id="method-capi_1576e5d628e1ea65"></a>
## `LZ4F_createDecompressionContext_advanced`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `customMem` | `LZ4F_CustomMem` | Parameter of the source C declaration. |
| `version` | `unsigned` | Parameter of the source C declaration. |

```c
LZ4FLIB_STATIC_API LZ4F_dctx * LZ4F_createDecompressionContext_advanced ( LZ4F_CustomMem customMem , unsigned version )
```

**Native result:** `LZ4F_dctx *`.

**Call shape:**

```lm2
archive\lz4\LZ4F_createDecompressionContext_advanced(customMem := input_customMem; version := input_version)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lz4frame.h:899](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L899)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_19025645f5c9748a"></a>
## `LZ4F_dctx_size`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dctx` | `const LZ4F_dctx *` | Parameter of the source C declaration. |

```c
LZ4FLIB_STATIC_API size_t LZ4F_dctx_size ( const LZ4F_dctx * dctx )
```

**Native result:** `size_t`.

**Call shape:**

```lm2
archive\lz4\LZ4F_dctx_size(dctx := input_dctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lz4frame.h:906](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L906)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_682724a25a80e59f"></a>
## `LZ4F_decompress`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dctx` | `LZ4F_dctx *` | [in] A valid decompression context created by LZ4F_createDecompressionContext(). |
| `dstBuffer` | `void *` | [out] Destination buffer for decompressed bytes. May change between calls. |
| `dstSizePtr` | `size_t *` | [in,out] In: capacity of `dstBuffer` in bytes. Out: number of bytes written (<= input value). |
| `srcBuffer` | `const void *` | [in] Source buffer containing (more) compressed data. May point to the middle of a larger buffer. |
| `srcSizePtr` | `size_t *` | [in,out] In: number of available bytes in `srcBuffer.` Out: number of bytes consumed (<= input value). |
| `dOptPtr` | `const LZ4F_decompressOptions_t *` | Parameter of the source C declaration. |

```c
LZ4FLIB_API size_t LZ4F_decompress ( LZ4F_dctx * dctx , void * dstBuffer , size_t * dstSizePtr , const void * srcBuffer , size_t * srcSizePtr , const LZ4F_decompressOptions_t * dOptPtr )
```

Incrementally decompresses an LZ4 frame into user-provided buffers.

Call repeatedly until the return value is 0 (frame fully decoded) or an error is reported.
On each call, the function consumes up to *srcSizePtr bytes from `srcBuffer` and
produces up to *dstSizePtr bytes into `dstBuffer.` It updates both size pointers with
the actual number of bytes consumed/produced. There is no separate flush step.

Typical loop:
- Provide whatever input you have and an available output buffer.
- Read how much input was consumed and how much output was produced.
- Use the returned value as a hint for how many source bytes are ideal next time.

dstBuffer contents in [0, *dstSizePtr) are decompressed data.
The content checksum, if present, is only verified at the end of the frame (return 0).

LZ4F_decompress() :
Call this function repetitively to regenerate compressed data in srcBuffer.
The function will attempt to decode up to *srcSizePtr bytes from srcBuffer
into dstBuffer of capacity *dstSizePtr.

The number of bytes regenerated into dstBuffer will be provided within *dstSizePtr (necessarily <= original value).

The number of bytes effectively read from srcBuffer will be provided within *srcSizePtr (necessarily <= original value).
If number of bytes read is < number of bytes provided, then decompression operation is not complete.
Remaining data will have to be presented again in a subsequent invocation.

The function result is an hint of the better srcSize to use for next call to LZ4F_decompress.
Schematically, it's the size of the current (or remaining) compressed block + header of next block.
Respecting the hint provides a small boost to performance, since it allows less buffer shuffling.
Note that this is just a hint, and it's always possible to any srcSize value.
When a frame is fully decoded, @return will be 0.
If decompression failed, @return is an error code which can be tested using LZ4F_isError().

**Result:** See @retval cases.
>0  Hint (in bytes) for how many source bytes are ideal to provide on the next call.
This also indicates the current frame is not yet complete: the decompressor
expects more input, or may require additional output space to make progress.
User can always pass any amount of input; this value is only a performance hint.
The hint always extends up to the end of next block header (endMark included),
or up to the end of frame once endMark is consumed. Hence, providing exactly the hinted
amount of input stops decoding right after a block header, which locates block starts
(see LZ4F_resumeFrame() in the static section).
0   The current frame is fully decoded. If *srcSizePtr is less than the provided value,
the unconsumed tail is the start of another frame (if any).
error  An error code; test with LZ4F_isError(ret). The size pointers still report
the bytes consumed and produced before the error, but produced bytes may be invalid.
After an error, dctx is not resumable: call LZ4F_resetDecompressionContext() before reusing it.

pre: `dctx` is a valid state created by LZ4F_createDecompressionContext().
post: *srcSizePtr and *dstSizePtr are updated with the actual bytes consumed/produced.
note: The function may not consume all provided input on each call. Always check *srcSizePtr.
Present any unconsumed source bytes again on the next call.
note: `dstBuffer` content is overwritten; it does not need to be stable across calls.
note: After finishing a frame (return==0), you may immediately start feeding the next frame
into the same `dctx` (optionally, one can use LZ4F_resetDecompressionContext()).

warning: If you called LZ4F_getFrameInfo() beforehand, you must advance `srcBuffer` and
decrease *srcSizePtr by the number of bytes it consumed (the frame header). Failing
to do so can cause decompression failure or, worse, silent corruption.

see: LZ4F_getFrameInfo(), LZ4F_isError(), LZ4F_resetDecompressionContext(),
LZ4F_createDecompressionContext(), LZ4F_freeDecompressionContext()

**Call shape:**

```lm2
archive\lz4\LZ4F_decompress(dctx := input_dctx; dstBuffer := input_dstBuffer; dstSizePtr := input_dstSizePtr; srcBuffer := input_srcBuffer; srcSizePtr := input_srcSizePtr; dOptPtr := input_dOptPtr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lz4frame.c:3152](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.c#L3152) · [lz4frame.h:571](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L571) · [lz4frame.h:625](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L625)


<a id="method-capi_06a5c94488ccffbb"></a>
## `LZ4F_decompress_usingDict`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dctxPtr` | `LZ4F_dctx *` | Parameter of the source C declaration. |
| `dstBuffer` | `void *` | Parameter of the source C declaration. |
| `dstSizePtr` | `size_t *` | Parameter of the source C declaration. |
| `srcBuffer` | `const void *` | Parameter of the source C declaration. |
| `srcSizePtr` | `size_t *` | Parameter of the source C declaration. |
| `dict` | `const void *` | Parameter of the source C declaration. |
| `dictSize` | `size_t` | Parameter of the source C declaration. |
| `decompressOptionsPtr` | `const LZ4F_decompressOptions_t *` | Parameter of the source C declaration. |

```c
LZ4FLIB_API size_t LZ4F_decompress_usingDict ( LZ4F_dctx * dctxPtr , void * dstBuffer , size_t * dstSizePtr , const void * srcBuffer , size_t * srcSizePtr , const void * dict , size_t dictSize , const LZ4F_decompressOptions_t * decompressOptionsPtr )
```

stable since v1.10 Same as LZ4F_decompress(), using a predefined dictionary. Dictionary is used "in place", without any preprocessing. * It must remain accessible throughout the entire frame decoding.

LZ4F_decompress_usingDict() :
Same as LZ4F_decompress(), using a predefined dictionary.
Dictionary is used "in place", without any preprocessing.
It must remain accessible throughout the entire frame decoding.

**Native result:** `size_t`.

**Call shape:**

```lm2
archive\lz4\LZ4F_decompress_usingDict(dctxPtr := input_dctxPtr; dstBuffer := input_dstBuffer; dstSizePtr := input_dstSizePtr; srcBuffer := input_srcBuffer; srcSizePtr := input_srcSizePtr; dict := input_dict; dictSize := input_dictSize; decompressOptionsPtr := input_decompressOptionsPtr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lz4frame.c:3578](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.c#L3578) · [lz4frame.h:677](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L677) · [lz4frame.h:682](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L682)


<a id="method-capi_ec3c95732054f619"></a>
## `LZ4F_flush`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `cctx` | `LZ4F_cctx *` | Parameter of the source C declaration. |
| `dstBuffer` | `void *` | Parameter of the source C declaration. |
| `dstCapacity` | `size_t` | Parameter of the source C declaration. |
| `cOptPtr` | `const LZ4F_compressOptions_t *` | Parameter of the source C declaration. |

```c
LZ4FLIB_API size_t LZ4F_flush ( LZ4F_cctx * cctx , void * dstBuffer , size_t dstCapacity , const LZ4F_compressOptions_t * cOptPtr )
```

When data must be generated and sent immediately, without waiting for a block to be completely filled, it's possible to call LZ4_flush(). It will immediately compress any data buffered within cctx. Each invocation fills dstBuffer, or completes the flush (v1.11.0+) : while it returns dstCapacity, output may remain : invoke LZ4F_flush() again, with any dstCapacity. In single-threaded mode, a single invocation completes the flush when dstCapacity >= LZ4F_compressBound(0, prefsPtr). The first invocation compresses buffered input : after it returns, input is no longer read (see LZ4F_srcStableUntilFlush). LZ4F_compressUpdate() may follow an incomplete flush : remaining output comes first. `cOptPtr` is optional : it's possible to provide NULL, all options will be set to default.

LZ4F_flush() :
When compressed data must be sent immediately, without waiting for a block to be filled,
invoke LZ4F_flush(), which will immediately compress any remaining data stored within LZ4F_cctx.
The invocation fills @dstBuffer, or completes the flush :
as long as it returns @dstCapacity, output may remain : invoke LZ4F_flush() again.
The first invocation sets the flush point : input retained within cctx is compressed (all jobs completed).
The result of the function is the number of bytes written into dstBuffer.
It can be zero, this means there was no data left within LZ4F_cctx.
The function outputs an error code if it fails (can be tested using LZ4F_isError())
A single invocation completes the flush when dstCapacity >= LZ4F_compressBound(0, preferencesPtr).
dstCapacity == 0 is rejected (dstCapacity_tooSmall) when there is something to flush, without modifying the frame.
LZ4F_compressOptions_t* is optional : NULL is a valid argument.

**Result:** : nb of bytes written into dstBuffer (can be zero, when there is no data stored within cctx)
or an error code if it fails (which can be tested using LZ4F_isError())
dstCapacity == 0 is rejected (LZ4F_ERROR_dstCapacity_tooSmall) when output remains, without modifying the frame.
LZ4F_flush() requires a frame in progress.

**Call shape:**

```lm2
archive\lz4\LZ4F_flush(cctx := input_cctx; dstBuffer := input_dstBuffer; dstCapacity := input_dstCapacity; cOptPtr := input_cOptPtr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lz4frame.c:2606](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.c#L2606) · [lz4frame.h:434](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L434) · [lz4frame.h:448](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L448)


<a id="method-capi_87a1ab23603124d8"></a>
## `LZ4F_freeCDict`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `CDict` | `LZ4F_CDict *` | Parameter of the source C declaration. |

```c
LZ4FLIB_API void LZ4F_freeCDict ( LZ4F_CDict * CDict )
```

**Native result:** `void`.

**Call shape:**

```lm2
archive\lz4\LZ4F_freeCDict(CDict := input_CDict)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lz4frame.h:709](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L709)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f5c52f591f5cb304"></a>
## `LZ4F_freeCompressionContext`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `cctx` | `LZ4F_cctx *` | Parameter of the source C declaration. |

```c
LZ4FLIB_API LZ4F_errorCode_t LZ4F_freeCompressionContext ( LZ4F_cctx * cctx )
```

**Native result:** `LZ4F_errorCode_t`.

**Call shape:**

```lm2
archive\lz4\LZ4F_freeCompressionContext(cctx := input_cctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lz4frame.h:355](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L355)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_350600653c9f475d"></a>
## `LZ4F_freeDecompressionContext`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dctx` | `LZ4F_dctx *` | Parameter of the source C declaration. |

```c
LZ4FLIB_API LZ4F_errorCode_t LZ4F_freeDecompressionContext ( LZ4F_dctx * dctx )
```

**Native result:** `LZ4F_errorCode_t`.

**Call shape:**

```lm2
archive\lz4\LZ4F_freeDecompressionContext(dctx := input_dctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lz4frame.h:501](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L501)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b5fdfcd9b267dfe1"></a>
## `LZ4F_getBlockSize`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `blockSizeID` | `LZ4F_blockSizeID_t` | Parameter of the source C declaration. |

```c
LZ4FLIB_STATIC_API size_t LZ4F_getBlockSize ( LZ4F_blockSizeID_t blockSizeID )
```

**Result:** , in scalar format (size_t),
the maximum block size associated with @blockSizeID,
or an error code (can be tested using LZ4F_isError()) if @blockSizeID is invalid.

**Call shape:**

```lm2
archive\lz4\LZ4F_getBlockSize(blockSizeID := input_blockSizeID)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lz4frame.h:821](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L821) · [lz4frame.h:826](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L826)


<a id="method-capi_9d8371761afd7873"></a>
## `LZ4F_getErrorCode`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `functionResult` | `size_t` | Parameter of the source C declaration. |

```c
LZ4FLIB_STATIC_API LZ4F_errorCodes LZ4F_getErrorCode ( size_t functionResult )
```

former name, kept for compatibility

**Native result:** `LZ4F_errorCodes`.

**Call shape:**

```lm2
archive\lz4\LZ4F_getErrorCode(functionResult := input_functionResult)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lz4frame.h:812](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L812) · [lz4frame.h:815](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L815)


<a id="method-capi_d0700752777414d1"></a>
## `LZ4F_getErrorName`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `code` | `LZ4F_errorCode_t` | Parameter of the source C declaration. |

```c
LZ4FLIB_API const char * LZ4F_getErrorName ( LZ4F_errorCode_t code )
```

< return error code string; for debugging

**Native result:** `const char *`.

**Call shape:**

```lm2
archive\lz4\LZ4F_getErrorName(code := input_code)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lz4frame.h:120](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L120) · [lz4frame.h:120](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L120)


<a id="method-capi_81734c5f1e7c9f60"></a>
## `LZ4F_getFrameInfo`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dctx` | `LZ4F_dctx *` | Parameter of the source C declaration. |
| `frameInfoPtr` | `LZ4F_frameInfo_t *` | Parameter of the source C declaration. |
| `srcBuffer` | `const void *` | Parameter of the source C declaration. |
| `srcSizePtr` | `size_t *` | Parameter of the source C declaration. |

```c
LZ4FLIB_API size_t LZ4F_getFrameInfo ( LZ4F_dctx * dctx , LZ4F_frameInfo_t * frameInfoPtr , const void * srcBuffer , size_t * srcSizePtr )
```

This function extracts frame parameters (max blockSize, dictID, etc.). Its usage is optional: user can also invoke LZ4F_decompress() directly.

Extracted information will fill an existing LZ4F_frameInfo_t structure.
This can be useful for allocation and dictionary identification purposes.

LZ4F_getFrameInfo() can work in the following situations :

1) At the beginning of a new frame, before any invocation of LZ4F_decompress().
It will decode header from `srcBuffer`,
consuming the header and starting the decoding process.

Input size must be large enough to contain the full frame header.
Frame header size can be known beforehand by LZ4F_headerSize().
Frame header size is variable, but is guaranteed to be >= LZ4F_HEADER_SIZE_MIN bytes,
and not more than <= LZ4F_HEADER_SIZE_MAX bytes.
Hence, blindly providing LZ4F_HEADER_SIZE_MAX bytes or more will always work.
It's allowed to provide more input data than the header size,
LZ4F_getFrameInfo() will only consume the header.

If input size is not large enough,
aka if it's smaller than header size,
function will fail and return an error code.

2) After decoding has been started,
it's possible to invoke LZ4F_getFrameInfo() anytime
to extract already decoded frame parameters stored within dctx.

Note that, if decoding has barely started,
and not yet read enough information to decode the header,
LZ4F_getFrameInfo() will fail.

The number of bytes consumed from srcBuffer will be updated in *srcSizePtr (necessarily <= original value).
LZ4F_getFrameInfo() only consumes bytes when decoding has not yet started,
and when decoding the header has been successful.
Decompression must then resume from (srcBuffer + *srcSizePtr).

LZ4F_getFrameInfo() :
This function extracts frame parameters (max blockSize, frame checksum, etc.).
Usage is optional. Objective is to provide relevant information for allocation purposes.
This function works in 2 situations :
- At the beginning of a new frame, in which case it will decode this information from `srcBuffer`, and start the decoding process.
Amount of input data provided must be large enough to successfully decode the frame header.
A header size is variable, but is guaranteed to be <= LZ4F_HEADER_SIZE_MAX bytes. It's possible to provide more input data than this minimum.
- After decoding has been started. In which case, no input is read, frame parameters are extracted from dctx.
The number of bytes consumed from srcBuffer will be updated within *srcSizePtr (necessarily <= original value).
Decompression must resume from (srcBuffer + *srcSizePtr).

**Result:** : a hint about how many srcSize bytes LZ4F_decompress() expects for next call,
or an error code which can be tested using LZ4F_isError().
note 1 : in case of error, dctx is not modified. Decoding operation can resume from beginning safely.
note 2 : frame parameters are *copied into* an already allocated LZ4F_frameInfo_t structure.

: an hint about how many srcSize bytes LZ4F_decompress() expects for next call,
or an error code which can be tested using LZ4F_isError()
note 1 : in case of error, dctx is not modified. Decoding operations can resume from where they stopped.
note 2 : frame parameters are *copied into* an already allocated LZ4F_frameInfo_t structure.

**Call shape:**

```lm2
archive\lz4\LZ4F_getFrameInfo(dctx := input_dctx; frameInfoPtr := input_frameInfoPtr; srcBuffer := input_srcBuffer; srcSizePtr := input_srcSizePtr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lz4frame.c:2946](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.c#L2946) · [lz4frame.h:523](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L523) · [lz4frame.h:567](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L567)


<a id="method-capi_4feb96acae0c09df"></a>
## `LZ4F_getMaxNbWorkers`

### Arguments

No arguments.

```c
LZ4FLIB_STATIC_API unsigned LZ4F_getMaxNbWorkers ( void )
```

v1.11.0+ (experimental, see LZ4F_preferences_t.nbWorkers)

**Result:** : the maximum nb of worker threads a compression context can employ :
0 when this library is compiled without multi-threading support (LZ4F_MULTITHREAD),
otherwise the cap applied to LZ4F_preferences_t.nbWorkers (1024, or 128 on 32-bit systems).

**Call shape:**

```lm2
archive\lz4\LZ4F_getMaxNbWorkers()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [lz4frame.h:828](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L828) · [lz4frame.h:833](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L833)


<a id="method-capi_6c992c810a9d4bf8"></a>
## `LZ4F_getVersion`

### Arguments

No arguments.

```c
LZ4FLIB_API unsigned LZ4F_getVersion ( void )
```

**Native result:** `unsigned`.

**Call shape:**

```lm2
archive\lz4\LZ4F_getVersion()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [lz4frame.h:337](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L337)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f89a1e927bcd6da3"></a>
## `LZ4F_headerSize`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `src` | `const void *` | Parameter of the source C declaration. |
| `srcSize` | `size_t` | Parameter of the source C declaration. |

```c
LZ4FLIB_API size_t LZ4F_headerSize ( const void * src , size_t srcSize )
```

v1.9.0+ Provide the header size of a frame starting at `src`. `srcSize` must be >= LZ4F_MIN_SIZE_TO_KNOW_HEADER_LENGTH, which is enough to decode the header length.

LZ4F_headerSize() :

**Result:** : size of frame header
or an error code, which can be tested using LZ4F_isError()
note : Frame header size is variable, but is guaranteed to be
>= LZ4F_HEADER_SIZE_MIN bytes, and <= LZ4F_HEADER_SIZE_MAX bytes.

: size of frame header
or an error code, which can be tested using LZ4F_isError()

**Call shape:**

```lm2
archive\lz4\LZ4F_headerSize(src := input_src; srcSize := input_srcSize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lz4frame.c:2916](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.c#L2916) · [lz4frame.h:512](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L512) · [lz4frame.h:521](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L521)


<a id="method-capi_961ebc4ec0dc51a1"></a>
## `LZ4F_isError`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `code` | `LZ4F_errorCode_t` | Parameter of the source C declaration. |

```c
LZ4FLIB_API unsigned LZ4F_isError ( LZ4F_errorCode_t code )
```

< tells when a function result is an error code

**Native result:** `unsigned`.

**Call shape:**

```lm2
archive\lz4\LZ4F_isError(code := input_code)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lz4frame.h:119](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L119) · [lz4frame.h:119](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L119)


<a id="method-capi_be6f4b92f91ba64e"></a>
## `LZ4F_read`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `lz4fRead` | `LZ4_readFile_t *` | Parameter of the source C declaration. |
| `buf` | `void *` | Parameter of the source C declaration. |
| `size` | `size_t` | Parameter of the source C declaration. |

```c
LZ4FLIB_STATIC_API size_t LZ4F_read ( LZ4_readFile_t * lz4fRead , void * buf , size_t size )
```

Read lz4file content to buffer. `lz4f` must use LZ4_readOpen to set first. `buf` read data buffer. `size` read data buffer size.

**Result:** : number of bytes read, 0 at end of file, or an error code (can be tested using LZ4F_isError()).
A file ending within a frame (truncated) is reported as an error (ERROR_io_read).
After a decoding error (corrupted data), it keeps returning that error, until a backward LZ4F_seek().

**Call shape:**

```lm2
archive\lz4\LZ4F_read(lz4fRead := input_lz4fRead; buf := input_buf; size := input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lz4file.h:74](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4file.h#L74) · [lz4file.h:83](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4file.h#L83)


<a id="method-capi_67cb41926cdfbb18"></a>
## `LZ4F_readClose`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `lz4fRead` | `LZ4_readFile_t *` | Parameter of the source C declaration. |

```c
LZ4FLIB_STATIC_API LZ4F_errorCode_t LZ4F_readClose ( LZ4_readFile_t * lz4fRead )
```

Close lz4file handle. `lz4f` must use LZ4_readOpen to set first.

**Native result:** `LZ4F_errorCode_t`.

**Call shape:**

```lm2
archive\lz4\LZ4F_readClose(lz4fRead := input_lz4fRead)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lz4file.h:104](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4file.h#L104) · [lz4file.h:108](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4file.h#L108)


<a id="method-capi_32e69b164d929bb7"></a>
## `LZ4F_readOpen`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `lz4fRead` | `LZ4_readFile_t * *` | Pointer to receive the read file handle. It is an OUT parameter, so its initial value is ignored and will be overwritten. Its value on exit is only valid if the function returns LZ4F_OK_NoError. On failure, it is set to NULL. |
| `fp` | `FILE *` | FILE* positioned at start of LZ4 file (binary mode). |

```c
LZ4FLIB_STATIC_API LZ4F_errorCode_t LZ4F_readOpen ( LZ4_readFile_t * * lz4fRead , FILE * fp )
```

Opens an LZ4 file for reading. Note that the FILE* handle `fp` must be opened in binary mode.

**Result:** LZ4F_OK_NoError on success, or error code on failure.
Can be tested with LZ4F_isError().

note: Must be closed with LZ4F_readClose() when done.

**Call shape:**

```lm2
archive\lz4\LZ4F_readOpen(lz4fRead := input_lz4fRead; fp := input_fp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lz4file.h:51](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4file.h#L51) · [lz4file.h:66](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4file.h#L66)


<a id="method-capi_027bf0813a7a4eb3"></a>
## `LZ4F_readOpen_advanced`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `lz4fRead` | `LZ4_readFile_t * *` | Parameter of the source C declaration. |
| `fp` | `FILE *` | Parameter of the source C declaration. |
| `customMem` | `LZ4F_CustomMem` | Parameter of the source C declaration. |

```c
LZ4FLIB_STATIC_API LZ4F_errorCode_t LZ4F_readOpen_advanced ( LZ4_readFile_t * * lz4fRead , FILE * fp , LZ4F_CustomMem customMem )
```

v1.11.0+ Same as LZ4F_readOpen(), with all allocations performed by @customMem : the handle, its buffers, and its decompression context, up to LZ4F_readClose().

**Native result:** `LZ4F_errorCode_t`.

**Call shape:**

```lm2
archive\lz4\LZ4F_readOpen_advanced(lz4fRead := input_lz4fRead; fp := input_fp; customMem := input_customMem)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lz4file.h:68](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4file.h#L68) · [lz4file.h:72](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4file.h#L72)


<a id="method-capi_832e0ca9a0a112cb"></a>
## `LZ4F_resetDecompressionContext`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dctx` | `LZ4F_dctx *` | Parameter of the source C declaration. |

```c
LZ4FLIB_API void LZ4F_resetDecompressionContext ( LZ4F_dctx * dctx )
```

added in v1.8.0 In case of an error, the context is left in "undefined" state. In which case, it's necessary to reset it, before re-using it. This method can also be used to abruptly stop any unfinished decompression, and start a new one using same context resources.

==---   Streaming Decompression operations   ---==

**Native result:** `void`.

**Call shape:**

```lm2
archive\lz4\LZ4F_resetDecompressionContext(dctx := input_dctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lz4frame.c:2803](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.c#L2803) · [lz4frame.h:631](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L631) · [lz4frame.h:636](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L636)


<a id="method-capi_50eaa9b6efe028c6"></a>
## `LZ4F_resumeFrame`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dctx` | `LZ4F_dctx *` | Parameter of the source C declaration. |
| `frameInfo` | `const LZ4F_frameInfo_t *` | Parameter of the source C declaration. |
| `decodedPos` | `unsigned long long` | Parameter of the source C declaration. |
| `dict` | `const void *` | Parameter of the source C declaration. |
| `dictSize` | `size_t` | Parameter of the source C declaration. |

```c
LZ4FLIB_STATIC_API size_t LZ4F_resumeFrame ( LZ4F_dctx * dctx , const LZ4F_frameInfo_t * frameInfo , unsigned long long decodedPos , const void * dict , size_t dictSize )
```

v1.11.0+ Prepares @dctx to decode a frame starting from one of its blocks, instead of from its beginning. Typical use case is random access, using information recorded during a previous decoding pass. Block starts can be located by providing LZ4F_decompress() with exactly the hinted amount of input : decoding then stops right after a block header (the block starts at the beginning of this header). : frame parameters, as provided by LZ4F_getFrameInfo(). : position of the block within the frame's decoded content. , @dictSize : data the block may refer to, which must be saved during the previous decoding pass : - linked blocks : a copy of the (up to) 64 KB decoded right before the block. When less than 64 KB were decoded, they must be preceded by the end of the frame's dictionary, if any. Saving 64 KB per resume point is the cost of random access within frames using linked blocks. - independent blocks : the frame's dictionary if any, or NULL. No history needed. must remain accessible until the end of the frame. Then, provide LZ4F_decompress() with compressed data starting at the block header. Block checksums and content size remain verified, but the content checksum, which covers the whole frame, is skipped. Any decoding in progress within @dctx is abandoned.

LZ4F_resumeFrame() :
see lz4frame.h (static section)

**Result:** : 0, or an error code (can be tested using LZ4F_isError())

**Call shape:**

```lm2
archive\lz4\LZ4F_resumeFrame(dctx := input_dctx; frameInfo := input_frameInfo; decodedPos := input_decodedPos; dict := input_dict; dictSize := input_dictSize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lz4frame.c:3598](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.c#L3598) · [lz4frame.h:850](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L850) · [lz4frame.h:870](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L870)


<a id="method-capi_66bf90bcd786c72d"></a>
## `LZ4F_seek`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `lz4fRead` | `LZ4_readFile_t *` | Parameter of the source C declaration. |
| `offset` | `long long` | Parameter of the source C declaration. |
| `origin` | `int` | Parameter of the source C declaration. |

```c
LZ4FLIB_STATIC_API LZ4F_errorCode_t LZ4F_seek ( LZ4_readFile_t * lz4fRead , long long offset , int origin )
```

v1.11.0+ Moves the reading position within decoded data, like fseek(). : SEEK_SET (from the beginning) or SEEK_CUR (from current position). SEEK_END is not supported. Seeking forward decodes and discards data up to the requested position. Seeking backward requires the FILE* to be seekable : decoding restarts from the closest preceding resume point, recorded automatically while reading : frame starts, and block starts within frames using independent blocks. Within frames using linked blocks, decoding restarts from the frame start : prefer independent blocks for files meant for random access.

**Result:** : 0 on success, or an error code (can be tested using LZ4F_isError()).
Seeking beyond the end of decoded data stops at the end, and returns an error.

**Call shape:**

```lm2
archive\lz4\LZ4F_seek(lz4fRead := input_lz4fRead; offset := input_offset; origin := input_origin)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lz4file.h:85](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4file.h#L85) · [lz4file.h:97](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4file.h#L97)


<a id="method-capi_c34335bc4eeab175"></a>
## `LZ4F_tell`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `lz4fRead` | `const LZ4_readFile_t *` | Parameter of the source C declaration. |

```c
LZ4FLIB_STATIC_API unsigned long long LZ4F_tell ( const LZ4_readFile_t * lz4fRead )
```

v1.11.0+

**Result:** : current reading position within decoded data.

**Call shape:**

```lm2
archive\lz4\LZ4F_tell(lz4fRead := input_lz4fRead)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lz4file.h:99](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4file.h#L99) · [lz4file.h:102](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4file.h#L102)


<a id="method-capi_cdd2c47964ea3cd7"></a>
## `LZ4F_uncompressedUpdate`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `cctx` | `LZ4F_cctx *` | Parameter of the source C declaration. |
| `dstBuffer` | `void *` | Parameter of the source C declaration. |
| `dstCapacity` | `size_t` | Parameter of the source C declaration. |
| `srcBuffer` | `const void *` | Parameter of the source C declaration. |
| `srcSize` | `size_t` | Parameter of the source C declaration. |
| `cOptPtr` | `const LZ4F_compressOptions_t *` | Parameter of the source C declaration. |

```c
LZ4F_DEPRECATED ( "use LZ4F_compressUpdate() with LZ4F_compressOptions_t.uncompressed instead" ) LZ4FLIB_STATIC_API size_t LZ4F_uncompressedUpdate ( LZ4F_cctx * cctx , void * dstBuffer , size_t dstCapacity , const void * srcBuffer , size_t srcSize , const LZ4F_compressOptions_t * cOptPtr )
```

deprecated LZ4F_compressUpdate() with option uncompressed.

**Native result:** `LZ4F_DEPRECATED ( "use LZ4F_compressUpdate() with LZ4F_compressOptions_t.uncompressed instead" ) size_t`.

**Call form:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

Source: [lz4frame.c:2551](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.c#L2551) · [lz4frame.h:841](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L841)


<a id="method-capi_f695ee67bdc6b0ed"></a>
## `LZ4F_write`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `lz4fWrite` | `LZ4_writeFile_t *` | Parameter of the source C declaration. |
| `buf` | `const void *` | Parameter of the source C declaration. |
| `size` | `size_t` | Parameter of the source C declaration. |

```c
LZ4FLIB_STATIC_API size_t LZ4F_write ( LZ4_writeFile_t * lz4fWrite , const void * buf , size_t size )
```

Write buffer to lz4file. `lz4f` must use LZ4F_writeOpen to set first. `buf` write data buffer. `size` write data buffer size.

**Native result:** `size_t`.

**Call shape:**

```lm2
archive\lz4\LZ4F_write(lz4fWrite := input_lz4fWrite; buf := input_buf; size := input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lz4file.h:136](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4file.h#L136) · [lz4file.h:142](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4file.h#L142)


<a id="method-capi_ca77e4e57f45a637"></a>
## `LZ4F_writeClose`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `lz4fWrite` | `LZ4_writeFile_t *` | Parameter of the source C declaration. |

```c
LZ4FLIB_STATIC_API LZ4F_errorCode_t LZ4F_writeClose ( LZ4_writeFile_t * lz4fWrite )
```

Close lz4file handle. `lz4f` must use LZ4F_writeOpen to set first.

**Result:** LZ4F_OK_NoError on success, or error code on failure,
including one from a previous LZ4F_write() : the frame is then incomplete.
Resources are released in all cases.

**Call shape:**

```lm2
archive\lz4\LZ4F_writeClose(lz4fWrite := input_lz4fWrite)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lz4file.h:144](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4file.h#L144) · [lz4file.h:151](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4file.h#L151)


<a id="method-capi_9f7c9d1543b4b367"></a>
## `LZ4F_writeOpen`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `lz4fWrite` | `LZ4_writeFile_t * *` | Pointer to receive the write file handle. It is an OUT parameter, so its initial value is ignored and will be overwritten. Its value on exit is only valid if the function returns LZ4F_OK_NoError. On failure, it is set to NULL. |
| `fp` | `FILE *` | FILE* positioned at start of LZ4 file (binary mode). |
| `prefsPtr` | `const LZ4F_preferences_t *` | Parameter of the source C declaration. |

```c
LZ4FLIB_STATIC_API LZ4F_errorCode_t LZ4F_writeOpen ( LZ4_writeFile_t * * lz4fWrite , FILE * fp , const LZ4F_preferences_t * prefsPtr )
```

Opens an LZ4 file for writing. Note that the FILE* handle `fp` must be opened in write binary mode.

**Result:** LZ4F_OK_NoError on success, or error code on failure.
Can be tested with LZ4F_isError().

note: Must be closed with LZ4F_writeClose() when done.

**Call shape:**

```lm2
archive\lz4\LZ4F_writeOpen(lz4fWrite := input_lz4fWrite; fp := input_fp; prefsPtr := input_prefsPtr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lz4file.h:112](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4file.h#L112) · [lz4file.h:127](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4file.h#L127)


<a id="method-capi_01133ac1c3853fb0"></a>
## `LZ4F_writeOpen_advanced`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `lz4fWrite` | `LZ4_writeFile_t * *` | Parameter of the source C declaration. |
| `fp` | `FILE *` | Parameter of the source C declaration. |
| `prefsPtr` | `const LZ4F_preferences_t *` | Parameter of the source C declaration. |
| `customMem` | `LZ4F_CustomMem` | Parameter of the source C declaration. |

```c
LZ4FLIB_STATIC_API LZ4F_errorCode_t LZ4F_writeOpen_advanced ( LZ4_writeFile_t * * lz4fWrite , FILE * fp , const LZ4F_preferences_t * prefsPtr , LZ4F_CustomMem customMem )
```

v1.11.0+ Same as LZ4F_writeOpen(), with all allocations performed by @customMem : the handle, its buffer, and its compression context, up to LZ4F_writeClose().

**Native result:** `LZ4F_errorCode_t`.

**Call shape:**

```lm2
archive\lz4\LZ4F_writeOpen_advanced(lz4fWrite := input_lz4fWrite; fp := input_fp; prefsPtr := input_prefsPtr; customMem := input_customMem)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lz4file.h:129](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4file.h#L129) · [lz4file.h:133](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4file.h#L133)


<a id="method-capi_827d28a166c98c79"></a>
## `LZ4_attach_HC_dictionary`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `working_stream` | `LZ4_streamHC_t *` | Parameter of the source C declaration. |
| `dictionary_stream` | `const LZ4_streamHC_t *` | Parameter of the source C declaration. |

```c
LZ4LIB_API void LZ4_attach_HC_dictionary ( LZ4_streamHC_t * working_stream , const LZ4_streamHC_t * dictionary_stream )
```

stable since v1.10.0 This API allows for the efficient re-use of a static dictionary many times.

Rather than re-loading the dictionary buffer into a working context before
each compression, or copying a pre-loaded dictionary's LZ4_streamHC_t into a
working LZ4_streamHC_t, this function introduces a no-copy setup mechanism,
in which the working stream references the dictionary stream in-place.

Several assumptions are made about the state of the dictionary stream.
Currently, only streams which have been prepared by LZ4_loadDictHC() should
be expected to work.

Alternatively, the provided dictionary stream pointer may be NULL, in which
case any existing dictionary stream is unset.

A dictionary should only be attached to a stream without any history (i.e.,
a stream that has just been reset).

The dictionary will remain attached to the working stream only for the
current stream session. Calls to LZ4_resetStreamHC_fast() or LZ4_initStreamHC()
will remove the dictionary context association from the working stream. The dictionary
stream (and source buffer) must remain in-place / accessible / unchanged
through the lifetime of the stream session.

**Native result:** `void`.

**Call shape:**

```lm2
archive\lz4\attach_HC_dictionary(working_stream := input_working_stream; dictionary_stream := input_dictionary_stream)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lz4hc.h:191](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4hc.h#L191) · [lz4hc.h:216](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4hc.h#L216)


<a id="method-capi_dffbd32229c9d603"></a>
## `LZ4_attach_dictionary`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `workingStream` | `LZ4_stream_t *` | Parameter of the source C declaration. |
| `dictionaryStream` | `const LZ4_stream_t *` | Parameter of the source C declaration. |

```c
LZ4LIB_API void LZ4_attach_dictionary ( LZ4_stream_t * workingStream , const LZ4_stream_t * dictionaryStream )
```

stable since v1.10.0

This allows efficient re-use of a static dictionary multiple times.

Rather than re-loading the dictionary buffer into a working context before
each compression, or copying a pre-loaded dictionary's LZ4_stream_t into a
working LZ4_stream_t, this function introduces a no-copy setup mechanism,
in which the working stream references @dictionaryStream in-place.

Several assumptions are made about the state of @dictionaryStream.
Currently, only states which have been prepared by LZ4_loadDict() or
LZ4_loadDictSlow() should be expected to work.

Alternatively, the provided @dictionaryStream may be NULL,
in which case any existing dictionary stream is unset.

If a dictionary is provided, it replaces any pre-existing stream history.
The dictionary contents are the only history that can be referenced and
logically immediately precede the data compressed in the first subsequent
compression call.

The dictionary will only remain attached to the working stream through the
first compression call, at the end of which it is cleared.
stream (and source buffer) must remain in-place / accessible / unchanged
through the completion of the compression session.

Note: there is no equivalent LZ4_attach_*() method on the decompression side
because there is no initialization cost, hence no need to share the cost across multiple sessions.
To decompress LZ4 blocks using dictionary, attached or not,
just employ the regular LZ4_setStreamDecode() for streaming,
or the stateless LZ4_decompress_safe_usingDict() for one-shot decompression.

**Native result:** `void`.

**Call shape:**

```lm2
archive\lz4\attach_dictionary(workingStream := input_workingStream; dictionaryStream := input_dictionaryStream)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lz4.h:391](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L391) · [lz4.h:424](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L424)


<a id="method-capi_0ee85d15bc2c0093"></a>
## `LZ4_compressBound`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `inputSize` | `int` | max supported value is LZ4_MAX_INPUT_SIZE |

```c
LZ4LIB_API int LZ4_compressBound ( int inputSize )
```

Provides the maximum size that LZ4 compression may output in a "worst case" scenario (input data not compressible) This function is primarily useful for memory allocation purposes (destination buffer size). Macro LZ4_COMPRESSBOUND() is also provided for compilation-time evaluation (stack memory allocation for example). Note that LZ4_compress_default() compresses faster when dstCapacity is >= LZ4_compressBound(srcSize)

**Result:** maximum output size in a "worst case" scenario
or 0, if input size is incorrect (too large or negative)

**LMX example:**

```lm2
archive\lz4\compressBound(0)
```

Source-grounded example from the component help. Expected result: 16. Execution: NOT_RUN.

**Call shape:**

```lm2
archive\lz4\compressBound(inputSize := input_inputSize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lz4.h:224](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L224) · [lz4.h:233](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L233)


<a id="method-capi_5cf766a8517df0ea"></a>
## `LZ4_compress_HC`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `src` | `const char *` | Parameter of the source C declaration. |
| `dst` | `char *` | Parameter of the source C declaration. |
| `srcSize` | `int` | Parameter of the source C declaration. |
| `dstCapacity` | `int` | Parameter of the source C declaration. |
| `compressionLevel` | `int` | Parameter of the source C declaration. |

```c
LZ4LIB_API int LZ4_compress_HC ( const char * src , char * dst , int srcSize , int dstCapacity , int compressionLevel )
```

Compress data from `src` into `dst`, using the powerful but slower "HC" algorithm. `dst` must be already allocated. Compression is guaranteed to succeed if `dstCapacity >= LZ4_compressBound(srcSize)` (see "lz4.h") Max supported `srcSize` value is LZ4_MAX_INPUT_SIZE (see "lz4.h") `compressionLevel` : any value between 1 and LZ4HC_CLEVEL_MAX will work. Levels 1 and 2 are identical : the fastest HC mode (since v1.10.0). Levels 3 to 9 trade speed for ratio (LZ4HC_CLEVEL_DEFAULT is 9). Levels from LZ4HC_CLEVEL_OPT_MIN (10) use the optimal parser, the slowest. Values < 1 select LZ4HC_CLEVEL_DEFAULT. Values > LZ4HC_CLEVEL_MAX behave the same as LZ4HC_CLEVEL_MAX.

**Result:** : the number of bytes written into 'dst'
or 0 if compression fails.

**Call shape:**

```lm2
archive\lz4\compress_HC(src := input_src; dst := input_dst; srcSize := input_srcSize; dstCapacity := input_dstCapacity; compressionLevel := input_compressionLevel)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lz4hc.h:55](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4hc.h#L55) · [lz4hc.h:69](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4hc.h#L69)


<a id="method-capi_a4504e2aa87b25fe"></a>
## `LZ4_compress_HC_continue`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `streamHCPtr` | `LZ4_streamHC_t *` | Parameter of the source C declaration. |
| `src` | `const char *` | Parameter of the source C declaration. |
| `dst` | `char *` | Parameter of the source C declaration. |
| `srcSize` | `int` | Parameter of the source C declaration. |
| `maxDstSize` | `int` | Parameter of the source C declaration. |

```c
LZ4LIB_API int LZ4_compress_HC_continue ( LZ4_streamHC_t * streamHCPtr , const char * src , char * dst , int srcSize , int maxDstSize )
```

**Native result:** `int`.

**Call shape:**

```lm2
archive\lz4\compress_HC_continue(streamHCPtr := input_streamHCPtr; src := input_src; dst := input_dst; srcSize := input_srcSize; maxDstSize := input_maxDstSize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lz4hc.h:163](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4hc.h#L163)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_2ecfc1ead01a8e0b"></a>
## `LZ4_compress_HC_continue_destSize`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `LZ4_streamHCPtr` | `LZ4_streamHC_t *` | Parameter of the source C declaration. |
| `src` | `const char *` | Parameter of the source C declaration. |
| `dst` | `char *` | Parameter of the source C declaration. |
| `srcSizePtr` | `int *` | Parameter of the source C declaration. |
| `targetDstSize` | `int` | Parameter of the source C declaration. |

```c
LZ4LIB_API int LZ4_compress_HC_continue_destSize ( LZ4_streamHC_t * LZ4_streamHCPtr , const char * src , char * dst , int * srcSizePtr , int targetDstSize )
```

v1.9.0+ Similar to LZ4_compress_HC_continue(), but will read as much data as possible from `src` to fit into `targetDstSize` budget. Result is provided into 2 parts :

**Result:** : the number of bytes written into 'dst' (necessarily <= targetDstSize)
or 0 if compression fails.
`srcSizePtr` : on success, *srcSizePtr will be updated to indicate how much bytes were read from `src`.
Note that this function may not consume the entire input.

**Call shape:**

```lm2
archive\lz4\compress_HC_continue_destSize(LZ4_streamHCPtr := input_LZ4_streamHCPtr; src := input_src; dst := input_dst; srcSizePtr := input_srcSizePtr; targetDstSize := input_targetDstSize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lz4hc.h:167](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4hc.h#L167) · [lz4hc.h:177](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4hc.h#L177)


<a id="method-capi_1da1619925921289"></a>
## `LZ4_compress_HC_destSize`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `stateHC` | `void *` | Parameter of the source C declaration. |
| `src` | `const char *` | Parameter of the source C declaration. |
| `dst` | `char *` | Parameter of the source C declaration. |
| `srcSizePtr` | `int *` | Parameter of the source C declaration. |
| `targetDstSize` | `int` | Parameter of the source C declaration. |
| `compressionLevel` | `int` | Parameter of the source C declaration. |

```c
LZ4LIB_API int LZ4_compress_HC_destSize ( void * stateHC , const char * src , char * dst , int * srcSizePtr , int targetDstSize , int compressionLevel )
```

v1.9.0+ Will compress as much data as possible from `src` to fit into `targetDstSize` budget. Result is provided in 2 parts :

state is presumed sized correctly (>= sizeof(LZ4_streamHC_t))

**Result:** : the number of bytes written into 'dst' (necessarily <= targetDstSize)
or 0 if compression fails.
`srcSizePtr` : on success, *srcSizePtr is updated to indicate how much bytes were read from `src`

**Call shape:**

```lm2
archive\lz4\compress_HC_destSize(stateHC := input_stateHC; src := input_src; dst := input_dst; srcSizePtr := input_srcSizePtr; targetDstSize := input_targetDstSize; compressionLevel := input_compressionLevel)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lz4hc.c:1638](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4hc.c#L1638) · [lz4hc.h:86](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4hc.h#L86) · [lz4hc.h:94](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4hc.h#L94)


<a id="method-capi_c15dbbceb7724a9e"></a>
## `LZ4_compress_HC_extStateHC`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `stateHC` | `void *` | Parameter of the source C declaration. |
| `src` | `const char *` | Parameter of the source C declaration. |
| `dst` | `char *` | Parameter of the source C declaration. |
| `srcSize` | `int` | Parameter of the source C declaration. |
| `maxDstSize` | `int` | Parameter of the source C declaration. |
| `compressionLevel` | `int` | Parameter of the source C declaration. |

```c
LZ4LIB_API int LZ4_compress_HC_extStateHC ( void * stateHC , const char * src , char * dst , int srcSize , int maxDstSize , int compressionLevel )
```

**Native result:** `int`.

**Call shape:**

```lm2
archive\lz4\compress_HC_extStateHC(stateHC := input_stateHC; src := input_src; dst := input_dst; srcSize := input_srcSize; maxDstSize := input_maxDstSize; compressionLevel := input_compressionLevel)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lz4hc.h:83](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4hc.h#L83)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_45470915828328f6"></a>
## `LZ4_compress_HC_extStateHC_fastReset`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `state` | `void *` | Parameter of the source C declaration. |
| `src` | `const char *` | Parameter of the source C declaration. |
| `dst` | `char *` | Parameter of the source C declaration. |
| `srcSize` | `int` | Parameter of the source C declaration. |
| `dstCapacity` | `int` | Parameter of the source C declaration. |
| `compressionLevel` | `int` | Parameter of the source C declaration. |

```c
LZ4LIB_STATIC_API int LZ4_compress_HC_extStateHC_fastReset ( void * state , const char * src , char * dst , int srcSize , int dstCapacity , int compressionLevel )
```

A variant of LZ4_compress_HC_extStateHC().

Using this variant avoids an expensive initialization step. It is only safe
to call if the state buffer is known to be correctly initialized already
(see above comment on LZ4_resetStreamHC_fast() for a definition of
"correctly initialized"). From a high level, the difference is that this
function initializes the provided state with a call to
LZ4_resetStreamHC_fast() while LZ4_compress_HC_extStateHC() starts with a
call to LZ4_initStreamHC().

state is presumed correctly initialized,
in which case its size and alignment have already been validate

**Native result:** `int`.

**Call shape:**

```lm2
archive\lz4\compress_HC_extStateHC_fastReset(state := input_state; src := input_src; dst := input_dst; srcSize := input_srcSize; dstCapacity := input_dstCapacity; compressionLevel := input_compressionLevel)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lz4hc.c:1598](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4hc.c#L1598) · [lz4hc.h:380](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4hc.h#L380) · [lz4hc.h:391](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4hc.h#L391)


<a id="method-capi_0ca034a42c30754a"></a>
## `LZ4_compress_default`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `src` | `const char *` | Parameter of the source C declaration. |
| `dst` | `char *` | Parameter of the source C declaration. |
| `srcSize` | `int` | max supported value is LZ4_MAX_INPUT_SIZE. |
| `dstCapacity` | `int` | size of buffer 'dst' (which must be already allocated) |

```c
LZ4LIB_API int LZ4_compress_default ( const char * src , char * dst , int srcSize , int dstCapacity )
```

Compresses 'srcSize' bytes from buffer 'src' into already allocated 'dst' buffer of size 'dstCapacity'. Compression is guaranteed to succeed if 'dstCapacity' >= LZ4_compressBound(srcSize). It also runs faster, so it's a recommended setting. If the function cannot compress 'src' into a more limited 'dst' budget, compression stops *immediately*, and the function result is zero. In which case, 'dst' content is undefined (invalid).

**Result:** : the number of bytes written into buffer 'dst' (necessarily <= dstCapacity)
or 0 if compression fails
Note : This function is protected against buffer overflow scenarios (never writes outside 'dst' buffer, nor read outside 'source' buffer).

**Call shape:**

```lm2
archive\lz4\compress_default(src := input_src; dst := input_dst; srcSize := input_srcSize; dstCapacity := input_dstCapacity)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lz4.h:181](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L181) · [lz4.h:195](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L195)


<a id="method-capi_d81facf8a6b1433c"></a>
## `LZ4_compress_destSize`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `src` | `const char *` | Parameter of the source C declaration. |
| `dst` | `char *` | Parameter of the source C declaration. |
| `srcSizePtr` | `int *` | Parameter of the source C declaration. |
| `targetDstSize` | `int` | Parameter of the source C declaration. |

```c
LZ4LIB_API int LZ4_compress_destSize ( const char * src , char * dst , int * srcSizePtr , int targetDstSize )
```

Reverse the logic : compresses as much data as possible from 'src' buffer into already allocated buffer 'dst', of size >= 'dstCapacity'. This function either compresses the entire 'src' content into 'dst' if it's large enough, or fill 'dst' buffer completely with as much data as possible from 'src'. note: acceleration parameter is fixed to "default".

*srcSizePtr : in+out parameter. Initially contains size of input.
Will be modified to indicate how many bytes where read from 'src' to fill 'dst'.
New value is necessarily <= input value.

**Result:** : Nb bytes written into 'dst' (necessarily <= dstCapacity)
or 0 if compression fails.

Note : 'targetDstSize' must be >= 1, because it's the smallest valid lz4 payload.

Note 2:from v1.8.2 to v1.9.1, this function had a bug (fixed in v1.9.2+):
the produced compressed content could, in rare circumstances,
require to be decompressed into a destination buffer
larger by at least 1 byte than decompressesSize.
If an application uses `LZ4_compress_destSize()`,
it's highly recommended to update liblz4 to v1.9.2 or better.
If this can't be done or ensured,
the receiving decompression function should provide
a dstCapacity which is > decompressedSize, by at least 1 byte.
See https://github.com/lz4/lz4/issues/859 for details

**Call shape:**

```lm2
archive\lz4\compress_destSize(src := input_src; dst := input_dst; srcSizePtr := input_srcSizePtr; targetDstSize := input_targetDstSize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lz4.h:255](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L255) · [lz4.h:281](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L281)


<a id="method-capi_8515a2519fe9eb72"></a>
## `LZ4_compress_destSize_extState`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `state` | `void *` | Parameter of the source C declaration. |
| `src` | `const char *` | Parameter of the source C declaration. |
| `dst` | `char *` | Parameter of the source C declaration. |
| `srcSizePtr` | `int *` | Parameter of the source C declaration. |
| `targetDstSize` | `int` | Parameter of the source C declaration. |
| `acceleration` | `int` | Parameter of the source C declaration. |

```c
int LZ4_compress_destSize_extState ( void * state , const char * src , char * dst , int * srcSizePtr , int targetDstSize , int acceleration )
```

introduced in v1.10.0 Same as LZ4_compress_destSize(), but using an externally allocated state. Also: exposes @acceleration

**Native result:** `int`.

**Call shape:**

```lm2
archive\lz4\compress_destSize_extState(state := input_state; src := input_src; dst := input_dst; srcSizePtr := input_srcSizePtr; targetDstSize := input_targetDstSize; acceleration := input_acceleration)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lz4.h:630](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L630) · [lz4.h:634](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L634)


<a id="method-capi_b1e0a8d65957c079"></a>
## `LZ4_compress_fast`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `src` | `const char *` | Parameter of the source C declaration. |
| `dst` | `char *` | Parameter of the source C declaration. |
| `srcSize` | `int` | Parameter of the source C declaration. |
| `dstCapacity` | `int` | Parameter of the source C declaration. |
| `acceleration` | `int` | Parameter of the source C declaration. |

```c
LZ4LIB_API int LZ4_compress_fast ( const char * src , char * dst , int srcSize , int dstCapacity , int acceleration )
```

Same as LZ4_compress_default(), but allows selection of "acceleration" factor. The larger the acceleration value, the faster the algorithm, but also the lesser the compression. It's a trade-off. It can be fine tuned, with each successive value providing roughly +~3% to speed. An acceleration value of "1" is the same as regular LZ4_compress_default() Values <= 0 will be replaced by LZ4_ACCELERATION_DEFAULT (currently == 1, see LZ4_STATIC_LINKING_ONLY section). Values > LZ4_ACCELERATION_MAX will be replaced by LZ4_ACCELERATION_MAX (currently == 65537, see LZ4_STATIC_LINKING_ONLY section).

**Native result:** `int`.

**Call shape:**

```lm2
archive\lz4\compress_fast(src := input_src; dst := input_dst; srcSize := input_srcSize; dstCapacity := input_dstCapacity; acceleration := input_acceleration)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lz4.h:235](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L235) · [lz4.h:243](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L243)


<a id="method-capi_cc10d850e9ac99a4"></a>
## `LZ4_compress_fast_continue`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `streamPtr` | `LZ4_stream_t *` | Parameter of the source C declaration. |
| `src` | `const char *` | Parameter of the source C declaration. |
| `dst` | `char *` | Parameter of the source C declaration. |
| `srcSize` | `int` | Parameter of the source C declaration. |
| `dstCapacity` | `int` | Parameter of the source C declaration. |
| `acceleration` | `int` | Parameter of the source C declaration. |

```c
LZ4LIB_API int LZ4_compress_fast_continue ( LZ4_stream_t * streamPtr , const char * src , char * dst , int srcSize , int dstCapacity , int acceleration )
```

Compress 'src' content using data from previously compressed blocks, for better compression ratio. 'dst' buffer must be already allocated. If dstCapacity >= LZ4_compressBound(srcSize), compression is guaranteed to succeed, and runs faster.

from this input size (2 KB by default, at most 4 KB),
copying the tables of an attached dictionary is faster than looking into both tables.
The copy cost follows the table size.

**Result:** : size of compressed block
or 0 if there is an error (typically, cannot fit into 'dst').

Note 1 : Each invocation to LZ4_compress_fast_continue() generates a new block.
Each block has precise boundaries.
Each block must be decompressed separately, calling LZ4_decompress_*() with relevant metadata.
It's not possible to append blocks together and expect a single invocation of LZ4_decompress_*() to decompress them together.

Note 2 : The previous 64KB of source data is __assumed__ to remain present, unmodified, at same address in memory !

Note 3 : When input is structured as a double-buffer, each buffer can have any size, including < 64 KB.
Make sure that buffers are separated, by at least one byte.
This construction ensures that each block only depends on previous block.

Note 4 : If input buffer is a ring-buffer, it can have any size, including < 64 KB.

Note 5 : After an error, the stream status is undefined (invalid), it can only be reset or freed.

**Call shape:**

```lm2
archive\lz4\compress_fast_continue(streamPtr := input_streamPtr; src := input_src; dst := input_dst; srcSize := input_srcSize; dstCapacity := input_dstCapacity; acceleration := input_acceleration)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lz4.c:1848](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.c#L1848) · [lz4.h:427](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L427) · [lz4.h:450](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L450)


<a id="method-capi_88d9eb840c3b84e6"></a>
## `LZ4_compress_fast_extState`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `state` | `void *` | Parameter of the source C declaration. |
| `src` | `const char *` | Parameter of the source C declaration. |
| `dst` | `char *` | Parameter of the source C declaration. |
| `srcSize` | `int` | Parameter of the source C declaration. |
| `dstCapacity` | `int` | Parameter of the source C declaration. |
| `acceleration` | `int` | Parameter of the source C declaration. |

```c
LZ4LIB_API int LZ4_compress_fast_extState ( void * state , const char * src , char * dst , int srcSize , int dstCapacity , int acceleration )
```

**Native result:** `int`.

**Call shape:**

```lm2
archive\lz4\compress_fast_extState(state := input_state; src := input_src; dst := input_dst; srcSize := input_srcSize; dstCapacity := input_dstCapacity; acceleration := input_acceleration)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lz4.h:253](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L253)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_96bf5921acdc9697"></a>
## `LZ4_compress_fast_extState_fastReset`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `state` | `void *` | Parameter of the source C declaration. |
| `src` | `const char *` | Parameter of the source C declaration. |
| `dst` | `char *` | Parameter of the source C declaration. |
| `srcSize` | `int` | Parameter of the source C declaration. |
| `dstCapacity` | `int` | Parameter of the source C declaration. |
| `acceleration` | `int` | Parameter of the source C declaration. |

```c
LZ4LIB_STATIC_API int LZ4_compress_fast_extState_fastReset ( void * state , const char * src , char * dst , int srcSize , int dstCapacity , int acceleration )
```

A variant of LZ4_compress_fast_extState().

Using this variant avoids an expensive initialization step.
It is only safe to call if the state buffer is known to be correctly initialized already
(see above comment on LZ4_resetStream_fast() for a definition of "correctly initialized").
From a high level, the difference is that
this function initializes the provided state with a call to something like LZ4_resetStream_fast()
while LZ4_compress_fast_extState() starts with a call to LZ4_initStream().

LZ4_compress_fast_extState_fastReset() :
A variant of LZ4_compress_fast_extState().

Using this variant avoids an expensive initialization step. It is only safe
to call if the state buffer is known to be correctly initialized already
(see comment in lz4.h on LZ4_resetStream_fast() for a definition of
"correctly initialized").

**Native result:** `int`.

**Call shape:**

```lm2
archive\lz4\compress_fast_extState_fastReset(state := input_state; src := input_src; dst := input_dst; srcSize := input_srcSize; dstCapacity := input_dstCapacity; acceleration := input_acceleration)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lz4.c:1560](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.c#L1560) · [lz4.h:618](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L618) · [lz4.h:628](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L628)


<a id="method-capi_3ba7b90f4e0e1228"></a>
## `LZ4_createStream`

### Arguments

No arguments.

```c
LZ4LIB_API LZ4_stream_t * LZ4_createStream ( void )
```

-****************************** Streaming functions ******************************

**Native result:** `LZ4_stream_t *`.

**Call shape:**

```lm2
archive\lz4\createStream()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [lz4.c:1656](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.c#L1656) · [lz4.h:340](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L340)


<a id="method-capi_439c57dd8c21b6ec"></a>
## `LZ4_createStreamDecode`

### Arguments

No arguments.

```c
LZ4LIB_API LZ4_streamDecode_t * LZ4_createStreamDecode ( void )
```

===== streaming decompression functions =====

**Native result:** `LZ4_streamDecode_t *`.

**Call shape:**

```lm2
archive\lz4\createStreamDecode()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [lz4.c:2684](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.c#L2684) · [lz4.h:474](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L474)


<a id="method-capi_67b9f928e1b7b43e"></a>
## `LZ4_createStreamHC`

### Arguments

No arguments.

```c
LZ4LIB_API LZ4_streamHC_t * LZ4_createStreamHC ( void )
```

These functions create and release memory for LZ4 HC streaming state. Newly created states are automatically initialized. A same state can be used multiple times consecutively, starting with LZ4_resetStreamHC_fast() to start a new stream of blocks.

allocation

**Native result:** `LZ4_streamHC_t *`.

**Call shape:**

```lm2
archive\lz4\createStreamHC()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [lz4hc.c:1653](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4hc.c#L1653) · [lz4hc.h:106](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4hc.h#L106) · [lz4hc.h:112](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4hc.h#L112)


<a id="method-capi_f34b805dd3ae6eeb"></a>
## `LZ4_decoderRingBufferSize`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `maxBlockSize` | `int` | Parameter of the source C declaration. |

```c
LZ4LIB_API int LZ4_decoderRingBufferSize ( int maxBlockSize )
```

v1.8.2+ Note : in a ring buffer scenario (optional), blocks are presumed decompressed next to each other up to the moment there is not enough remaining space for next block (remainingSize < maxBlockSize), at which stage it resumes from beginning of ring buffer. When setting such a ring buffer for streaming decompression, provides the minimum size of this ring buffer to be compatible with any source respecting maxBlockSize condition.

LZ4_decoderRingBufferSize() :
when setting a ring buffer for streaming decompression (optional scenario),
provides the minimum size of this ring buffer
to be compatible with any source respecting maxBlockSize condition.
Note : in a ring buffer scenario,
blocks are presumed decompressed next to each other.
When not enough space remains for next block (remainingSize < maxBlockSize),
decoding resumes from beginning of ring buffer.

**Result:** : minimum ring buffer size,
or 0 if there is an error (invalid maxBlockSize).

**Call shape:**

```lm2
archive\lz4\decoderRingBufferSize(maxBlockSize := input_maxBlockSize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lz4.c:2723](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.c#L2723) · [lz4.h:488](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L488) · [lz4.h:499](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L499)


<a id="method-capi_20884cc781464c6c"></a>
## `LZ4_decompress_fast`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `src` | `const char *` | Parameter of the source C declaration. |
| `dst` | `char *` | Parameter of the source C declaration. |
| `originalSize` | `int` | Parameter of the source C declaration. |

```c
LZ4_DEPRECATED ( "This function is deprecated and unsafe. Consider using LZ4_decompress_safe_partial() instead" ) LZ4LIB_API int LZ4_decompress_fast ( const char * src , char * dst , int originalSize )
```

**Native result:** `LZ4_DEPRECATED ( "This function is deprecated and unsafe. Consider using LZ4_decompress_safe_partial() instead" ) int`.

**Call form:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

Source: [lz4.h:852](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L852)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_03c649b8bd70e8f7"></a>
## `LZ4_decompress_fast_continue`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `LZ4_streamDecode` | `LZ4_streamDecode_t *` | Parameter of the source C declaration. |
| `src` | `const char *` | Parameter of the source C declaration. |
| `dst` | `char *` | Parameter of the source C declaration. |
| `originalSize` | `int` | Parameter of the source C declaration. |

```c
LZ4_DEPRECATED ( "This function is deprecated and unsafe. Consider migrating towards LZ4_decompress_safe_continue() instead. " "Note that the contract will change (requires block's compressed size, instead of decompressed size)" ) LZ4LIB_API int LZ4_decompress_fast_continue ( LZ4_streamDecode_t * LZ4_streamDecode , const char * src , char * dst , int originalSize )
```

**Native result:** `LZ4_DEPRECATED ( "This function is deprecated and unsafe. Consider migrating towards LZ4_decompress_safe_continue() instead. " "Note that the contract will change (requires block's compressed size, instead of decompressed size)" ) int`.

**Call form:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

Source: [lz4.h:855](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L855)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_413c69d70ce27de1"></a>
## `LZ4_decompress_fast_usingDict`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `src` | `const char *` | Parameter of the source C declaration. |
| `dst` | `char *` | Parameter of the source C declaration. |
| `originalSize` | `int` | Parameter of the source C declaration. |
| `dictStart` | `const char *` | Parameter of the source C declaration. |
| `dictSize` | `int` | Parameter of the source C declaration. |

```c
LZ4_DEPRECATED ( "This function is deprecated and unsafe. Consider using LZ4_decompress_safe_partial_usingDict() instead" ) LZ4LIB_API int LZ4_decompress_fast_usingDict ( const char * src , char * dst , int originalSize , const char * dictStart , int dictSize )
```

**Native result:** `LZ4_DEPRECATED ( "This function is deprecated and unsafe. Consider using LZ4_decompress_safe_partial_usingDict() instead" ) int`.

**Call form:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

Source: [lz4.h:857](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L857)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_2624c67b655554ba"></a>
## `LZ4_decompress_safe`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `src` | `const char *` | Parameter of the source C declaration. |
| `dst` | `char *` | Parameter of the source C declaration. |
| `compressedSize` | `int` | Parameter of the source C declaration. |
| `dstCapacity` | `int` | Parameter of the source C declaration. |

```c
LZ4LIB_API int LZ4_decompress_safe ( const char * src , char * dst , int compressedSize , int dstCapacity )
```

: is the exact complete size of the compressed block. : is the size of destination buffer (which must be already allocated), presumed an upper bound of decompressed size.

===== Instantiate the API decoding functions. =====

**Result:** : the number of bytes decompressed into destination buffer (necessarily <= dstCapacity),
or a negative error code (v1.11.0+) :
-1 : generic error : malformed or truncated input, or invalid parameters
-2 : decoded data doesn't fit into dstCapacity : buffer too small, or corrupted input
-3 : data references bytes before the start of output : missing or wrong dictionary, or corrupted input
Any negative value is an error : more specific codes may be added in future versions.
Note 1 : This function is protected against malicious data packets :
it will never writes outside 'dst' buffer, nor read outside 'source' buffer,
even if the compressed block is maliciously modified to order the decoder to do these actions.
In such case, the decoder stops immediately, and considers the compressed block malformed.
Note 2 : compressedSize and dstCapacity must be provided to the function, the compressed block does not contain them.
The implementation is free to send / store / derive this information in whichever way is most beneficial.
If there is a need for a different format which bundles together both compressed data and its metadata, consider looking at lz4frame.h instead.

**Call shape:**

```lm2
archive\lz4\decompress_safe(src := input_src; dst := input_dst; compressedSize := input_compressedSize; dstCapacity := input_dstCapacity)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lz4.c:2566](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.c#L2566) · [lz4.h:197](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L197) · [lz4.h:215](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L215)


<a id="method-capi_b7771acf889e315b"></a>
## `LZ4_decompress_safe_continue`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `LZ4_streamDecode` | `LZ4_streamDecode_t *` | Parameter of the source C declaration. |
| `src` | `const char *` | Parameter of the source C declaration. |
| `dst` | `char *` | Parameter of the source C declaration. |
| `srcSize` | `int` | Parameter of the source C declaration. |
| `dstCapacity` | `int` | Parameter of the source C declaration. |

```c
LZ4LIB_API int LZ4_decompress_safe_continue ( LZ4_streamDecode_t * LZ4_streamDecode , const char * src , char * dst , int srcSize , int dstCapacity )
```

This decoding function allows decompression of consecutive blocks in "streaming" mode. The difference with the usual independent blocks is that new blocks are allowed to find references into former blocks. A block is an unsplittable entity, and must be presented entirely to the decompression function. LZ4_decompress_safe_continue() only accepts one block at a time. It's modeled after `LZ4_decompress_safe()` and behaves similarly.

@LZ4_streamDecode : decompression state, tracking the position in memory of past data
: exact complete size of one compressed block.
: size of destination buffer (which must be already allocated),
must be an upper bound of decompressed size.

_continue() :
These decoding functions allow decompression of multiple blocks in "streaming" mode.
Previously decoded blocks must still be available at the memory position where they were decoded.
If it's not possible, save the relevant part of decoded data into a safe buffer,
and indicate where it stands using LZ4_setStreamDecode()

**Result:** : number of bytes decompressed into destination buffer (necessarily <= dstCapacity)
or a negative error code (see LZ4_decompress_safe()).

The last 64KB of previously decoded data *must* remain available and unmodified
at the memory position where they were previously decoded.
If less than 64KB of data has been decoded, all the data must be present.

Special : if decompression side sets a ring buffer, it must respect one of the following conditions :
- Decompression buffer size is _at least_ LZ4_decoderRingBufferSize(maxBlockSize).
maxBlockSize is the maximum size of any single block. It can have any value > 16 bytes.
In which case, encoding and decoding buffers do not need to be synchronized.
Actually, data can be produced by any source compliant with LZ4 format specification, and respecting maxBlockSize.
- Synchronized mode :
Decompression buffer size is _exactly_ the same as compression buffer size,
and follows exactly same update rule (block boundaries at same positions),
and decoding function is provided with exact decompressed size of each block, including the last one
(decoding may write up to dst + dstCapacity, over data still referenced),
_then_ decoding & encoding ring buffer can have any size, including small ones ( < 64 KB).
- Decompression buffer is larger than encoding buffer, by a minimum of maxBlockSize + 64 bytes.
In which case, encoding and decoding buffers do not need to be synchronized,
and encoding ring buffer can have any size, including small ones ( < 64 KB).

Whenever these conditions are not possible,
save the last 64KB of decoded data into a safe buffer where it can't be modified during decompression,
then indicate where this data is saved using LZ4_setStreamDecode(), before decompressing next block.

**Call shape:**

```lm2
archive\lz4\decompress_safe_continue(LZ4_streamDecode := input_LZ4_streamDecode; src := input_src; dst := input_dst; srcSize := input_srcSize; dstCapacity := input_dstCapacity)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lz4.c:2746](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.c#L2746) · [lz4.h:502](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L502) · [lz4.h:541](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L541)


<a id="method-capi_7805f144f9e885f8"></a>
## `LZ4_decompress_safe_partial`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `src` | `const char *` | Parameter of the source C declaration. |
| `dst` | `char *` | Parameter of the source C declaration. |
| `srcSize` | `int` | Parameter of the source C declaration. |
| `targetOutputSize` | `int` | Parameter of the source C declaration. |
| `dstCapacity` | `int` | Parameter of the source C declaration. |

```c
LZ4LIB_API int LZ4_decompress_safe_partial ( const char * src , char * dst , int srcSize , int targetOutputSize , int dstCapacity )
```

Decompress an LZ4 compressed block, of size 'srcSize' at position 'src', into destination buffer 'dst' of size 'dstCapacity'. Up to 'targetOutputSize' bytes will be decoded. The function stops decoding on reaching this objective. This can be useful to boost performance whenever only the beginning of a block is required.

**Result:** : the number of bytes decoded in `dst` (necessarily <= targetOutputSize)
or a negative error code (see LZ4_decompress_safe()), never -2.

Note 1 : @return can be < targetOutputSize, if compressed block contains less data.

Note 2 : targetOutputSize must be <= dstCapacity

Note 3 : this function effectively stops decoding on reaching targetOutputSize,
so dstCapacity is kind of redundant.
This is because in older versions of this function,
decoding operation would still write complete sequences.
Therefore, there was no guarantee that it would stop writing at exactly targetOutputSize,
it could write more bytes, though only up to dstCapacity.
Some "margin" used to be required for this operation to work properly.
Thankfully, this is no longer necessary.
The function nonetheless keeps the same signature, in an effort to preserve API compatibility.

Note 4 : If srcSize is the exact size of the block,
then targetOutputSize can be any value,
including larger than the block's decompressed size.
The function will, at most, generate block's decompressed size.

Note 5 : If srcSize is _larger_ than block's compressed size,
then targetOutputSize **MUST** be <= block's decompressed size.
Otherwise, *silent corruption will occur*.

**Call shape:**

```lm2
archive\lz4\decompress_safe_partial(src := input_src; dst := input_dst; srcSize := input_srcSize; targetOutputSize := input_targetOutputSize; dstCapacity := input_dstCapacity)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lz4.h:283](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L283) · [lz4.h:317](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L317)


<a id="method-capi_fdb66a6865f2b666"></a>
## `LZ4_decompress_safe_partial_usingDict`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `src` | `const char *` | Parameter of the source C declaration. |
| `dst` | `char *` | Parameter of the source C declaration. |
| `compressedSize` | `int` | Parameter of the source C declaration. |
| `targetOutputSize` | `int` | Parameter of the source C declaration. |
| `maxOutputSize` | `int` | Parameter of the source C declaration. |
| `dictStart` | `const char *` | Parameter of the source C declaration. |
| `dictSize` | `int` | Parameter of the source C declaration. |

```c
LZ4LIB_API int LZ4_decompress_safe_partial_usingDict ( const char * src , char * dst , int compressedSize , int targetOutputSize , int maxOutputSize , const char * dictStart , int dictSize )
```

Behaves the same as LZ4_decompress_safe_partial() with the added ability to specify a memory segment for past data. Performance tip : Decompression speed can be substantially increased when dst == dictStart + dictSize.

**Native result:** `int`.

**Call shape:**

```lm2
archive\lz4\decompress_safe_partial_usingDict(src := input_src; dst := input_dst; compressedSize := input_compressedSize; targetOutputSize := input_targetOutputSize; maxOutputSize := input_maxOutputSize; dictStart := input_dictStart; dictSize := input_dictSize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lz4.h:559](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L559) · [lz4.h:566](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L566)


<a id="method-capi_be7ef5ae67e767e7"></a>
## `LZ4_decompress_safe_usingDict`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `src` | `const char *` | Parameter of the source C declaration. |
| `dst` | `char *` | Parameter of the source C declaration. |
| `srcSize` | `int` | Parameter of the source C declaration. |
| `dstCapacity` | `int` | Parameter of the source C declaration. |
| `dictStart` | `const char *` | Parameter of the source C declaration. |
| `dictSize` | `int` | Parameter of the source C declaration. |

```c
LZ4LIB_API int LZ4_decompress_safe_usingDict ( const char * src , char * dst , int srcSize , int dstCapacity , const char * dictStart , int dictSize )
```

Works the same as a combination of LZ4_setStreamDecode() followed by LZ4_decompress_safe_continue() However, it's stateless: it doesn't need any LZ4_streamDecode_t state. Dictionary is presumed stable : it must remain accessible and unmodified during decompression. Performance tip : Decompression speed can be substantially increased when dst == dictStart + dictSize.

Advanced decoding functions :
_usingDict() :
These decoding functions work the same as "_continue" ones,
the dictionary must be explicitly provided within parameters

**Native result:** `int`.

**Call shape:**

```lm2
archive\lz4\decompress_safe_usingDict(src := input_src; dst := input_dst; srcSize := input_srcSize; dstCapacity := input_dstCapacity; dictStart := input_dictStart; dictSize := input_dictSize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lz4.c:2835](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.c#L2835) · [lz4.h:546](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L546) · [lz4.h:555](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L555)


<a id="method-capi_191e3f77f1311bfb"></a>
## `LZ4_favorDecompressionSpeed`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `LZ4_streamHCPtr` | `LZ4_streamHC_t *` | Parameter of the source C declaration. |
| `favor` | `int` | Parameter of the source C declaration. |

```c
LZ4LIB_STATIC_API void LZ4_favorDecompressionSpeed ( LZ4_streamHC_t * LZ4_streamHCPtr , int favor )
```

v1.8.2+ (experimental) Opt. Parser will favor decompression speed over compression ratio. Only applicable to levels >= LZ4HC_CLEVEL_OPT_MIN. The setting is preserved by LZ4_resetStreamHC_fast() and LZ4_loadDictHC(), it is reset by LZ4_initStreamHC().

**Native result:** `void`.

**Call shape:**

```lm2
archive\lz4\favorDecompressionSpeed(LZ4_streamHCPtr := input_LZ4_streamHCPtr; favor := input_favor)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lz4hc.h:341](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4hc.h#L341) · [lz4hc.h:347](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4hc.h#L347)


<a id="method-capi_44ea28d740122cb9"></a>
## `LZ4_freeStream`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `streamPtr` | `LZ4_stream_t *` | Parameter of the source C declaration. |

```c
LZ4LIB_API int LZ4_freeStream ( LZ4_stream_t * streamPtr )
```

**Native result:** `int`.

**Call shape:**

```lm2
archive\lz4\freeStream(streamPtr := input_streamPtr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lz4.h:341](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L341)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_6d91a69eb6b9cacf"></a>
## `LZ4_freeStreamDecode`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `LZ4_stream` | `LZ4_streamDecode_t *` | Parameter of the source C declaration. |

```c
LZ4LIB_API int LZ4_freeStreamDecode ( LZ4_streamDecode_t * LZ4_stream )
```

**Native result:** `int`.

**Call shape:**

```lm2
archive\lz4\freeStreamDecode(LZ4_stream := input_LZ4_stream)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lz4.h:475](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L475)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f4a4e9f9feb23246"></a>
## `LZ4_freeStreamHC`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `streamHCPtr` | `LZ4_streamHC_t *` | Parameter of the source C declaration. |

```c
LZ4LIB_API int LZ4_freeStreamHC ( LZ4_streamHC_t * streamHCPtr )
```

**Native result:** `int`.

**Call shape:**

```lm2
archive\lz4\freeStreamHC(streamHCPtr := input_streamHCPtr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lz4hc.h:113](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4hc.h#L113)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_4d134e20d5a29623"></a>
## `LZ4_initStream`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `stateBuffer` | `void *` | Parameter of the source C declaration. |
| `size` | `size_t` | Parameter of the source C declaration. |

```c
LZ4LIB_API LZ4_stream_t * LZ4_initStream ( void * stateBuffer , size_t size )
```

v1.9.0+ An LZ4_stream_t structure must be initialized at least once. This is automatically done when invoking LZ4_createStream(), but it's not when the structure is simply declared on stack (for example).

Use LZ4_initStream() to properly initialize a newly declared LZ4_stream_t.
It can also initialize any arbitrary buffer of sufficient size,
and will @return a pointer of proper type upon initialization.

Note : initialization fails if size and alignment conditions are not respected.
In which case, the function will @return NULL.
Note2: An LZ4_stream_t structure guarantees correct alignment and size.
Note3: Before v1.9.0, use LZ4_resetStream() instead

**Native result:** `LZ4_stream_t *`.

**Call shape:**

```lm2
archive\lz4\initStream(stateBuffer := input_stateBuffer; size := input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lz4.h:752](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L752) · [lz4.h:766](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L766)


<a id="method-capi_2ca520f16aa82984"></a>
## `LZ4_initStreamHC`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `buffer` | `void *` | Parameter of the source C declaration. |
| `size` | `size_t` | Parameter of the source C declaration. |

```c
LZ4LIB_API LZ4_streamHC_t * LZ4_initStreamHC ( void * buffer , size_t size )
```

v1.9.0+ Required before first use of a statically allocated LZ4_streamHC_t. Before v1.9.0 : use LZ4_resetStreamHC() instead

**Native result:** `LZ4_streamHC_t *`.

**Call shape:**

```lm2
archive\lz4\initStreamHC(buffer := input_buffer; size := input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lz4hc.h:281](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4hc.h#L281) · [lz4hc.h:285](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4hc.h#L285)


<a id="method-capi_b474b88fc128f4f6"></a>
## `LZ4_loadDict`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `streamPtr` | `LZ4_stream_t *` | Parameter of the source C declaration. |
| `dictionary` | `const char *` | Parameter of the source C declaration. |
| `dictSize` | `int` | Parameter of the source C declaration. |

```c
LZ4LIB_API int LZ4_loadDict ( LZ4_stream_t * streamPtr , const char * dictionary , int dictSize )
```

Use this function to reference a static dictionary into LZ4_stream_t. The dictionary must remain available during compression. LZ4_loadDict() triggers a reset, so any previous data will be forgotten. The same dictionary will have to be loaded on decompression side for successful decoding. Dictionary are useful for better compression of small data (KB range). While LZ4 itself accepts any input as dictionary, dictionary efficiency is also a topic. When in doubt, employ the Zstandard's Dictionary Builder. Loading a size of 0 is allowed, and is the same as reset.

**Result:** : loaded dictionary size, in bytes (note: only the last 64 KB are loaded)

**Call shape:**

```lm2
archive\lz4\loadDict(streamPtr := input_streamPtr; dictionary := input_dictionary; dictSize := input_dictSize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lz4.h:369](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L369) · [lz4.h:380](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L380)


<a id="method-capi_b136e0761dcffdad"></a>
## `LZ4_loadDictHC`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `streamHCPtr` | `LZ4_streamHC_t *` | Parameter of the source C declaration. |
| `dictionary` | `const char *` | Parameter of the source C declaration. |
| `dictSize` | `int` | Parameter of the source C declaration. |

```c
LZ4LIB_API int LZ4_loadDictHC ( LZ4_streamHC_t * streamHCPtr , const char * dictionary , int dictSize )
```

LZ4_streamHCPtr is presumed properly initialized

**Native result:** `int`.

**Call shape:**

```lm2
archive\lz4\loadDictHC(streamHCPtr := input_streamHCPtr; dictionary := input_dictionary; dictSize := input_dictSize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lz4hc.c:1730](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4hc.c#L1730) · [lz4hc.h:161](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4hc.h#L161)


<a id="method-capi_21664c960e7bcfe3"></a>
## `LZ4_loadDictSlow`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `streamPtr` | `LZ4_stream_t *` | Parameter of the source C declaration. |
| `dictionary` | `const char *` | Parameter of the source C declaration. |
| `dictSize` | `int` | Parameter of the source C declaration. |

```c
LZ4LIB_API int LZ4_loadDictSlow ( LZ4_stream_t * streamPtr , const char * dictionary , int dictSize )
```

v1.10.0+ Same as LZ4_loadDict(), but uses a bit more cpu to reference the dictionary content more thoroughly. This is expected to slightly improve compression ratio. The extra-cpu cost is likely worth it if the dictionary is re-used across multiple sessions.

**Result:** : loaded dictionary size, in bytes (note: only the last 64 KB are loaded)

**Call shape:**

```lm2
archive\lz4\loadDictSlow(streamPtr := input_streamPtr; dictionary := input_dictionary; dictSize := input_dictSize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lz4.h:382](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L382) · [lz4.h:389](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L389)


<a id="method-capi_4a91aca907d594e4"></a>
## `LZ4_resetStream`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `streamPtr` | `LZ4_stream_t *` | Parameter of the source C declaration. |

```c
LZ4_DEPRECATED ( "use LZ4_initStream(s, sizeof(*s)) instead" ) LZ4LIB_API void LZ4_resetStream ( LZ4_stream_t * streamPtr )
```

deprecated (v1.11.0) LZ4_resetStream(s) is replaced by LZ4_initStream(s, sizeof(*s)) : same behavior, @s may contain garbage. To start a new stream on an already initialized state, LZ4_resetStream_fast(s) is faster.

resetStream is now deprecated,
prefer initStream() which is more general

**Native result:** `LZ4_DEPRECATED ( "use LZ4_initStream(s, sizeof(*s)) instead" ) void`.

**Call form:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

Source: [lz4.c:1692](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.c#L1692) · [lz4.h:859](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L859) · [lz4.h:863](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L863)


<a id="method-capi_61605422b5ff3e24"></a>
## `LZ4_resetStreamHC`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `streamHCPtr` | `LZ4_streamHC_t *` | Parameter of the source C declaration. |
| `compressionLevel` | `int` | Parameter of the source C declaration. |

```c
LZ4_DEPRECATED ( "use LZ4_initStreamHC(s, sizeof(*s)) then LZ4_resetStreamHC_fast(s, level) instead" ) LZ4LIB_API void LZ4_resetStreamHC ( LZ4_streamHC_t * streamHCPtr , int compressionLevel )
```

deprecated (v1.11.0) LZ4_resetStreamHC(s, level) is replaced by : LZ4_initStreamHC(s, sizeof(*s)); LZ4_resetStreamHC_fast(s, level); Same behavior : @s may contain garbage, and is initialized as a state of sizeof(LZ4_streamHC_t) bytes. To start a new stream on an already initialized state, LZ4_resetStreamHC_fast(s, level) alone is faster.

initializes arbitrary data, as LZ4_initStreamHC() : its extension marker can't be trusted

**Native result:** `LZ4_DEPRECATED ( "use LZ4_initStreamHC(s, sizeof(*s)) then LZ4_resetStreamHC_fast(s, level) instead" ) void`.

**Call form:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

Source: [lz4hc.c:1697](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4hc.c#L1697) · [lz4hc.h:297](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4hc.h#L297) · [lz4hc.h:304](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4hc.h#L304)


<a id="method-capi_d6d68f9b9b0081ca"></a>
## `LZ4_resetStreamHC_fast`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `streamHCPtr` | `LZ4_streamHC_t *` | Parameter of the source C declaration. |
| `compressionLevel` | `int` | Parameter of the source C declaration. |

```c
LZ4LIB_API void LZ4_resetStreamHC_fast ( LZ4_streamHC_t * streamHCPtr , int compressionLevel )
```

These functions compress data in successive blocks of any size, using previous blocks as dictionary, to improve compression ratio. One key assumption is that previous blocks (up to 64 KB) remain read-accessible while compressing next blocks. There is an exception for ring buffers, which can be smaller than 64 KB. Ring-buffer scenario is automatically detected and handled within LZ4_compress_HC_continue().

Before starting compression, state must be allocated and properly initialized.
LZ4_createStreamHC() does both, though compression level is set to LZ4HC_CLEVEL_DEFAULT.

Selecting the compression level can be done with LZ4_resetStreamHC_fast() (starts a new stream)
or LZ4_setCompressionLevel() (anytime, between blocks in the same stream) (experimental).
LZ4_resetStreamHC_fast() only works on states which have been properly initialized at least once,
which is automatically the case when state is created using LZ4_createStreamHC().

After reset, a first "fictional block" can be designated as initial dictionary,
using LZ4_loadDictHC() (Optional).
Note: In order for LZ4_loadDictHC() to create the correct data structure,
it is essential to set the compression level _before_ loading the dictionary.

Invoke LZ4_compress_HC_continue() to compress each successive block.
The number of blocks is unlimited.
Previous input blocks, including initial dictionary when present,
must remain accessible and unmodified during compression.

It's allowed to update compression level anytime between blocks,
using LZ4_setCompressionLevel() (experimental).

buffer should be sized to handle worst case scenarios
(see LZ4_compressBound(), it ensures compression success).
In case of failure, the API does not guarantee recovery,
so the state _must_ be reset.
To ensure compression success
whenever @dst buffer size cannot be made >= LZ4_compressBound(),
consider using LZ4_compress_HC_continue_destSize().

Whenever previous input blocks can't be preserved unmodified in-place during compression of next blocks,
it's possible to copy the last blocks into a more stable memory space, using LZ4_saveDictHC().
Return value of LZ4_saveDictHC() is the size of dictionary effectively saved into 'safeBuffer' (<= 64 KB)

After completing a streaming compression,
it's possible to start a new stream of blocks, using the same LZ4_streamHC_t state,
just by resetting it, using LZ4_resetStreamHC_fast().

**Native result:** `void`.

**Call shape:**

```lm2
archive\lz4\resetStreamHC_fast(streamHCPtr := input_streamHCPtr; compressionLevel := input_compressionLevel)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lz4hc.h:115](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4hc.h#L115) · [lz4hc.h:160](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4hc.h#L160)


<a id="method-capi_c044169c122a1ba6"></a>
## `LZ4_resetStream_fast`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `streamPtr` | `LZ4_stream_t *` | Parameter of the source C declaration. |

```c
LZ4LIB_API void LZ4_resetStream_fast ( LZ4_stream_t * streamPtr )
```

v1.9.0+ Use this to prepare an LZ4_stream_t for a new chain of dependent blocks (e.g., LZ4_compress_fast_continue()).

An LZ4_stream_t must be initialized once before usage.
This is automatically done when created by LZ4_createStream().
However, should the LZ4_stream_t be simply declared on stack (for example),
it's necessary to initialize it first, using LZ4_initStream().

After init, start any new stream with LZ4_resetStream_fast().
A same LZ4_stream_t can be re-used multiple times consecutively
and compress multiple streams,
provided that it starts each new stream with LZ4_resetStream_fast().

LZ4_resetStream_fast() is much faster than LZ4_initStream(),
but is not compatible with memory regions containing garbage data.

Note: it's only useful to call LZ4_resetStream_fast()
in the context of streaming compression.
The *extState* functions perform their own resets.
Invoking LZ4_resetStream_fast() before is redundant, and even counterproductive.

**Native result:** `void`.

**Call shape:**

```lm2
archive\lz4\resetStream_fast(streamPtr := input_streamPtr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lz4.h:345](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L345) · [lz4.h:367](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L367)


<a id="method-capi_245644ee0e8808fc"></a>
## `LZ4_saveDict`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `streamPtr` | `LZ4_stream_t *` | Parameter of the source C declaration. |
| `safeBuffer` | `char *` | Parameter of the source C declaration. |
| `maxDictSize` | `int` | Parameter of the source C declaration. |

```c
LZ4LIB_API int LZ4_saveDict ( LZ4_stream_t * streamPtr , char * safeBuffer , int maxDictSize )
```

If last 64KB data cannot be guaranteed to remain available at its current memory location, save it into a safer place (char* safeBuffer). This is schematically equivalent to a memcpy() followed by LZ4_loadDict(), but is much faster, because LZ4_saveDict() doesn't need to rebuild tables.

LZ4_saveDict() :
If previously compressed data block is not guaranteed to remain available at its memory location,
save it into a safer place (char* safeBuffer).
Note : no need to call LZ4_loadDict() afterwards, dictionary is immediately usable,
one can therefore call LZ4_compress_fast_continue() right after.

**Result:** : saved dictionary size in bytes (necessarily <= maxDictSize), or 0 if error.

: saved dictionary size in bytes (necessarily <= dictSize), or 0 if error.

**Call shape:**

```lm2
archive\lz4\saveDict(streamPtr := input_streamPtr; safeBuffer := input_safeBuffer; maxDictSize := input_maxDictSize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lz4.c:1958](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.c#L1958) · [lz4.h:452](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L452) · [lz4.h:459](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L459)


<a id="method-capi_6a54d0b127fd9d33"></a>
## `LZ4_saveDictHC`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `streamHCPtr` | `LZ4_streamHC_t *` | Parameter of the source C declaration. |
| `safeBuffer` | `char *` | Parameter of the source C declaration. |
| `maxDictSize` | `int` | Parameter of the source C declaration. |

```c
LZ4LIB_API int LZ4_saveDictHC ( LZ4_streamHC_t * streamHCPtr , char * safeBuffer , int maxDictSize )
```

save history content (up to 64 KB) into a user-provided buffer @param safeBuffer.

LZ4_saveDictHC :
save history content
into a user-provided buffer
which is then used to continue compression

**Result:** value is the size of dictionary effectively saved (<= MIN(maxDictSize, 64 KB)).
This function is always successful, and expects its arguments to be valid.
To this end, let's remind that (NULL,0) is valid,
but (NULL,!0) is not, and will result in a segfault (or assert() depending on compilation mode).

**Call shape:**

```lm2
archive\lz4\saveDictHC(streamHCPtr := input_streamHCPtr; safeBuffer := input_safeBuffer; maxDictSize := input_maxDictSize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lz4hc.c:1851](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4hc.c#L1851) · [lz4hc.h:181](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4hc.h#L181) · [lz4hc.h:188](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4hc.h#L188)


<a id="method-capi_b22312df03c82294"></a>
## `LZ4_setCompressionLevel`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `LZ4_streamHCPtr` | `LZ4_streamHC_t *` | Parameter of the source C declaration. |
| `compressionLevel` | `int` | Parameter of the source C declaration. |

```c
LZ4LIB_STATIC_API void LZ4_setCompressionLevel ( LZ4_streamHC_t * LZ4_streamHCPtr , int compressionLevel )
```

v1.8.0+ (experimental) It's possible to change compression level between successive invocations of LZ4_compress_HC_continue*() for dynamic adaptation.

**Native result:** `void`.

**Call shape:**

```lm2
archive\lz4\setCompressionLevel(LZ4_streamHCPtr := input_LZ4_streamHCPtr; compressionLevel := input_compressionLevel)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lz4hc.h:333](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4hc.h#L333) · [lz4hc.h:338](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4hc.h#L338)


<a id="method-capi_33fee554de88eff4"></a>
## `LZ4_setStreamDecode`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `LZ4_streamDecode` | `LZ4_streamDecode_t *` | Parameter of the source C declaration. |
| `dictionary` | `const char *` | Parameter of the source C declaration. |
| `dictSize` | `int` | Parameter of the source C declaration. |

```c
LZ4LIB_API int LZ4_setStreamDecode ( LZ4_streamDecode_t * LZ4_streamDecode , const char * dictionary , int dictSize )
```

An LZ4_streamDecode_t context can be allocated once and re-used multiple times. Use this function to start decompression of a new stream of blocks. A dictionary can optionally be set. Use NULL or size 0 for a reset order. Dictionary is presumed stable : it must remain accessible and unmodified during next decompression.

LZ4_setStreamDecode() :
Use this function to instruct where to find the dictionary.
This function is not necessary if previous data is still available where it was decoded.
Loading a size of 0 is allowed (same effect as no dictionary).

**Result:** : 1 if OK, 0 if error

**Call shape:**

```lm2
archive\lz4\setStreamDecode(LZ4_streamDecode := input_LZ4_streamDecode; dictionary := input_dictionary; dictSize := input_dictSize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lz4.c:2701](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.c#L2701) · [lz4.h:479](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L479) · [lz4.h:486](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L486)


<a id="method-capi_a3e61d7d0c1b5b30"></a>
## `LZ4_sizeofState`

### Arguments

No arguments.

```c
LZ4LIB_API int LZ4_sizeofState ( void )
```

Same as LZ4_compress_fast(), using an externally allocated memory space for its state. Use LZ4_sizeofState() to know how much memory must be allocated, and allocate it on 8-bytes boundaries (using `malloc()` typically). Then, provide this buffer as `void* state` to compression function.

**Native result:** `int`.

**Call shape:**

```lm2
archive\lz4\sizeofState()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [lz4.h:246](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L246) · [lz4.h:252](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L252)


<a id="method-capi_1622b4c3fd922208"></a>
## `LZ4_sizeofStateHC`

### Arguments

No arguments.

```c
LZ4LIB_API int LZ4_sizeofStateHC ( void )
```

Same as LZ4_compress_HC(), but using an externally allocated memory segment for `state`. `state` size is provided by LZ4_sizeofStateHC(). Memory segment must be aligned on 8-bytes boundaries (which a normal malloc() should do properly).

**Native result:** `int`.

**Call shape:**

```lm2
archive\lz4\sizeofStateHC()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [lz4hc.h:77](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4hc.h#L77) · [lz4hc.h:82](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4hc.h#L82)


<a id="method-capi_f872f19f87a72ee1"></a>
## `LZ4_versionNumber`

### Arguments

No arguments.

```c
LZ4LIB_API int LZ4_versionNumber ( void )
```

< library version number; useful to check dll version; requires v1.3.0+

-************************************
Local Utils
************************************

**Native result:** `int`.

**Call shape:**

```lm2
archive\lz4\versionNumber()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [lz4.c:774](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.c#L774) · [lz4.h:146](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L146) · [lz4.h:146](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L146)


<a id="method-capi_0e8e0a9aaf11a490"></a>
## `LZ4_versionString`

### Arguments

No arguments.

```c
LZ4LIB_API const char * LZ4_versionString ( void )
```

< library version string; useful to check dll version; requires v1.7.5+

**Native result:** `const char *`.

**Call shape:**

```lm2
archive\lz4\versionString()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [lz4.h:147](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L147) · [lz4.h:147](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L147)


<a id="method-capi_333a3dcb43470d1b"></a>
## `XXH32`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `input` | `const void *` | Parameter of the source C declaration. |
| `length` | `size_t` | Parameter of the source C declaration. |
| `seed` | `unsigned int` | Parameter of the source C declaration. |

```c
XXH_PUBLIC_API XXH32_hash_t XXH32 ( const void * input , size_t length , unsigned int seed )
```

Calculate the 32-bit hash of sequence "length" bytes stored at memory address "input". The memory between input & input+length must be valid (allocated and read-accessible). "seed" can be used to alter the result predictably. Speed on Core 2 Duo @ 3 GHz (single thread, SMHasher benchmark) : 5.4 GB/s

**Native result:** `XXH32_hash_t`.

**Call shape:**

```lm2
archive\lz4\XXH32(input := input_input; length := input_length; seed := input_seed)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [xxhash.h:164](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L164) · [xxhash.h:169](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L169)


<a id="method-capi_74b63ddd20e0abce"></a>
## `XXH32_canonicalFromHash`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dst` | `XXH32_canonical_t *` | Parameter of the source C declaration. |
| `hash` | `XXH32_hash_t` | Parameter of the source C declaration. |

```c
XXH_PUBLIC_API void XXH32_canonicalFromHash ( XXH32_canonical_t * dst , XXH32_hash_t hash )
```

Default XXH result types are basic unsigned 32 and 64 bits. The canonical representation follows human-readable write convention, aka big-endian (large digits first). These functions allow transformation of hash result into and from its canonical format. This way, hash values can be written into a file or buffer, remaining comparable across different systems.

**Native result:** `void`.

**Call shape:**

```lm2
archive\lz4\XXH32_canonicalFromHash(dst := input_dst; hash := input_hash)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [xxhash.c:559](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.c#L559) · [xxhash.h:205](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L205)


<a id="method-capi_839cae9e58b5db87"></a>
## `XXH32_copyState`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dst_state` | `XXH32_state_t *` | Parameter of the source C declaration. |
| `src_state` | `const XXH32_state_t *` | Parameter of the source C declaration. |

```c
XXH_PUBLIC_API void XXH32_copyState ( XXH32_state_t * dst_state , const XXH32_state_t * src_state )
```

**Native result:** `void`.

**Call shape:**

```lm2
archive\lz4\XXH32_copyState(dst_state := input_dst_state; src_state := input_src_state)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [xxhash.h:175](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L175)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_2bc8cd91c141b3fd"></a>
## `XXH32_createState`

### Arguments

No arguments.

```c
XXH_PUBLIC_API XXH32_state_t * XXH32_createState ( void )
```

====== Hash streaming ======

**Native result:** `XXH32_state_t *`.

**Call shape:**

```lm2
archive\lz4\XXH32_createState()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [xxhash.c:420](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.c#L420) · [xxhash.h:173](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L173)


<a id="method-capi_020d9f7dd118c06e"></a>
## `XXH32_digest`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `statePtr` | `const XXH32_state_t *` | Parameter of the source C declaration. |

```c
XXH_PUBLIC_API XXH32_hash_t XXH32_digest ( const XXH32_state_t * statePtr )
```

**Native result:** `XXH32_hash_t`.

**Call shape:**

```lm2
archive\lz4\XXH32_digest(statePtr := input_statePtr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [xxhash.h:179](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L179)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_83575a233cf6f418"></a>
## `XXH32_freeState`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `statePtr` | `XXH32_state_t *` | Parameter of the source C declaration. |

```c
XXH_PUBLIC_API XXH_errorcode XXH32_freeState ( XXH32_state_t * statePtr )
```

**Native result:** `XXH_errorcode`.

**Call shape:**

```lm2
archive\lz4\XXH32_freeState(statePtr := input_statePtr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [xxhash.h:174](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L174)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e2a6119f38bb68b7"></a>
## `XXH32_hashFromCanonical`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `src` | `const XXH32_canonical_t *` | Parameter of the source C declaration. |

```c
XXH_PUBLIC_API XXH32_hash_t XXH32_hashFromCanonical ( const XXH32_canonical_t * src )
```

**Native result:** `XXH32_hash_t`.

**Call shape:**

```lm2
archive\lz4\XXH32_hashFromCanonical(src := input_src)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [xxhash.h:206](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L206)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a0f7e7b9b288a477"></a>
## `XXH32_reset`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `statePtr` | `XXH32_state_t *` | Parameter of the source C declaration. |
| `seed` | `unsigned int` | Parameter of the source C declaration. |

```c
XXH_PUBLIC_API XXH_errorcode XXH32_reset ( XXH32_state_t * statePtr , unsigned int seed )
```

**Native result:** `XXH_errorcode`.

**Call shape:**

```lm2
archive\lz4\XXH32_reset(statePtr := input_statePtr; seed := input_seed)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [xxhash.h:177](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L177)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_4ad88edf4fda95e9"></a>
## `XXH32_update`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `statePtr` | `XXH32_state_t *` | Parameter of the source C declaration. |
| `input` | `const void *` | Parameter of the source C declaration. |
| `length` | `size_t` | Parameter of the source C declaration. |

```c
XXH_PUBLIC_API XXH_errorcode XXH32_update ( XXH32_state_t * statePtr , const void * input , size_t length )
```

**Native result:** `XXH_errorcode`.

**Call shape:**

```lm2
archive\lz4\XXH32_update(statePtr := input_statePtr; input := input_input; length := input_length)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [xxhash.h:178](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L178)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_13faa360c257c582"></a>
## `XXH64`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `input` | `const void *` | Parameter of the source C declaration. |
| `length` | `size_t` | Parameter of the source C declaration. |
| `seed` | `unsigned long long` | Parameter of the source C declaration. |

```c
XXH_PUBLIC_API XXH64_hash_t XXH64 ( const void * input , size_t length , unsigned long long seed )
```

Calculate the 64-bit hash of sequence of length "len" stored at memory address "input". "seed" can be used to alter the result predictably. This function runs faster on 64-bit systems, but slower on 32-bit systems (see benchmark).

**Native result:** `XXH64_hash_t`.

**Call shape:**

```lm2
archive\lz4\XXH64(input := input_input; length := input_length; seed := input_seed)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [xxhash.h:221](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L221) · [xxhash.h:226](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L226)


<a id="method-capi_4850cb63b001141c"></a>
## `XXH64_canonicalFromHash`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dst` | `XXH64_canonical_t *` | Parameter of the source C declaration. |
| `hash` | `XXH64_hash_t` | Parameter of the source C declaration. |

```c
XXH_PUBLIC_API void XXH64_canonicalFromHash ( XXH64_canonical_t * dst , XXH64_hash_t hash )
```

====== Canonical representation ======

**Native result:** `void`.

**Call shape:**

```lm2
archive\lz4\XXH64_canonicalFromHash(dst := input_dst; hash := input_hash)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [xxhash.c:1016](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.c#L1016) · [xxhash.h:240](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L240)


<a id="method-capi_eb9459af6144c1f8"></a>
## `XXH64_copyState`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dst_state` | `XXH64_state_t *` | Parameter of the source C declaration. |
| `src_state` | `const XXH64_state_t *` | Parameter of the source C declaration. |

```c
XXH_PUBLIC_API void XXH64_copyState ( XXH64_state_t * dst_state , const XXH64_state_t * src_state )
```

**Native result:** `void`.

**Call shape:**

```lm2
archive\lz4\XXH64_copyState(dst_state := input_dst_state; src_state := input_src_state)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [xxhash.h:232](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L232)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a45be822702e4ae1"></a>
## `XXH64_createState`

### Arguments

No arguments.

```c
XXH_PUBLIC_API XXH64_state_t * XXH64_createState ( void )
```

====== Hash Streaming ======

**Native result:** `XXH64_state_t *`.

**Call shape:**

```lm2
archive\lz4\XXH64_createState()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [xxhash.c:881](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.c#L881) · [xxhash.h:230](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L230)


<a id="method-capi_c568af6e247c2597"></a>
## `XXH64_digest`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `statePtr` | `const XXH64_state_t *` | Parameter of the source C declaration. |

```c
XXH_PUBLIC_API XXH64_hash_t XXH64_digest ( const XXH64_state_t * statePtr )
```

**Native result:** `XXH64_hash_t`.

**Call shape:**

```lm2
archive\lz4\XXH64_digest(statePtr := input_statePtr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [xxhash.h:236](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L236)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e62966bfeb11cfe7"></a>
## `XXH64_freeState`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `statePtr` | `XXH64_state_t *` | Parameter of the source C declaration. |

```c
XXH_PUBLIC_API XXH_errorcode XXH64_freeState ( XXH64_state_t * statePtr )
```

**Native result:** `XXH_errorcode`.

**Call shape:**

```lm2
archive\lz4\XXH64_freeState(statePtr := input_statePtr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [xxhash.h:231](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L231)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_6dc86d289022441e"></a>
## `XXH64_hashFromCanonical`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `src` | `const XXH64_canonical_t *` | Parameter of the source C declaration. |

```c
XXH_PUBLIC_API XXH64_hash_t XXH64_hashFromCanonical ( const XXH64_canonical_t * src )
```

**Native result:** `XXH64_hash_t`.

**Call shape:**

```lm2
archive\lz4\XXH64_hashFromCanonical(src := input_src)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [xxhash.h:241](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L241)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_882563d7a1ae60e3"></a>
## `XXH64_reset`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `statePtr` | `XXH64_state_t *` | Parameter of the source C declaration. |
| `seed` | `unsigned long long` | Parameter of the source C declaration. |

```c
XXH_PUBLIC_API XXH_errorcode XXH64_reset ( XXH64_state_t * statePtr , unsigned long long seed )
```

**Native result:** `XXH_errorcode`.

**Call shape:**

```lm2
archive\lz4\XXH64_reset(statePtr := input_statePtr; seed := input_seed)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [xxhash.h:234](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L234)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_2d6bc3e529cc381f"></a>
## `XXH64_update`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `statePtr` | `XXH64_state_t *` | Parameter of the source C declaration. |
| `input` | `const void *` | Parameter of the source C declaration. |
| `length` | `size_t` | Parameter of the source C declaration. |

```c
XXH_PUBLIC_API XXH_errorcode XXH64_update ( XXH64_state_t * statePtr , const void * input , size_t length )
```

**Native result:** `XXH_errorcode`.

**Call shape:**

```lm2
archive\lz4\XXH64_update(statePtr := input_statePtr; input := input_input; length := input_length)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [xxhash.h:235](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L235)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_06f3187ba047c0ca"></a>
## `XXH_versionNumber`

### Arguments

No arguments.

```c
XXH_PUBLIC_API unsigned XXH_versionNumber ( void )
```

************************************ Version *************************************

**Native result:** `unsigned`.

**Call shape:**

```lm2
archive\lz4\XXH_versionNumber()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [xxhash.h:149](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L149) · [xxhash.h:156](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L156)
