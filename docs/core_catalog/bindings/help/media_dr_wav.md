# media:dr_wav — method reference

Pinned source version: `0.14.7`. License: Unlicense OR MIT-0.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

<a id="method-capi_50ba181697b2e286"></a>
## `drwav_alaw_to_f32`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pOut` | `float *` | Parameter of the source C declaration. |
| `pIn` | `const drwav_uint8 *` | Parameter of the source C declaration. |
| `sampleCount` | `size_t` | Parameter of the source C declaration. |

```c
DRWAV_API void drwav_alaw_to_f32 ( float * pOut , const drwav_uint8 * pIn , size_t sampleCount )
```

Low-level function for converting A-law samples to IEEE 32-bit floating point samples.

**Native result:** `void`.

**Call shape:**

```lm2
audio\dr_wav\drwav_alaw_to_f32(pOut := input_pOut; pIn := input_pIn; sampleCount := input_sampleCount)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dr_wav.h:1193](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1193) · [dr_wav.h:1194](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1194)


<a id="method-capi_ab16f5d45c205097"></a>
## `drwav_alaw_to_s16`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pOut` | `drwav_int16 *` | Parameter of the source C declaration. |
| `pIn` | `const drwav_uint8 *` | Parameter of the source C declaration. |
| `sampleCount` | `size_t` | Parameter of the source C declaration. |

```c
DRWAV_API void drwav_alaw_to_s16 ( drwav_int16 * pOut , const drwav_uint8 * pIn , size_t sampleCount )
```

Low-level function for converting A-law samples to signed 16-bit PCM samples.

**Native result:** `void`.

**Call shape:**

```lm2
audio\dr_wav\drwav_alaw_to_s16(pOut := input_pOut; pIn := input_pIn; sampleCount := input_sampleCount)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dr_wav.h:1158](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1158) · [dr_wav.h:1159](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1159)


<a id="method-capi_f88f3b8907790d75"></a>
## `drwav_alaw_to_s32`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pOut` | `drwav_int32 *` | Parameter of the source C declaration. |
| `pIn` | `const drwav_uint8 *` | Parameter of the source C declaration. |
| `sampleCount` | `size_t` | Parameter of the source C declaration. |

```c
DRWAV_API void drwav_alaw_to_s32 ( drwav_int32 * pOut , const drwav_uint8 * pIn , size_t sampleCount )
```

Low-level function for converting A-law samples to signed 32-bit PCM samples.

**Native result:** `void`.

**Call shape:**

```lm2
audio\dr_wav\drwav_alaw_to_s32(pOut := input_pOut; pIn := input_pIn; sampleCount := input_sampleCount)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dr_wav.h:1228](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1228) · [dr_wav.h:1229](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1229)


<a id="method-capi_a879fc2356f232b2"></a>
## `drwav_bytes_to_f32`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `data` | `const drwav_uint8 *` | Parameter of the source C declaration. |

```c
DRWAV_API float drwav_bytes_to_f32 ( const drwav_uint8 * data )
```

**Native result:** `float`.

**Call shape:**

```lm2
audio\dr_wav\drwav_bytes_to_f32(data := input_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dr_wav.h:1337](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1337)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_019ad58396e9b129"></a>
## `drwav_bytes_to_s16`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `data` | `const drwav_uint8 *` | Parameter of the source C declaration. |

```c
DRWAV_API drwav_int16 drwav_bytes_to_s16 ( const drwav_uint8 * data )
```

**Native result:** `drwav_int16`.

**Call shape:**

```lm2
audio\dr_wav\drwav_bytes_to_s16(data := input_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dr_wav.h:1332](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1332)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d3ac8e0380cf3b81"></a>
## `drwav_bytes_to_s32`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `data` | `const drwav_uint8 *` | Parameter of the source C declaration. |

```c
DRWAV_API drwav_int32 drwav_bytes_to_s32 ( const drwav_uint8 * data )
```

**Native result:** `drwav_int32`.

**Call shape:**

```lm2
audio\dr_wav\drwav_bytes_to_s32(data := input_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dr_wav.h:1334](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1334)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_282be5d5b487e620"></a>
## `drwav_bytes_to_s64`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `data` | `const drwav_uint8 *` | Parameter of the source C declaration. |

```c
DRWAV_API drwav_int64 drwav_bytes_to_s64 ( const drwav_uint8 * data )
```

**Native result:** `drwav_int64`.

**Call shape:**

```lm2
audio\dr_wav\drwav_bytes_to_s64(data := input_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dr_wav.h:1336](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1336)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_2a94760335a88863"></a>
## `drwav_bytes_to_u16`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `data` | `const drwav_uint8 *` | Parameter of the source C declaration. |

```c
DRWAV_API drwav_uint16 drwav_bytes_to_u16 ( const drwav_uint8 * data )
```

Converts bytes from a wav stream to a sized type of native endian.

**Native result:** `drwav_uint16`.

**Call shape:**

```lm2
audio\dr_wav\drwav_bytes_to_u16(data := input_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dr_wav.h:1330](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1330) · [dr_wav.h:1331](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1331)


<a id="method-capi_b21078314434359a"></a>
## `drwav_bytes_to_u32`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `data` | `const drwav_uint8 *` | Parameter of the source C declaration. |

```c
DRWAV_API drwav_uint32 drwav_bytes_to_u32 ( const drwav_uint8 * data )
```

**Native result:** `drwav_uint32`.

**Call shape:**

```lm2
audio\dr_wav\drwav_bytes_to_u32(data := input_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dr_wav.h:1333](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1333)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a30e011ce2be5874"></a>
## `drwav_bytes_to_u64`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `data` | `const drwav_uint8 *` | Parameter of the source C declaration. |

```c
DRWAV_API drwav_uint64 drwav_bytes_to_u64 ( const drwav_uint8 * data )
```

**Native result:** `drwav_uint64`.

**Call shape:**

```lm2
audio\dr_wav\drwav_bytes_to_u64(data := input_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dr_wav.h:1335](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1335)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_5cb3d4533bf79bda"></a>
## `drwav_f32_to_s16`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pOut` | `drwav_int16 *` | Parameter of the source C declaration. |
| `pIn` | `const float *` | Parameter of the source C declaration. |
| `sampleCount` | `size_t` | Parameter of the source C declaration. |

```c
DRWAV_API void drwav_f32_to_s16 ( drwav_int16 * pOut , const float * pIn , size_t sampleCount )
```

Low-level function for converting IEEE 32-bit floating point samples to signed 16-bit PCM samples.

**Native result:** `void`.

**Call shape:**

```lm2
audio\dr_wav\drwav_f32_to_s16(pOut := input_pOut; pIn := input_pIn; sampleCount := input_sampleCount)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dr_wav.h:1152](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1152) · [dr_wav.h:1153](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1153)


<a id="method-capi_57774f7e9170ec67"></a>
## `drwav_f32_to_s32`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pOut` | `drwav_int32 *` | Parameter of the source C declaration. |
| `pIn` | `const float *` | Parameter of the source C declaration. |
| `sampleCount` | `size_t` | Parameter of the source C declaration. |

```c
DRWAV_API void drwav_f32_to_s32 ( drwav_int32 * pOut , const float * pIn , size_t sampleCount )
```

Low-level function for converting IEEE 32-bit floating point samples to signed 32-bit PCM samples.

**Native result:** `void`.

**Call shape:**

```lm2
audio\dr_wav\drwav_f32_to_s32(pOut := input_pOut; pIn := input_pIn; sampleCount := input_sampleCount)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dr_wav.h:1222](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1222) · [dr_wav.h:1223](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1223)


<a id="method-capi_489b6061adc0fe7f"></a>
## `drwav_f64_to_f32`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pOut` | `float *` | Parameter of the source C declaration. |
| `pIn` | `const double *` | Parameter of the source C declaration. |
| `sampleCount` | `size_t` | Parameter of the source C declaration. |

```c
DRWAV_API void drwav_f64_to_f32 ( float * pOut , const double * pIn , size_t sampleCount )
```

Low-level function for converting IEEE 64-bit floating point samples to IEEE 32-bit floating point samples.

**Native result:** `void`.

**Call shape:**

```lm2
audio\dr_wav\drwav_f64_to_f32(pOut := input_pOut; pIn := input_pIn; sampleCount := input_sampleCount)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dr_wav.h:1190](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1190) · [dr_wav.h:1191](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1191)


<a id="method-capi_68c40252bc7395a7"></a>
## `drwav_f64_to_s16`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pOut` | `drwav_int16 *` | Parameter of the source C declaration. |
| `pIn` | `const double *` | Parameter of the source C declaration. |
| `sampleCount` | `size_t` | Parameter of the source C declaration. |

```c
DRWAV_API void drwav_f64_to_s16 ( drwav_int16 * pOut , const double * pIn , size_t sampleCount )
```

Low-level function for converting IEEE 64-bit floating point samples to signed 16-bit PCM samples.

**Native result:** `void`.

**Call shape:**

```lm2
audio\dr_wav\drwav_f64_to_s16(pOut := input_pOut; pIn := input_pIn; sampleCount := input_sampleCount)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dr_wav.h:1155](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1155) · [dr_wav.h:1156](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1156)


<a id="method-capi_d1769036ef2fabe2"></a>
## `drwav_f64_to_s32`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pOut` | `drwav_int32 *` | Parameter of the source C declaration. |
| `pIn` | `const double *` | Parameter of the source C declaration. |
| `sampleCount` | `size_t` | Parameter of the source C declaration. |

```c
DRWAV_API void drwav_f64_to_s32 ( drwav_int32 * pOut , const double * pIn , size_t sampleCount )
```

Low-level function for converting IEEE 64-bit floating point samples to signed 32-bit PCM samples.

**Native result:** `void`.

**Call shape:**

```lm2
audio\dr_wav\drwav_f64_to_s32(pOut := input_pOut; pIn := input_pIn; sampleCount := input_sampleCount)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dr_wav.h:1225](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1225) · [dr_wav.h:1226](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1226)


<a id="method-capi_889c7ea4839bccac"></a>
## `drwav_fmt_get_format`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pFMT` | `const drwav_fmt *` | Parameter of the source C declaration. |

```c
DRWAV_API drwav_uint16 drwav_fmt_get_format ( const drwav_fmt * pFMT )
```

**Native result:** `drwav_uint16`.

**Call shape:**

```lm2
audio\dr_wav\drwav_fmt_get_format(pFMT := input_pFMT)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dr_wav.h:381](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L381)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_001fdb51ec9c13d9"></a>
## `drwav_fourcc_equal`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `const drwav_uint8 *` | Parameter of the source C declaration. |
| `b` | `const char *` | Parameter of the source C declaration. |

```c
DRWAV_API drwav_bool32 drwav_fourcc_equal ( const drwav_uint8 * a , const char * b )
```

Compares a four-character-code for the purpose of checking the type of a RIFF chunk.

**Native result:** `drwav_bool32`.

**Call shape:**

```lm2
audio\dr_wav\drwav_fourcc_equal(a := input_a; b := input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dr_wav.h:1342](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1342) · [dr_wav.h:1343](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1343)


<a id="method-capi_4a4b1f85831acf7e"></a>
## `drwav_free`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `void *` | Parameter of the source C declaration. |
| `pAllocationCallbacks` | `const drwav_allocation_callbacks *` | Parameter of the source C declaration. |

```c
DRWAV_API void drwav_free ( void * p , const drwav_allocation_callbacks * pAllocationCallbacks )
```

Frees data that was allocated internally by dr_wav.

**Native result:** `void`.

**Call shape:**

```lm2
audio\dr_wav\drwav_free(p := input_p; pAllocationCallbacks := input_pAllocationCallbacks)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dr_wav.h:1327](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1327) · [dr_wav.h:1328](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1328)


<a id="method-capi_68d4c98938a7aa04"></a>
## `drwav_get_cursor_in_pcm_frames`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pWav` | `drwav *` | Parameter of the source C declaration. |
| `pCursor` | `drwav_uint64 *` | Parameter of the source C declaration. |

```c
DRWAV_API drwav_result drwav_get_cursor_in_pcm_frames ( drwav * pWav , drwav_uint64 * pCursor )
```

Retrieves the current read position in pcm frames.

**Native result:** `drwav_result`.

**Call shape:**

```lm2
audio\dr_wav\drwav_get_cursor_in_pcm_frames(pWav := input_pWav; pCursor := input_pCursor)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dr_wav.h:1097](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1097) · [dr_wav.h:1100](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1100)


<a id="method-capi_f215a85078f5a346"></a>
## `drwav_get_length_in_pcm_frames`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pWav` | `drwav *` | Parameter of the source C declaration. |
| `pLength` | `drwav_uint64 *` | Parameter of the source C declaration. |

```c
DRWAV_API drwav_result drwav_get_length_in_pcm_frames ( drwav * pWav , drwav_uint64 * pLength )
```

Retrieves the length of the file.

**Native result:** `drwav_result`.

**Call shape:**

```lm2
audio\dr_wav\drwav_get_length_in_pcm_frames(pWav := input_pWav; pLength := input_pLength)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dr_wav.h:1102](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1102) · [dr_wav.h:1105](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1105)


<a id="method-capi_38e735d69d31ee59"></a>
## `drwav_guid_equal`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `const drwav_uint8 [ 16 ]` | Parameter of the source C declaration. |
| `b` | `const drwav_uint8 [ 16 ]` | Parameter of the source C declaration. |

```c
DRWAV_API drwav_bool32 drwav_guid_equal ( const drwav_uint8 a [ 16 ] , const drwav_uint8 b [ 16 ] )
```

Compares a GUID for the purpose of checking the type of a Wave64 chunk.

**Native result:** `drwav_bool32`.

**Call shape:**

```lm2
audio\dr_wav\drwav_guid_equal(a := input_a; b := input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dr_wav.h:1339](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1339) · [dr_wav.h:1340](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1340)


<a id="method-capi_bf92eed806b5b001"></a>
## `drwav_init`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pWav` | `drwav *` | Parameter of the source C declaration. |
| `onRead` | `drwav_read_proc` | Parameter of the source C declaration. |
| `onSeek` | `drwav_seek_proc` | Parameter of the source C declaration. |
| `onTell` | `drwav_tell_proc` | Parameter of the source C declaration. |
| `pUserData` | `void *` | Parameter of the source C declaration. |
| `pAllocationCallbacks` | `const drwav_allocation_callbacks *` | Parameter of the source C declaration. |

```c
DRWAV_API drwav_bool32 drwav_init ( drwav * pWav , drwav_read_proc onRead , drwav_seek_proc onSeek , drwav_tell_proc onTell , void * pUserData , const drwav_allocation_callbacks * pAllocationCallbacks )
```

Initializes a pre-allocated drwav object for reading.

pWav                         [out]          A pointer to the drwav object being initialized.
onRead                       [in]           The function to call when data needs to be read from the client.
onSeek                       [in]           The function to call when the read position of the client data needs to move.
onChunk                      [in, optional] The function to call when a chunk is enumerated at initialized time.
pUserData, pReadSeekUserData [in, optional] A pointer to application defined data that will be passed to onRead and onSeek.
pChunkUserData               [in, optional] A pointer to application defined data that will be passed to onChunk.
flags                        [in, optional] A set of flags for controlling how things are loaded.

Returns true if successful; false otherwise.

Close the loader with drwav_uninit().

This is the lowest level function for initializing a WAV file. You can also use drwav_init_file() and drwav_init_memory()
to open the stream from a file or from a block of memory respectively.

Possible values for flags:
DRWAV_SEQUENTIAL: Never perform a backwards seek while loading. This disables the chunk callback and will cause this function
to return as soon as the data chunk is found. Any chunks after the data chunk will be ignored.

drwav_init() is equivalent to "drwav_init_ex(pWav, onRead, onSeek, NULL, pUserData, NULL, 0);".

The onChunk callback is not called for the WAVE or FMT chunks. The contents of the FMT chunk can be read from pWav->fmt
after the function returns.

See also: drwav_init_file(), drwav_init_memory(), drwav_uninit()

**Native result:** `drwav_bool32`.

**Call shape:**

```lm2
audio\dr_wav\drwav_init(pWav := input_pWav; onRead := input_onRead; onSeek := input_onSeek; onTell := input_onTell; pUserData := input_pUserData; pAllocationCallbacks := input_pAllocationCallbacks)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dr_wav.h:967](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L967) · [dr_wav.h:996](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L996)


<a id="method-capi_664a01799b441110"></a>
## `drwav_init_ex`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pWav` | `drwav *` | Parameter of the source C declaration. |
| `onRead` | `drwav_read_proc` | Parameter of the source C declaration. |
| `onSeek` | `drwav_seek_proc` | Parameter of the source C declaration. |
| `onTell` | `drwav_tell_proc` | Parameter of the source C declaration. |
| `onChunk` | `drwav_chunk_proc` | Parameter of the source C declaration. |
| `pReadSeekTellUserData` | `void *` | Parameter of the source C declaration. |
| `pChunkUserData` | `void *` | Parameter of the source C declaration. |
| `flags` | `drwav_uint32` | Parameter of the source C declaration. |
| `pAllocationCallbacks` | `const drwav_allocation_callbacks *` | Parameter of the source C declaration. |

```c
DRWAV_API drwav_bool32 drwav_init_ex ( drwav * pWav , drwav_read_proc onRead , drwav_seek_proc onSeek , drwav_tell_proc onTell , drwav_chunk_proc onChunk , void * pReadSeekTellUserData , void * pChunkUserData , drwav_uint32 flags , const drwav_allocation_callbacks * pAllocationCallbacks )
```

**Native result:** `drwav_bool32`.

**Call shape:**

```lm2
audio\dr_wav\drwav_init_ex(pWav := input_pWav; onRead := input_onRead; onSeek := input_onSeek; onTell := input_onTell; onChunk := input_onChunk; pReadSeekTellUserData := input_pReadSeekTellUserData; pChunkUserData := input_pChunkUserData; flags := input_flags; pAllocationCallbacks := input_pAllocationCallbacks)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dr_wav.h:997](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L997)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1d78958808f43284"></a>
## `drwav_init_file`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pWav` | `drwav *` | Parameter of the source C declaration. |
| `filename` | `const char *` | Parameter of the source C declaration. |
| `pAllocationCallbacks` | `const drwav_allocation_callbacks *` | Parameter of the source C declaration. |

```c
DRWAV_API drwav_bool32 drwav_init_file ( drwav * pWav , const char * filename , const drwav_allocation_callbacks * pAllocationCallbacks )
```

Helper for initializing a wave file for reading using stdio.

This holds the internal FILE object until drwav_uninit() is called. Keep this in mind if you're caching drwav
objects because the operating system may restrict the number of file handles an application can have open at
any given time.

**Native result:** `drwav_bool32`.

**Call shape:**

```lm2
audio\dr_wav\drwav_init_file(pWav := input_pWav; filename := input_filename; pAllocationCallbacks := input_pAllocationCallbacks)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dr_wav.h:1240](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1240) · [dr_wav.h:1247](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1247)


<a id="method-capi_bdb4ba251bae1f39"></a>
## `drwav_init_file_ex`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pWav` | `drwav *` | Parameter of the source C declaration. |
| `filename` | `const char *` | Parameter of the source C declaration. |
| `onChunk` | `drwav_chunk_proc` | Parameter of the source C declaration. |
| `pChunkUserData` | `void *` | Parameter of the source C declaration. |
| `flags` | `drwav_uint32` | Parameter of the source C declaration. |
| `pAllocationCallbacks` | `const drwav_allocation_callbacks *` | Parameter of the source C declaration. |

```c
DRWAV_API drwav_bool32 drwav_init_file_ex ( drwav * pWav , const char * filename , drwav_chunk_proc onChunk , void * pChunkUserData , drwav_uint32 flags , const drwav_allocation_callbacks * pAllocationCallbacks )
```

**Native result:** `drwav_bool32`.

**Call shape:**

```lm2
audio\dr_wav\drwav_init_file_ex(pWav := input_pWav; filename := input_filename; onChunk := input_onChunk; pChunkUserData := input_pChunkUserData; flags := input_flags; pAllocationCallbacks := input_pAllocationCallbacks)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dr_wav.h:1248](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1248)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_0dbcb2b914e434eb"></a>
## `drwav_init_file_ex_w`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pWav` | `drwav *` | Parameter of the source C declaration. |
| `filename` | `const wchar_t *` | Parameter of the source C declaration. |
| `onChunk` | `drwav_chunk_proc` | Parameter of the source C declaration. |
| `pChunkUserData` | `void *` | Parameter of the source C declaration. |
| `flags` | `drwav_uint32` | Parameter of the source C declaration. |
| `pAllocationCallbacks` | `const drwav_allocation_callbacks *` | Parameter of the source C declaration. |

```c
DRWAV_API drwav_bool32 drwav_init_file_ex_w ( drwav * pWav , const wchar_t * filename , drwav_chunk_proc onChunk , void * pChunkUserData , drwav_uint32 flags , const drwav_allocation_callbacks * pAllocationCallbacks )
```

**Native result:** `drwav_bool32`.

**Call shape:**

```lm2
audio\dr_wav\drwav_init_file_ex_w(pWav := input_pWav; filename := input_filename; onChunk := input_onChunk; pChunkUserData := input_pChunkUserData; flags := input_flags; pAllocationCallbacks := input_pAllocationCallbacks)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dr_wav.h:1250](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1250)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ae6952e90e5b4c19"></a>
## `drwav_init_file_w`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pWav` | `drwav *` | Parameter of the source C declaration. |
| `filename` | `const wchar_t *` | Parameter of the source C declaration. |
| `pAllocationCallbacks` | `const drwav_allocation_callbacks *` | Parameter of the source C declaration. |

```c
DRWAV_API drwav_bool32 drwav_init_file_w ( drwav * pWav , const wchar_t * filename , const drwav_allocation_callbacks * pAllocationCallbacks )
```

**Native result:** `drwav_bool32`.

**Call shape:**

```lm2
audio\dr_wav\drwav_init_file_w(pWav := input_pWav; filename := input_filename; pAllocationCallbacks := input_pAllocationCallbacks)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dr_wav.h:1249](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1249)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_2f4312725931e61f"></a>
## `drwav_init_file_with_metadata`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pWav` | `drwav *` | Parameter of the source C declaration. |
| `filename` | `const char *` | Parameter of the source C declaration. |
| `flags` | `drwav_uint32` | Parameter of the source C declaration. |
| `pAllocationCallbacks` | `const drwav_allocation_callbacks *` | Parameter of the source C declaration. |

```c
DRWAV_API drwav_bool32 drwav_init_file_with_metadata ( drwav * pWav , const char * filename , drwav_uint32 flags , const drwav_allocation_callbacks * pAllocationCallbacks )
```

**Native result:** `drwav_bool32`.

**Call shape:**

```lm2
audio\dr_wav\drwav_init_file_with_metadata(pWav := input_pWav; filename := input_filename; flags := input_flags; pAllocationCallbacks := input_pAllocationCallbacks)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dr_wav.h:1251](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1251)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_bc9efb2203fd2538"></a>
## `drwav_init_file_with_metadata_w`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pWav` | `drwav *` | Parameter of the source C declaration. |
| `filename` | `const wchar_t *` | Parameter of the source C declaration. |
| `flags` | `drwav_uint32` | Parameter of the source C declaration. |
| `pAllocationCallbacks` | `const drwav_allocation_callbacks *` | Parameter of the source C declaration. |

```c
DRWAV_API drwav_bool32 drwav_init_file_with_metadata_w ( drwav * pWav , const wchar_t * filename , drwav_uint32 flags , const drwav_allocation_callbacks * pAllocationCallbacks )
```

**Native result:** `drwav_bool32`.

**Call shape:**

```lm2
audio\dr_wav\drwav_init_file_with_metadata_w(pWav := input_pWav; filename := input_filename; flags := input_flags; pAllocationCallbacks := input_pAllocationCallbacks)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dr_wav.h:1252](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1252)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_db60c6ab041f16ff"></a>
## `drwav_init_file_write`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pWav` | `drwav *` | Parameter of the source C declaration. |
| `filename` | `const char *` | Parameter of the source C declaration. |
| `pFormat` | `const drwav_data_format *` | Parameter of the source C declaration. |
| `pAllocationCallbacks` | `const drwav_allocation_callbacks *` | Parameter of the source C declaration. |

```c
DRWAV_API drwav_bool32 drwav_init_file_write ( drwav * pWav , const char * filename , const drwav_data_format * pFormat , const drwav_allocation_callbacks * pAllocationCallbacks )
```

Helper for initializing a wave file for writing using stdio.

This holds the internal FILE object until drwav_uninit() is called. Keep this in mind if you're caching drwav
objects because the operating system may restrict the number of file handles an application can have open at
any given time.

**Native result:** `drwav_bool32`.

**Call shape:**

```lm2
audio\dr_wav\drwav_init_file_write(pWav := input_pWav; filename := input_filename; pFormat := input_pFormat; pAllocationCallbacks := input_pAllocationCallbacks)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dr_wav.h:1255](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1255) · [dr_wav.h:1262](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1262)


<a id="method-capi_ac9ae8dcf2e64baf"></a>
## `drwav_init_file_write_sequential`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pWav` | `drwav *` | Parameter of the source C declaration. |
| `filename` | `const char *` | Parameter of the source C declaration. |
| `pFormat` | `const drwav_data_format *` | Parameter of the source C declaration. |
| `totalSampleCount` | `drwav_uint64` | Parameter of the source C declaration. |
| `pAllocationCallbacks` | `const drwav_allocation_callbacks *` | Parameter of the source C declaration. |

```c
DRWAV_API drwav_bool32 drwav_init_file_write_sequential ( drwav * pWav , const char * filename , const drwav_data_format * pFormat , drwav_uint64 totalSampleCount , const drwav_allocation_callbacks * pAllocationCallbacks )
```

**Native result:** `drwav_bool32`.

**Call shape:**

```lm2
audio\dr_wav\drwav_init_file_write_sequential(pWav := input_pWav; filename := input_filename; pFormat := input_pFormat; totalSampleCount := input_totalSampleCount; pAllocationCallbacks := input_pAllocationCallbacks)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dr_wav.h:1263](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1263)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_12e57dc248a5d080"></a>
## `drwav_init_file_write_sequential_pcm_frames`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pWav` | `drwav *` | Parameter of the source C declaration. |
| `filename` | `const char *` | Parameter of the source C declaration. |
| `pFormat` | `const drwav_data_format *` | Parameter of the source C declaration. |
| `totalPCMFrameCount` | `drwav_uint64` | Parameter of the source C declaration. |
| `pAllocationCallbacks` | `const drwav_allocation_callbacks *` | Parameter of the source C declaration. |

```c
DRWAV_API drwav_bool32 drwav_init_file_write_sequential_pcm_frames ( drwav * pWav , const char * filename , const drwav_data_format * pFormat , drwav_uint64 totalPCMFrameCount , const drwav_allocation_callbacks * pAllocationCallbacks )
```

**Native result:** `drwav_bool32`.

**Call shape:**

```lm2
audio\dr_wav\drwav_init_file_write_sequential_pcm_frames(pWav := input_pWav; filename := input_filename; pFormat := input_pFormat; totalPCMFrameCount := input_totalPCMFrameCount; pAllocationCallbacks := input_pAllocationCallbacks)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dr_wav.h:1264](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1264)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1d82ea451ad3ce6c"></a>
## `drwav_init_file_write_sequential_pcm_frames_w`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pWav` | `drwav *` | Parameter of the source C declaration. |
| `filename` | `const wchar_t *` | Parameter of the source C declaration. |
| `pFormat` | `const drwav_data_format *` | Parameter of the source C declaration. |
| `totalPCMFrameCount` | `drwav_uint64` | Parameter of the source C declaration. |
| `pAllocationCallbacks` | `const drwav_allocation_callbacks *` | Parameter of the source C declaration. |

```c
DRWAV_API drwav_bool32 drwav_init_file_write_sequential_pcm_frames_w ( drwav * pWav , const wchar_t * filename , const drwav_data_format * pFormat , drwav_uint64 totalPCMFrameCount , const drwav_allocation_callbacks * pAllocationCallbacks )
```

**Native result:** `drwav_bool32`.

**Call shape:**

```lm2
audio\dr_wav\drwav_init_file_write_sequential_pcm_frames_w(pWav := input_pWav; filename := input_filename; pFormat := input_pFormat; totalPCMFrameCount := input_totalPCMFrameCount; pAllocationCallbacks := input_pAllocationCallbacks)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dr_wav.h:1267](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1267)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_25c77a1b7346429d"></a>
## `drwav_init_file_write_sequential_w`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pWav` | `drwav *` | Parameter of the source C declaration. |
| `filename` | `const wchar_t *` | Parameter of the source C declaration. |
| `pFormat` | `const drwav_data_format *` | Parameter of the source C declaration. |
| `totalSampleCount` | `drwav_uint64` | Parameter of the source C declaration. |
| `pAllocationCallbacks` | `const drwav_allocation_callbacks *` | Parameter of the source C declaration. |

```c
DRWAV_API drwav_bool32 drwav_init_file_write_sequential_w ( drwav * pWav , const wchar_t * filename , const drwav_data_format * pFormat , drwav_uint64 totalSampleCount , const drwav_allocation_callbacks * pAllocationCallbacks )
```

**Native result:** `drwav_bool32`.

**Call shape:**

```lm2
audio\dr_wav\drwav_init_file_write_sequential_w(pWav := input_pWav; filename := input_filename; pFormat := input_pFormat; totalSampleCount := input_totalSampleCount; pAllocationCallbacks := input_pAllocationCallbacks)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dr_wav.h:1266](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1266)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_0b03cdc1bd25015b"></a>
## `drwav_init_file_write_w`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pWav` | `drwav *` | Parameter of the source C declaration. |
| `filename` | `const wchar_t *` | Parameter of the source C declaration. |
| `pFormat` | `const drwav_data_format *` | Parameter of the source C declaration. |
| `pAllocationCallbacks` | `const drwav_allocation_callbacks *` | Parameter of the source C declaration. |

```c
DRWAV_API drwav_bool32 drwav_init_file_write_w ( drwav * pWav , const wchar_t * filename , const drwav_data_format * pFormat , const drwav_allocation_callbacks * pAllocationCallbacks )
```

**Native result:** `drwav_bool32`.

**Call shape:**

```lm2
audio\dr_wav\drwav_init_file_write_w(pWav := input_pWav; filename := input_filename; pFormat := input_pFormat; pAllocationCallbacks := input_pAllocationCallbacks)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dr_wav.h:1265](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1265)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_6ed06742887fccb8"></a>
## `drwav_init_memory`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pWav` | `drwav *` | Parameter of the source C declaration. |
| `data` | `const void *` | Parameter of the source C declaration. |
| `dataSize` | `size_t` | Parameter of the source C declaration. |
| `pAllocationCallbacks` | `const drwav_allocation_callbacks *` | Parameter of the source C declaration. |

```c
DRWAV_API drwav_bool32 drwav_init_memory ( drwav * pWav , const void * data , size_t dataSize , const drwav_allocation_callbacks * pAllocationCallbacks )
```

Helper for initializing a loader from a pre-allocated memory buffer.

This does not create a copy of the data. It is up to the application to ensure the buffer remains valid for
the lifetime of the drwav object.

The buffer should contain the contents of the entire wave file, not just the sample data.

**Native result:** `drwav_bool32`.

**Call shape:**

```lm2
audio\dr_wav\drwav_init_memory(pWav := input_pWav; data := input_data; dataSize := input_dataSize; pAllocationCallbacks := input_pAllocationCallbacks)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dr_wav.h:1270](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1270) · [dr_wav.h:1278](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1278)


<a id="method-capi_9bb5d557a237e455"></a>
## `drwav_init_memory_ex`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pWav` | `drwav *` | Parameter of the source C declaration. |
| `data` | `const void *` | Parameter of the source C declaration. |
| `dataSize` | `size_t` | Parameter of the source C declaration. |
| `onChunk` | `drwav_chunk_proc` | Parameter of the source C declaration. |
| `pChunkUserData` | `void *` | Parameter of the source C declaration. |
| `flags` | `drwav_uint32` | Parameter of the source C declaration. |
| `pAllocationCallbacks` | `const drwav_allocation_callbacks *` | Parameter of the source C declaration. |

```c
DRWAV_API drwav_bool32 drwav_init_memory_ex ( drwav * pWav , const void * data , size_t dataSize , drwav_chunk_proc onChunk , void * pChunkUserData , drwav_uint32 flags , const drwav_allocation_callbacks * pAllocationCallbacks )
```

**Native result:** `drwav_bool32`.

**Call shape:**

```lm2
audio\dr_wav\drwav_init_memory_ex(pWav := input_pWav; data := input_data; dataSize := input_dataSize; onChunk := input_onChunk; pChunkUserData := input_pChunkUserData; flags := input_flags; pAllocationCallbacks := input_pAllocationCallbacks)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dr_wav.h:1279](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1279)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f3e6635e89d45395"></a>
## `drwav_init_memory_with_metadata`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pWav` | `drwav *` | Parameter of the source C declaration. |
| `data` | `const void *` | Parameter of the source C declaration. |
| `dataSize` | `size_t` | Parameter of the source C declaration. |
| `flags` | `drwav_uint32` | Parameter of the source C declaration. |
| `pAllocationCallbacks` | `const drwav_allocation_callbacks *` | Parameter of the source C declaration. |

```c
DRWAV_API drwav_bool32 drwav_init_memory_with_metadata ( drwav * pWav , const void * data , size_t dataSize , drwav_uint32 flags , const drwav_allocation_callbacks * pAllocationCallbacks )
```

**Native result:** `drwav_bool32`.

**Call shape:**

```lm2
audio\dr_wav\drwav_init_memory_with_metadata(pWav := input_pWav; data := input_data; dataSize := input_dataSize; flags := input_flags; pAllocationCallbacks := input_pAllocationCallbacks)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dr_wav.h:1280](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1280)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f98514bfe0f9373f"></a>
## `drwav_init_memory_write`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pWav` | `drwav *` | Parameter of the source C declaration. |
| `ppData` | `void * *` | Parameter of the source C declaration. |
| `pDataSize` | `size_t *` | Parameter of the source C declaration. |
| `pFormat` | `const drwav_data_format *` | Parameter of the source C declaration. |
| `pAllocationCallbacks` | `const drwav_allocation_callbacks *` | Parameter of the source C declaration. |

```c
DRWAV_API drwav_bool32 drwav_init_memory_write ( drwav * pWav , void * * ppData , size_t * pDataSize , const drwav_data_format * pFormat , const drwav_allocation_callbacks * pAllocationCallbacks )
```

Helper for initializing a writer which outputs data to a memory buffer.

dr_wav will manage the memory allocations, however it is up to the caller to free the data with drwav_free().

The buffer will remain allocated even after drwav_uninit() is called. The buffer should not be considered valid
until after drwav_uninit() has been called.

**Native result:** `drwav_bool32`.

**Call shape:**

```lm2
audio\dr_wav\drwav_init_memory_write(pWav := input_pWav; ppData := input_ppData; pDataSize := input_pDataSize; pFormat := input_pFormat; pAllocationCallbacks := input_pAllocationCallbacks)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dr_wav.h:1282](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1282) · [dr_wav.h:1290](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1290)


<a id="method-capi_73d71d2acb2d9525"></a>
## `drwav_init_memory_write_sequential`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pWav` | `drwav *` | Parameter of the source C declaration. |
| `ppData` | `void * *` | Parameter of the source C declaration. |
| `pDataSize` | `size_t *` | Parameter of the source C declaration. |
| `pFormat` | `const drwav_data_format *` | Parameter of the source C declaration. |
| `totalSampleCount` | `drwav_uint64` | Parameter of the source C declaration. |
| `pAllocationCallbacks` | `const drwav_allocation_callbacks *` | Parameter of the source C declaration. |

```c
DRWAV_API drwav_bool32 drwav_init_memory_write_sequential ( drwav * pWav , void * * ppData , size_t * pDataSize , const drwav_data_format * pFormat , drwav_uint64 totalSampleCount , const drwav_allocation_callbacks * pAllocationCallbacks )
```

**Native result:** `drwav_bool32`.

**Call shape:**

```lm2
audio\dr_wav\drwav_init_memory_write_sequential(pWav := input_pWav; ppData := input_ppData; pDataSize := input_pDataSize; pFormat := input_pFormat; totalSampleCount := input_totalSampleCount; pAllocationCallbacks := input_pAllocationCallbacks)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dr_wav.h:1291](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1291)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_7ab3db6729362b0e"></a>
## `drwav_init_memory_write_sequential_pcm_frames`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pWav` | `drwav *` | Parameter of the source C declaration. |
| `ppData` | `void * *` | Parameter of the source C declaration. |
| `pDataSize` | `size_t *` | Parameter of the source C declaration. |
| `pFormat` | `const drwav_data_format *` | Parameter of the source C declaration. |
| `totalPCMFrameCount` | `drwav_uint64` | Parameter of the source C declaration. |
| `pAllocationCallbacks` | `const drwav_allocation_callbacks *` | Parameter of the source C declaration. |

```c
DRWAV_API drwav_bool32 drwav_init_memory_write_sequential_pcm_frames ( drwav * pWav , void * * ppData , size_t * pDataSize , const drwav_data_format * pFormat , drwav_uint64 totalPCMFrameCount , const drwav_allocation_callbacks * pAllocationCallbacks )
```

**Native result:** `drwav_bool32`.

**Call shape:**

```lm2
audio\dr_wav\drwav_init_memory_write_sequential_pcm_frames(pWav := input_pWav; ppData := input_ppData; pDataSize := input_pDataSize; pFormat := input_pFormat; totalPCMFrameCount := input_totalPCMFrameCount; pAllocationCallbacks := input_pAllocationCallbacks)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dr_wav.h:1292](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1292)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a4d5473131f1a8f2"></a>
## `drwav_init_with_metadata`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pWav` | `drwav *` | Parameter of the source C declaration. |
| `onRead` | `drwav_read_proc` | Parameter of the source C declaration. |
| `onSeek` | `drwav_seek_proc` | Parameter of the source C declaration. |
| `onTell` | `drwav_tell_proc` | Parameter of the source C declaration. |
| `pUserData` | `void *` | Parameter of the source C declaration. |
| `flags` | `drwav_uint32` | Parameter of the source C declaration. |
| `pAllocationCallbacks` | `const drwav_allocation_callbacks *` | Parameter of the source C declaration. |

```c
DRWAV_API drwav_bool32 drwav_init_with_metadata ( drwav * pWav , drwav_read_proc onRead , drwav_seek_proc onSeek , drwav_tell_proc onTell , void * pUserData , drwav_uint32 flags , const drwav_allocation_callbacks * pAllocationCallbacks )
```

**Native result:** `drwav_bool32`.

**Call shape:**

```lm2
audio\dr_wav\drwav_init_with_metadata(pWav := input_pWav; onRead := input_onRead; onSeek := input_onSeek; onTell := input_onTell; pUserData := input_pUserData; flags := input_flags; pAllocationCallbacks := input_pAllocationCallbacks)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dr_wav.h:998](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L998)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1f882198d69d8dd6"></a>
## `drwav_init_write`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pWav` | `drwav *` | Parameter of the source C declaration. |
| `pFormat` | `const drwav_data_format *` | Parameter of the source C declaration. |
| `onWrite` | `drwav_write_proc` | Parameter of the source C declaration. |
| `onSeek` | `drwav_seek_proc` | Parameter of the source C declaration. |
| `pUserData` | `void *` | Parameter of the source C declaration. |
| `pAllocationCallbacks` | `const drwav_allocation_callbacks *` | Parameter of the source C declaration. |

```c
DRWAV_API drwav_bool32 drwav_init_write ( drwav * pWav , const drwav_data_format * pFormat , drwav_write_proc onWrite , drwav_seek_proc onSeek , void * pUserData , const drwav_allocation_callbacks * pAllocationCallbacks )
```

Initializes a pre-allocated drwav object for writing.

onWrite               [in]           The function to call when data needs to be written.
onSeek                [in]           The function to call when the write position needs to move.
pUserData             [in, optional] A pointer to application defined data that will be passed to onWrite and onSeek.
metadata, numMetadata [in, optional] An array of metadata objects that should be written to the file. The array is not edited. You are responsible for this metadata memory and it must maintain valid until drwav_uninit() is called.

Returns true if successful; false otherwise.

Close the writer with drwav_uninit().

This is the lowest level function for initializing a WAV file. You can also use drwav_init_file_write() and drwav_init_memory_write()
to open the stream from a file or from a block of memory respectively.

If the total sample count is known, you can use drwav_init_write_sequential(). This avoids the need for dr_wav to perform
a post-processing step for storing the total sample count and the size of the data chunk which requires a backwards seek.

See also: drwav_init_file_write(), drwav_init_memory_write(), drwav_uninit()

**Native result:** `drwav_bool32`.

**Call shape:**

```lm2
audio\dr_wav\drwav_init_write(pWav := input_pWav; pFormat := input_pFormat; onWrite := input_onWrite; onSeek := input_onSeek; pUserData := input_pUserData; pAllocationCallbacks := input_pAllocationCallbacks)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dr_wav.h:1000](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1000) · [dr_wav.h:1020](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1020)


<a id="method-capi_4a9606290c578405"></a>
## `drwav_init_write_sequential`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pWav` | `drwav *` | Parameter of the source C declaration. |
| `pFormat` | `const drwav_data_format *` | Parameter of the source C declaration. |
| `totalSampleCount` | `drwav_uint64` | Parameter of the source C declaration. |
| `onWrite` | `drwav_write_proc` | Parameter of the source C declaration. |
| `pUserData` | `void *` | Parameter of the source C declaration. |
| `pAllocationCallbacks` | `const drwav_allocation_callbacks *` | Parameter of the source C declaration. |

```c
DRWAV_API drwav_bool32 drwav_init_write_sequential ( drwav * pWav , const drwav_data_format * pFormat , drwav_uint64 totalSampleCount , drwav_write_proc onWrite , void * pUserData , const drwav_allocation_callbacks * pAllocationCallbacks )
```

**Native result:** `drwav_bool32`.

**Call shape:**

```lm2
audio\dr_wav\drwav_init_write_sequential(pWav := input_pWav; pFormat := input_pFormat; totalSampleCount := input_totalSampleCount; onWrite := input_onWrite; pUserData := input_pUserData; pAllocationCallbacks := input_pAllocationCallbacks)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dr_wav.h:1021](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1021)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_5d348bbd54e12a2c"></a>
## `drwav_init_write_sequential_pcm_frames`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pWav` | `drwav *` | Parameter of the source C declaration. |
| `pFormat` | `const drwav_data_format *` | Parameter of the source C declaration. |
| `totalPCMFrameCount` | `drwav_uint64` | Parameter of the source C declaration. |
| `onWrite` | `drwav_write_proc` | Parameter of the source C declaration. |
| `pUserData` | `void *` | Parameter of the source C declaration. |
| `pAllocationCallbacks` | `const drwav_allocation_callbacks *` | Parameter of the source C declaration. |

```c
DRWAV_API drwav_bool32 drwav_init_write_sequential_pcm_frames ( drwav * pWav , const drwav_data_format * pFormat , drwav_uint64 totalPCMFrameCount , drwav_write_proc onWrite , void * pUserData , const drwav_allocation_callbacks * pAllocationCallbacks )
```

**Native result:** `drwav_bool32`.

**Call shape:**

```lm2
audio\dr_wav\drwav_init_write_sequential_pcm_frames(pWav := input_pWav; pFormat := input_pFormat; totalPCMFrameCount := input_totalPCMFrameCount; onWrite := input_onWrite; pUserData := input_pUserData; pAllocationCallbacks := input_pAllocationCallbacks)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dr_wav.h:1022](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1022)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_645be2f8bc53cf30"></a>
## `drwav_init_write_with_metadata`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pWav` | `drwav *` | Parameter of the source C declaration. |
| `pFormat` | `const drwav_data_format *` | Parameter of the source C declaration. |
| `onWrite` | `drwav_write_proc` | Parameter of the source C declaration. |
| `onSeek` | `drwav_seek_proc` | Parameter of the source C declaration. |
| `pUserData` | `void *` | Parameter of the source C declaration. |
| `pAllocationCallbacks` | `const drwav_allocation_callbacks *` | Parameter of the source C declaration. |
| `pMetadata` | `drwav_metadata *` | Parameter of the source C declaration. |
| `metadataCount` | `drwav_uint32` | Parameter of the source C declaration. |

```c
DRWAV_API drwav_bool32 drwav_init_write_with_metadata ( drwav * pWav , const drwav_data_format * pFormat , drwav_write_proc onWrite , drwav_seek_proc onSeek , void * pUserData , const drwav_allocation_callbacks * pAllocationCallbacks , drwav_metadata * pMetadata , drwav_uint32 metadataCount )
```

**Native result:** `drwav_bool32`.

**Call shape:**

```lm2
audio\dr_wav\drwav_init_write_with_metadata(pWav := input_pWav; pFormat := input_pFormat; onWrite := input_onWrite; onSeek := input_onSeek; pUserData := input_pUserData; pAllocationCallbacks := input_pAllocationCallbacks; pMetadata := input_pMetadata; metadataCount := input_metadataCount)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dr_wav.h:1023](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1023)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d109876f7a7ed32f"></a>
## `drwav_mulaw_to_f32`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pOut` | `float *` | Parameter of the source C declaration. |
| `pIn` | `const drwav_uint8 *` | Parameter of the source C declaration. |
| `sampleCount` | `size_t` | Parameter of the source C declaration. |

```c
DRWAV_API void drwav_mulaw_to_f32 ( float * pOut , const drwav_uint8 * pIn , size_t sampleCount )
```

Low-level function for converting u-law samples to IEEE 32-bit floating point samples.

**Native result:** `void`.

**Call shape:**

```lm2
audio\dr_wav\drwav_mulaw_to_f32(pOut := input_pOut; pIn := input_pIn; sampleCount := input_sampleCount)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dr_wav.h:1196](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1196) · [dr_wav.h:1197](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1197)


<a id="method-capi_76893a747d24d299"></a>
## `drwav_mulaw_to_s16`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pOut` | `drwav_int16 *` | Parameter of the source C declaration. |
| `pIn` | `const drwav_uint8 *` | Parameter of the source C declaration. |
| `sampleCount` | `size_t` | Parameter of the source C declaration. |

```c
DRWAV_API void drwav_mulaw_to_s16 ( drwav_int16 * pOut , const drwav_uint8 * pIn , size_t sampleCount )
```

Low-level function for converting u-law samples to signed 16-bit PCM samples.

**Native result:** `void`.

**Call shape:**

```lm2
audio\dr_wav\drwav_mulaw_to_s16(pOut := input_pOut; pIn := input_pIn; sampleCount := input_sampleCount)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dr_wav.h:1161](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1161) · [dr_wav.h:1162](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1162)


<a id="method-capi_aa01665184b3d8e7"></a>
## `drwav_mulaw_to_s32`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pOut` | `drwav_int32 *` | Parameter of the source C declaration. |
| `pIn` | `const drwav_uint8 *` | Parameter of the source C declaration. |
| `sampleCount` | `size_t` | Parameter of the source C declaration. |

```c
DRWAV_API void drwav_mulaw_to_s32 ( drwav_int32 * pOut , const drwav_uint8 * pIn , size_t sampleCount )
```

Low-level function for converting u-law samples to signed 32-bit PCM samples.

**Native result:** `void`.

**Call shape:**

```lm2
audio\dr_wav\drwav_mulaw_to_s32(pOut := input_pOut; pIn := input_pIn; sampleCount := input_sampleCount)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dr_wav.h:1231](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1231) · [dr_wav.h:1232](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1232)


<a id="method-capi_f5fcd4760cf15ddf"></a>
## `drwav_open_and_read_pcm_frames_f32`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `onRead` | `drwav_read_proc` | Parameter of the source C declaration. |
| `onSeek` | `drwav_seek_proc` | Parameter of the source C declaration. |
| `onTell` | `drwav_tell_proc` | Parameter of the source C declaration. |
| `pUserData` | `void *` | Parameter of the source C declaration. |
| `channelsOut` | `unsigned int *` | Parameter of the source C declaration. |
| `sampleRateOut` | `unsigned int *` | Parameter of the source C declaration. |
| `totalFrameCountOut` | `drwav_uint64 *` | Parameter of the source C declaration. |
| `pAllocationCallbacks` | `const drwav_allocation_callbacks *` | Parameter of the source C declaration. |

```c
DRWAV_API float * drwav_open_and_read_pcm_frames_f32 ( drwav_read_proc onRead , drwav_seek_proc onSeek , drwav_tell_proc onTell , void * pUserData , unsigned int * channelsOut , unsigned int * sampleRateOut , drwav_uint64 * totalFrameCountOut , const drwav_allocation_callbacks * pAllocationCallbacks )
```

**Native result:** `float *`.

**Call shape:**

```lm2
audio\dr_wav\drwav_open_and_read_pcm_frames_f32(onRead := input_onRead; onSeek := input_onSeek; onTell := input_onTell; pUserData := input_pUserData; channelsOut := input_channelsOut; sampleRateOut := input_sampleRateOut; totalFrameCountOut := input_totalFrameCountOut; pAllocationCallbacks := input_pAllocationCallbacks)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dr_wav.h:1302](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1302)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_77ff4621b798a080"></a>
## `drwav_open_and_read_pcm_frames_s16`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `onRead` | `drwav_read_proc` | Parameter of the source C declaration. |
| `onSeek` | `drwav_seek_proc` | Parameter of the source C declaration. |
| `onTell` | `drwav_tell_proc` | Parameter of the source C declaration. |
| `pUserData` | `void *` | Parameter of the source C declaration. |
| `channelsOut` | `unsigned int *` | Parameter of the source C declaration. |
| `sampleRateOut` | `unsigned int *` | Parameter of the source C declaration. |
| `totalFrameCountOut` | `drwav_uint64 *` | Parameter of the source C declaration. |
| `pAllocationCallbacks` | `const drwav_allocation_callbacks *` | Parameter of the source C declaration. |

```c
DRWAV_API drwav_int16 * drwav_open_and_read_pcm_frames_s16 ( drwav_read_proc onRead , drwav_seek_proc onSeek , drwav_tell_proc onTell , void * pUserData , unsigned int * channelsOut , unsigned int * sampleRateOut , drwav_uint64 * totalFrameCountOut , const drwav_allocation_callbacks * pAllocationCallbacks )
```

Opens and reads an entire wav file in a single operation.

The return value is a heap-allocated buffer containing the audio data. Use drwav_free() to free the buffer.

**Native result:** `drwav_int16 *`.

**Call shape:**

```lm2
audio\dr_wav\drwav_open_and_read_pcm_frames_s16(onRead := input_onRead; onSeek := input_onSeek; onTell := input_onTell; pUserData := input_pUserData; channelsOut := input_channelsOut; sampleRateOut := input_sampleRateOut; totalFrameCountOut := input_totalFrameCountOut; pAllocationCallbacks := input_pAllocationCallbacks)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dr_wav.h:1296](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1296) · [dr_wav.h:1301](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1301)


<a id="method-capi_167eb6d7fe93afa5"></a>
## `drwav_open_and_read_pcm_frames_s32`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `onRead` | `drwav_read_proc` | Parameter of the source C declaration. |
| `onSeek` | `drwav_seek_proc` | Parameter of the source C declaration. |
| `onTell` | `drwav_tell_proc` | Parameter of the source C declaration. |
| `pUserData` | `void *` | Parameter of the source C declaration. |
| `channelsOut` | `unsigned int *` | Parameter of the source C declaration. |
| `sampleRateOut` | `unsigned int *` | Parameter of the source C declaration. |
| `totalFrameCountOut` | `drwav_uint64 *` | Parameter of the source C declaration. |
| `pAllocationCallbacks` | `const drwav_allocation_callbacks *` | Parameter of the source C declaration. |

```c
DRWAV_API drwav_int32 * drwav_open_and_read_pcm_frames_s32 ( drwav_read_proc onRead , drwav_seek_proc onSeek , drwav_tell_proc onTell , void * pUserData , unsigned int * channelsOut , unsigned int * sampleRateOut , drwav_uint64 * totalFrameCountOut , const drwav_allocation_callbacks * pAllocationCallbacks )
```

**Native result:** `drwav_int32 *`.

**Call shape:**

```lm2
audio\dr_wav\drwav_open_and_read_pcm_frames_s32(onRead := input_onRead; onSeek := input_onSeek; onTell := input_onTell; pUserData := input_pUserData; channelsOut := input_channelsOut; sampleRateOut := input_sampleRateOut; totalFrameCountOut := input_totalFrameCountOut; pAllocationCallbacks := input_pAllocationCallbacks)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dr_wav.h:1303](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1303)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f35251402823d34b"></a>
## `drwav_open_file_and_read_pcm_frames_f32`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `filename` | `const char *` | Parameter of the source C declaration. |
| `channelsOut` | `unsigned int *` | Parameter of the source C declaration. |
| `sampleRateOut` | `unsigned int *` | Parameter of the source C declaration. |
| `totalFrameCountOut` | `drwav_uint64 *` | Parameter of the source C declaration. |
| `pAllocationCallbacks` | `const drwav_allocation_callbacks *` | Parameter of the source C declaration. |

```c
DRWAV_API float * drwav_open_file_and_read_pcm_frames_f32 ( const char * filename , unsigned int * channelsOut , unsigned int * sampleRateOut , drwav_uint64 * totalFrameCountOut , const drwav_allocation_callbacks * pAllocationCallbacks )
```

**Native result:** `float *`.

**Call shape:**

```lm2
audio\dr_wav\drwav_open_file_and_read_pcm_frames_f32(filename := input_filename; channelsOut := input_channelsOut; sampleRateOut := input_sampleRateOut; totalFrameCountOut := input_totalFrameCountOut; pAllocationCallbacks := input_pAllocationCallbacks)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dr_wav.h:1311](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1311)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ca17a62c788ce4c2"></a>
## `drwav_open_file_and_read_pcm_frames_f32_w`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `filename` | `const wchar_t *` | Parameter of the source C declaration. |
| `channelsOut` | `unsigned int *` | Parameter of the source C declaration. |
| `sampleRateOut` | `unsigned int *` | Parameter of the source C declaration. |
| `totalFrameCountOut` | `drwav_uint64 *` | Parameter of the source C declaration. |
| `pAllocationCallbacks` | `const drwav_allocation_callbacks *` | Parameter of the source C declaration. |

```c
DRWAV_API float * drwav_open_file_and_read_pcm_frames_f32_w ( const wchar_t * filename , unsigned int * channelsOut , unsigned int * sampleRateOut , drwav_uint64 * totalFrameCountOut , const drwav_allocation_callbacks * pAllocationCallbacks )
```

**Native result:** `float *`.

**Call shape:**

```lm2
audio\dr_wav\drwav_open_file_and_read_pcm_frames_f32_w(filename := input_filename; channelsOut := input_channelsOut; sampleRateOut := input_sampleRateOut; totalFrameCountOut := input_totalFrameCountOut; pAllocationCallbacks := input_pAllocationCallbacks)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dr_wav.h:1314](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1314)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_74821280f041fba7"></a>
## `drwav_open_file_and_read_pcm_frames_s16`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `filename` | `const char *` | Parameter of the source C declaration. |
| `channelsOut` | `unsigned int *` | Parameter of the source C declaration. |
| `sampleRateOut` | `unsigned int *` | Parameter of the source C declaration. |
| `totalFrameCountOut` | `drwav_uint64 *` | Parameter of the source C declaration. |
| `pAllocationCallbacks` | `const drwav_allocation_callbacks *` | Parameter of the source C declaration. |

```c
DRWAV_API drwav_int16 * drwav_open_file_and_read_pcm_frames_s16 ( const char * filename , unsigned int * channelsOut , unsigned int * sampleRateOut , drwav_uint64 * totalFrameCountOut , const drwav_allocation_callbacks * pAllocationCallbacks )
```

Opens and decodes an entire wav file in a single operation.

The return value is a heap-allocated buffer containing the audio data. Use drwav_free() to free the buffer.

**Native result:** `drwav_int16 *`.

**Call shape:**

```lm2
audio\dr_wav\drwav_open_file_and_read_pcm_frames_s16(filename := input_filename; channelsOut := input_channelsOut; sampleRateOut := input_sampleRateOut; totalFrameCountOut := input_totalFrameCountOut; pAllocationCallbacks := input_pAllocationCallbacks)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dr_wav.h:1305](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1305) · [dr_wav.h:1310](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1310)


<a id="method-capi_c1af2b5ae0c356ca"></a>
## `drwav_open_file_and_read_pcm_frames_s16_w`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `filename` | `const wchar_t *` | Parameter of the source C declaration. |
| `channelsOut` | `unsigned int *` | Parameter of the source C declaration. |
| `sampleRateOut` | `unsigned int *` | Parameter of the source C declaration. |
| `totalFrameCountOut` | `drwav_uint64 *` | Parameter of the source C declaration. |
| `pAllocationCallbacks` | `const drwav_allocation_callbacks *` | Parameter of the source C declaration. |

```c
DRWAV_API drwav_int16 * drwav_open_file_and_read_pcm_frames_s16_w ( const wchar_t * filename , unsigned int * channelsOut , unsigned int * sampleRateOut , drwav_uint64 * totalFrameCountOut , const drwav_allocation_callbacks * pAllocationCallbacks )
```

**Native result:** `drwav_int16 *`.

**Call shape:**

```lm2
audio\dr_wav\drwav_open_file_and_read_pcm_frames_s16_w(filename := input_filename; channelsOut := input_channelsOut; sampleRateOut := input_sampleRateOut; totalFrameCountOut := input_totalFrameCountOut; pAllocationCallbacks := input_pAllocationCallbacks)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dr_wav.h:1313](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1313)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_6052c3db8740cc7b"></a>
## `drwav_open_file_and_read_pcm_frames_s32`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `filename` | `const char *` | Parameter of the source C declaration. |
| `channelsOut` | `unsigned int *` | Parameter of the source C declaration. |
| `sampleRateOut` | `unsigned int *` | Parameter of the source C declaration. |
| `totalFrameCountOut` | `drwav_uint64 *` | Parameter of the source C declaration. |
| `pAllocationCallbacks` | `const drwav_allocation_callbacks *` | Parameter of the source C declaration. |

```c
DRWAV_API drwav_int32 * drwav_open_file_and_read_pcm_frames_s32 ( const char * filename , unsigned int * channelsOut , unsigned int * sampleRateOut , drwav_uint64 * totalFrameCountOut , const drwav_allocation_callbacks * pAllocationCallbacks )
```

**Native result:** `drwav_int32 *`.

**Call shape:**

```lm2
audio\dr_wav\drwav_open_file_and_read_pcm_frames_s32(filename := input_filename; channelsOut := input_channelsOut; sampleRateOut := input_sampleRateOut; totalFrameCountOut := input_totalFrameCountOut; pAllocationCallbacks := input_pAllocationCallbacks)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dr_wav.h:1312](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1312)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_eed503c64fe737a3"></a>
## `drwav_open_file_and_read_pcm_frames_s32_w`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `filename` | `const wchar_t *` | Parameter of the source C declaration. |
| `channelsOut` | `unsigned int *` | Parameter of the source C declaration. |
| `sampleRateOut` | `unsigned int *` | Parameter of the source C declaration. |
| `totalFrameCountOut` | `drwav_uint64 *` | Parameter of the source C declaration. |
| `pAllocationCallbacks` | `const drwav_allocation_callbacks *` | Parameter of the source C declaration. |

```c
DRWAV_API drwav_int32 * drwav_open_file_and_read_pcm_frames_s32_w ( const wchar_t * filename , unsigned int * channelsOut , unsigned int * sampleRateOut , drwav_uint64 * totalFrameCountOut , const drwav_allocation_callbacks * pAllocationCallbacks )
```

**Native result:** `drwav_int32 *`.

**Call shape:**

```lm2
audio\dr_wav\drwav_open_file_and_read_pcm_frames_s32_w(filename := input_filename; channelsOut := input_channelsOut; sampleRateOut := input_sampleRateOut; totalFrameCountOut := input_totalFrameCountOut; pAllocationCallbacks := input_pAllocationCallbacks)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dr_wav.h:1315](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1315)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_0c84cea94cae767c"></a>
## `drwav_open_memory_and_read_pcm_frames_f32`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `data` | `const void *` | Parameter of the source C declaration. |
| `dataSize` | `size_t` | Parameter of the source C declaration. |
| `channelsOut` | `unsigned int *` | Parameter of the source C declaration. |
| `sampleRateOut` | `unsigned int *` | Parameter of the source C declaration. |
| `totalFrameCountOut` | `drwav_uint64 *` | Parameter of the source C declaration. |
| `pAllocationCallbacks` | `const drwav_allocation_callbacks *` | Parameter of the source C declaration. |

```c
DRWAV_API float * drwav_open_memory_and_read_pcm_frames_f32 ( const void * data , size_t dataSize , unsigned int * channelsOut , unsigned int * sampleRateOut , drwav_uint64 * totalFrameCountOut , const drwav_allocation_callbacks * pAllocationCallbacks )
```

**Native result:** `float *`.

**Call shape:**

```lm2
audio\dr_wav\drwav_open_memory_and_read_pcm_frames_f32(data := input_data; dataSize := input_dataSize; channelsOut := input_channelsOut; sampleRateOut := input_sampleRateOut; totalFrameCountOut := input_totalFrameCountOut; pAllocationCallbacks := input_pAllocationCallbacks)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dr_wav.h:1323](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1323)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_117d7d0a27773e19"></a>
## `drwav_open_memory_and_read_pcm_frames_s16`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `data` | `const void *` | Parameter of the source C declaration. |
| `dataSize` | `size_t` | Parameter of the source C declaration. |
| `channelsOut` | `unsigned int *` | Parameter of the source C declaration. |
| `sampleRateOut` | `unsigned int *` | Parameter of the source C declaration. |
| `totalFrameCountOut` | `drwav_uint64 *` | Parameter of the source C declaration. |
| `pAllocationCallbacks` | `const drwav_allocation_callbacks *` | Parameter of the source C declaration. |

```c
DRWAV_API drwav_int16 * drwav_open_memory_and_read_pcm_frames_s16 ( const void * data , size_t dataSize , unsigned int * channelsOut , unsigned int * sampleRateOut , drwav_uint64 * totalFrameCountOut , const drwav_allocation_callbacks * pAllocationCallbacks )
```

Opens and decodes an entire wav file from a block of memory in a single operation.

The return value is a heap-allocated buffer containing the audio data. Use drwav_free() to free the buffer.

**Native result:** `drwav_int16 *`.

**Call shape:**

```lm2
audio\dr_wav\drwav_open_memory_and_read_pcm_frames_s16(data := input_data; dataSize := input_dataSize; channelsOut := input_channelsOut; sampleRateOut := input_sampleRateOut; totalFrameCountOut := input_totalFrameCountOut; pAllocationCallbacks := input_pAllocationCallbacks)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dr_wav.h:1317](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1317) · [dr_wav.h:1322](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1322)


<a id="method-capi_913fb1d9b85f4ca0"></a>
## `drwav_open_memory_and_read_pcm_frames_s32`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `data` | `const void *` | Parameter of the source C declaration. |
| `dataSize` | `size_t` | Parameter of the source C declaration. |
| `channelsOut` | `unsigned int *` | Parameter of the source C declaration. |
| `sampleRateOut` | `unsigned int *` | Parameter of the source C declaration. |
| `totalFrameCountOut` | `drwav_uint64 *` | Parameter of the source C declaration. |
| `pAllocationCallbacks` | `const drwav_allocation_callbacks *` | Parameter of the source C declaration. |

```c
DRWAV_API drwav_int32 * drwav_open_memory_and_read_pcm_frames_s32 ( const void * data , size_t dataSize , unsigned int * channelsOut , unsigned int * sampleRateOut , drwav_uint64 * totalFrameCountOut , const drwav_allocation_callbacks * pAllocationCallbacks )
```

**Native result:** `drwav_int32 *`.

**Call shape:**

```lm2
audio\dr_wav\drwav_open_memory_and_read_pcm_frames_s32(data := input_data; dataSize := input_dataSize; channelsOut := input_channelsOut; sampleRateOut := input_sampleRateOut; totalFrameCountOut := input_totalFrameCountOut; pAllocationCallbacks := input_pAllocationCallbacks)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dr_wav.h:1324](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1324)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_3a67d69966095e3f"></a>
## `drwav_read_pcm_frames`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pWav` | `drwav *` | Parameter of the source C declaration. |
| `framesToRead` | `drwav_uint64` | Parameter of the source C declaration. |
| `pBufferOut` | `void *` | Parameter of the source C declaration. |

```c
DRWAV_API drwav_uint64 drwav_read_pcm_frames ( drwav * pWav , drwav_uint64 framesToRead , void * pBufferOut )
```

Reads up to the specified number of PCM frames from the WAV file.

The output data will be in the file's internal format, converted to native-endian byte order. Use
drwav_read_pcm_frames_s16/f32/s32() to read data in a specific format.

If the return value is less than <framesToRead> it means the end of the file has been reached or
you have requested more PCM frames than can possibly fit in the output buffer.

This function will only work when sample data is of a fixed size and uncompressed. If you are
using a compressed format consider using drwav_read_raw() or drwav_read_pcm_frames_s16/s32/f32().

pBufferOut can be NULL in which case a seek will be performed.

**Native result:** `drwav_uint64`.

**Call shape:**

```lm2
audio\dr_wav\drwav_read_pcm_frames(pWav := input_pWav; framesToRead := input_framesToRead; pBufferOut := input_pBufferOut)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dr_wav.h:1072](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1072) · [dr_wav.h:1086](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1086)


<a id="method-capi_ddb265b12d242270"></a>
## `drwav_read_pcm_frames_be`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pWav` | `drwav *` | Parameter of the source C declaration. |
| `framesToRead` | `drwav_uint64` | Parameter of the source C declaration. |
| `pBufferOut` | `void *` | Parameter of the source C declaration. |

```c
DRWAV_API drwav_uint64 drwav_read_pcm_frames_be ( drwav * pWav , drwav_uint64 framesToRead , void * pBufferOut )
```

**Native result:** `drwav_uint64`.

**Call shape:**

```lm2
audio\dr_wav\drwav_read_pcm_frames_be(pWav := input_pWav; framesToRead := input_framesToRead; pBufferOut := input_pBufferOut)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dr_wav.h:1088](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1088)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_22fbebefbef5e9eb"></a>
## `drwav_read_pcm_frames_f32`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pWav` | `drwav *` | Parameter of the source C declaration. |
| `framesToRead` | `drwav_uint64` | Parameter of the source C declaration. |
| `pBufferOut` | `float *` | Parameter of the source C declaration. |

```c
DRWAV_API drwav_uint64 drwav_read_pcm_frames_f32 ( drwav * pWav , drwav_uint64 framesToRead , float * pBufferOut )
```

Reads a chunk of audio data and converts it to IEEE 32-bit floating point samples.

pBufferOut can be NULL in which case a seek will be performed.

Returns the number of PCM frames actually read.

If the return value is less than <framesToRead> it means the end of the file has been reached.

**Native result:** `drwav_uint64`.

**Call shape:**

```lm2
audio\dr_wav\drwav_read_pcm_frames_f32(pWav := input_pWav; framesToRead := input_framesToRead; pBufferOut := input_pBufferOut)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dr_wav.h:1165](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1165) · [dr_wav.h:1174](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1174)


<a id="method-capi_12f5ed0e72f48cf0"></a>
## `drwav_read_pcm_frames_f32be`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pWav` | `drwav *` | Parameter of the source C declaration. |
| `framesToRead` | `drwav_uint64` | Parameter of the source C declaration. |
| `pBufferOut` | `float *` | Parameter of the source C declaration. |

```c
DRWAV_API drwav_uint64 drwav_read_pcm_frames_f32be ( drwav * pWav , drwav_uint64 framesToRead , float * pBufferOut )
```

**Native result:** `drwav_uint64`.

**Call shape:**

```lm2
audio\dr_wav\drwav_read_pcm_frames_f32be(pWav := input_pWav; framesToRead := input_framesToRead; pBufferOut := input_pBufferOut)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dr_wav.h:1176](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1176)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_90046c70917c294d"></a>
## `drwav_read_pcm_frames_f32le`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pWav` | `drwav *` | Parameter of the source C declaration. |
| `framesToRead` | `drwav_uint64` | Parameter of the source C declaration. |
| `pBufferOut` | `float *` | Parameter of the source C declaration. |

```c
DRWAV_API drwav_uint64 drwav_read_pcm_frames_f32le ( drwav * pWav , drwav_uint64 framesToRead , float * pBufferOut )
```

**Native result:** `drwav_uint64`.

**Call shape:**

```lm2
audio\dr_wav\drwav_read_pcm_frames_f32le(pWav := input_pWav; framesToRead := input_framesToRead; pBufferOut := input_pBufferOut)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dr_wav.h:1175](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1175)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_85c25c75e85248bb"></a>
## `drwav_read_pcm_frames_le`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pWav` | `drwav *` | Parameter of the source C declaration. |
| `framesToRead` | `drwav_uint64` | Parameter of the source C declaration. |
| `pBufferOut` | `void *` | Parameter of the source C declaration. |

```c
DRWAV_API drwav_uint64 drwav_read_pcm_frames_le ( drwav * pWav , drwav_uint64 framesToRead , void * pBufferOut )
```

**Native result:** `drwav_uint64`.

**Call shape:**

```lm2
audio\dr_wav\drwav_read_pcm_frames_le(pWav := input_pWav; framesToRead := input_framesToRead; pBufferOut := input_pBufferOut)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dr_wav.h:1087](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1087)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_320367d21209cd34"></a>
## `drwav_read_pcm_frames_s16`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pWav` | `drwav *` | Parameter of the source C declaration. |
| `framesToRead` | `drwav_uint64` | Parameter of the source C declaration. |
| `pBufferOut` | `drwav_int16 *` | Parameter of the source C declaration. |

```c
DRWAV_API drwav_uint64 drwav_read_pcm_frames_s16 ( drwav * pWav , drwav_uint64 framesToRead , drwav_int16 * pBufferOut )
```

Reads a chunk of audio data and converts it to signed 16-bit PCM samples.

pBufferOut can be NULL in which case a seek will be performed.

Returns the number of PCM frames actually read.

If the return value is less than <framesToRead> it means the end of the file has been reached.

**Native result:** `drwav_uint64`.

**Call shape:**

```lm2
audio\dr_wav\drwav_read_pcm_frames_s16(pWav := input_pWav; framesToRead := input_framesToRead; pBufferOut := input_pBufferOut)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dr_wav.h:1130](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1130) · [dr_wav.h:1139](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1139)


<a id="method-capi_eea3e89123a29b8f"></a>
## `drwav_read_pcm_frames_s16be`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pWav` | `drwav *` | Parameter of the source C declaration. |
| `framesToRead` | `drwav_uint64` | Parameter of the source C declaration. |
| `pBufferOut` | `drwav_int16 *` | Parameter of the source C declaration. |

```c
DRWAV_API drwav_uint64 drwav_read_pcm_frames_s16be ( drwav * pWav , drwav_uint64 framesToRead , drwav_int16 * pBufferOut )
```

**Native result:** `drwav_uint64`.

**Call shape:**

```lm2
audio\dr_wav\drwav_read_pcm_frames_s16be(pWav := input_pWav; framesToRead := input_framesToRead; pBufferOut := input_pBufferOut)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dr_wav.h:1141](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1141)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_6fd5eea3255302be"></a>
## `drwav_read_pcm_frames_s16le`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pWav` | `drwav *` | Parameter of the source C declaration. |
| `framesToRead` | `drwav_uint64` | Parameter of the source C declaration. |
| `pBufferOut` | `drwav_int16 *` | Parameter of the source C declaration. |

```c
DRWAV_API drwav_uint64 drwav_read_pcm_frames_s16le ( drwav * pWav , drwav_uint64 framesToRead , drwav_int16 * pBufferOut )
```

**Native result:** `drwav_uint64`.

**Call shape:**

```lm2
audio\dr_wav\drwav_read_pcm_frames_s16le(pWav := input_pWav; framesToRead := input_framesToRead; pBufferOut := input_pBufferOut)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dr_wav.h:1140](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1140)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_9752ad971985c899"></a>
## `drwav_read_pcm_frames_s32`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pWav` | `drwav *` | Parameter of the source C declaration. |
| `framesToRead` | `drwav_uint64` | Parameter of the source C declaration. |
| `pBufferOut` | `drwav_int32 *` | Parameter of the source C declaration. |

```c
DRWAV_API drwav_uint64 drwav_read_pcm_frames_s32 ( drwav * pWav , drwav_uint64 framesToRead , drwav_int32 * pBufferOut )
```

Reads a chunk of audio data and converts it to signed 32-bit PCM samples.

pBufferOut can be NULL in which case a seek will be performed.

Returns the number of PCM frames actually read.

If the return value is less than <framesToRead> it means the end of the file has been reached.

**Native result:** `drwav_uint64`.

**Call shape:**

```lm2
audio\dr_wav\drwav_read_pcm_frames_s32(pWav := input_pWav; framesToRead := input_framesToRead; pBufferOut := input_pBufferOut)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dr_wav.h:1200](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1200) · [dr_wav.h:1209](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1209)


<a id="method-capi_db39b5f2ce2827fb"></a>
## `drwav_read_pcm_frames_s32be`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pWav` | `drwav *` | Parameter of the source C declaration. |
| `framesToRead` | `drwav_uint64` | Parameter of the source C declaration. |
| `pBufferOut` | `drwav_int32 *` | Parameter of the source C declaration. |

```c
DRWAV_API drwav_uint64 drwav_read_pcm_frames_s32be ( drwav * pWav , drwav_uint64 framesToRead , drwav_int32 * pBufferOut )
```

**Native result:** `drwav_uint64`.

**Call shape:**

```lm2
audio\dr_wav\drwav_read_pcm_frames_s32be(pWav := input_pWav; framesToRead := input_framesToRead; pBufferOut := input_pBufferOut)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dr_wav.h:1211](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1211)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_6fe3860e12a2027f"></a>
## `drwav_read_pcm_frames_s32le`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pWav` | `drwav *` | Parameter of the source C declaration. |
| `framesToRead` | `drwav_uint64` | Parameter of the source C declaration. |
| `pBufferOut` | `drwav_int32 *` | Parameter of the source C declaration. |

```c
DRWAV_API drwav_uint64 drwav_read_pcm_frames_s32le ( drwav * pWav , drwav_uint64 framesToRead , drwav_int32 * pBufferOut )
```

**Native result:** `drwav_uint64`.

**Call shape:**

```lm2
audio\dr_wav\drwav_read_pcm_frames_s32le(pWav := input_pWav; framesToRead := input_framesToRead; pBufferOut := input_pBufferOut)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dr_wav.h:1210](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1210)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_9fc407beecafe0c6"></a>
## `drwav_read_raw`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pWav` | `drwav *` | Parameter of the source C declaration. |
| `bytesToRead` | `size_t` | Parameter of the source C declaration. |
| `pBufferOut` | `void *` | Parameter of the source C declaration. |

```c
DRWAV_API size_t drwav_read_raw ( drwav * pWav , size_t bytesToRead , void * pBufferOut )
```

Reads raw audio data.

This is the lowest level function for reading audio data. It simply reads the given number of
bytes of the raw internal sample data.

Consider using drwav_read_pcm_frames_s16(), drwav_read_pcm_frames_s32() or drwav_read_pcm_frames_f32() for
reading sample data in a consistent format.

pBufferOut can be NULL in which case a seek will be performed.

Returns the number of bytes actually read.

**Native result:** `size_t`.

**Call shape:**

```lm2
audio\dr_wav\drwav_read_raw(pWav := input_pWav; bytesToRead := input_bytesToRead; pBufferOut := input_pBufferOut)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dr_wav.h:1057](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1057) · [dr_wav.h:1070](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1070)


<a id="method-capi_ce6ed1c6f5da1a71"></a>
## `drwav_s16_to_f32`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pOut` | `float *` | Parameter of the source C declaration. |
| `pIn` | `const drwav_int16 *` | Parameter of the source C declaration. |
| `sampleCount` | `size_t` | Parameter of the source C declaration. |

```c
DRWAV_API void drwav_s16_to_f32 ( float * pOut , const drwav_int16 * pIn , size_t sampleCount )
```

Low-level function for converting signed 16-bit PCM samples to IEEE 32-bit floating point samples.

**Native result:** `void`.

**Call shape:**

```lm2
audio\dr_wav\drwav_s16_to_f32(pOut := input_pOut; pIn := input_pIn; sampleCount := input_sampleCount)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dr_wav.h:1181](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1181) · [dr_wav.h:1182](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1182)


<a id="method-capi_ff26cbd7a1b69c77"></a>
## `drwav_s16_to_s32`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pOut` | `drwav_int32 *` | Parameter of the source C declaration. |
| `pIn` | `const drwav_int16 *` | Parameter of the source C declaration. |
| `sampleCount` | `size_t` | Parameter of the source C declaration. |

```c
DRWAV_API void drwav_s16_to_s32 ( drwav_int32 * pOut , const drwav_int16 * pIn , size_t sampleCount )
```

Low-level function for converting signed 16-bit PCM samples to signed 32-bit PCM samples.

**Native result:** `void`.

**Call shape:**

```lm2
audio\dr_wav\drwav_s16_to_s32(pOut := input_pOut; pIn := input_pIn; sampleCount := input_sampleCount)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dr_wav.h:1216](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1216) · [dr_wav.h:1217](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1217)


<a id="method-capi_d58252c9ef3ae40e"></a>
## `drwav_s24_to_f32`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pOut` | `float *` | Parameter of the source C declaration. |
| `pIn` | `const drwav_uint8 *` | Parameter of the source C declaration. |
| `sampleCount` | `size_t` | Parameter of the source C declaration. |

```c
DRWAV_API void drwav_s24_to_f32 ( float * pOut , const drwav_uint8 * pIn , size_t sampleCount )
```

Low-level function for converting packed signed 24-bit PCM samples in native byte order to IEEE 32-bit floating point samples.

**Native result:** `void`.

**Call shape:**

```lm2
audio\dr_wav\drwav_s24_to_f32(pOut := input_pOut; pIn := input_pIn; sampleCount := input_sampleCount)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dr_wav.h:1184](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1184) · [dr_wav.h:1185](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1185)


<a id="method-capi_9ad4e033e44ef42a"></a>
## `drwav_s24_to_s16`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pOut` | `drwav_int16 *` | Parameter of the source C declaration. |
| `pIn` | `const drwav_uint8 *` | Parameter of the source C declaration. |
| `sampleCount` | `size_t` | Parameter of the source C declaration. |

```c
DRWAV_API void drwav_s24_to_s16 ( drwav_int16 * pOut , const drwav_uint8 * pIn , size_t sampleCount )
```

Low-level function for converting packed signed 24-bit PCM samples in native byte order to signed 16-bit PCM samples.

**Native result:** `void`.

**Call shape:**

```lm2
audio\dr_wav\drwav_s24_to_s16(pOut := input_pOut; pIn := input_pIn; sampleCount := input_sampleCount)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dr_wav.h:1146](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1146) · [dr_wav.h:1147](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1147)


<a id="method-capi_bd1512e94bf85461"></a>
## `drwav_s24_to_s32`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pOut` | `drwav_int32 *` | Parameter of the source C declaration. |
| `pIn` | `const drwav_uint8 *` | Parameter of the source C declaration. |
| `sampleCount` | `size_t` | Parameter of the source C declaration. |

```c
DRWAV_API void drwav_s24_to_s32 ( drwav_int32 * pOut , const drwav_uint8 * pIn , size_t sampleCount )
```

Low-level function for converting packed signed 24-bit PCM samples in native byte order to signed 32-bit PCM samples.

**Native result:** `void`.

**Call shape:**

```lm2
audio\dr_wav\drwav_s24_to_s32(pOut := input_pOut; pIn := input_pIn; sampleCount := input_sampleCount)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dr_wav.h:1219](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1219) · [dr_wav.h:1220](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1220)


<a id="method-capi_5455c8aeab8280ee"></a>
## `drwav_s32_to_f32`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pOut` | `float *` | Parameter of the source C declaration. |
| `pIn` | `const drwav_int32 *` | Parameter of the source C declaration. |
| `sampleCount` | `size_t` | Parameter of the source C declaration. |

```c
DRWAV_API void drwav_s32_to_f32 ( float * pOut , const drwav_int32 * pIn , size_t sampleCount )
```

Low-level function for converting signed 32-bit PCM samples to IEEE 32-bit floating point samples.

**Native result:** `void`.

**Call shape:**

```lm2
audio\dr_wav\drwav_s32_to_f32(pOut := input_pOut; pIn := input_pIn; sampleCount := input_sampleCount)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dr_wav.h:1187](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1187) · [dr_wav.h:1188](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1188)


<a id="method-capi_10f3c5c600bbb7b1"></a>
## `drwav_s32_to_s16`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pOut` | `drwav_int16 *` | Parameter of the source C declaration. |
| `pIn` | `const drwav_int32 *` | Parameter of the source C declaration. |
| `sampleCount` | `size_t` | Parameter of the source C declaration. |

```c
DRWAV_API void drwav_s32_to_s16 ( drwav_int16 * pOut , const drwav_int32 * pIn , size_t sampleCount )
```

Low-level function for converting signed 32-bit PCM samples to signed 16-bit PCM samples.

**Native result:** `void`.

**Call shape:**

```lm2
audio\dr_wav\drwav_s32_to_s16(pOut := input_pOut; pIn := input_pIn; sampleCount := input_sampleCount)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dr_wav.h:1149](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1149) · [dr_wav.h:1150](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1150)


<a id="method-capi_820ca0f0465b43c5"></a>
## `drwav_seek_to_pcm_frame`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pWav` | `drwav *` | Parameter of the source C declaration. |
| `targetFrameIndex` | `drwav_uint64` | Parameter of the source C declaration. |

```c
DRWAV_API drwav_bool32 drwav_seek_to_pcm_frame ( drwav * pWav , drwav_uint64 targetFrameIndex )
```

Seeks to the given PCM frame.

Returns true if successful; false otherwise.

**Native result:** `drwav_bool32`.

**Call shape:**

```lm2
audio\dr_wav\drwav_seek_to_pcm_frame(pWav := input_pWav; targetFrameIndex := input_targetFrameIndex)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dr_wav.h:1090](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1090) · [dr_wav.h:1095](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1095)


<a id="method-capi_4871cdaee08a9380"></a>
## `drwav_take_ownership_of_metadata`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pWav` | `drwav *` | Parameter of the source C declaration. |

```c
DRWAV_API drwav_metadata * drwav_take_ownership_of_metadata ( drwav * pWav )
```

Take ownership of the metadata objects that were allocated via one of the init_with_metadata() function calls. The init_with_metdata functions perform a single heap allocation for this metadata.

Useful if you want the data to persist beyond the lifetime of the drwav object.

You must free the data returned from this function using drwav_free().

**Native result:** `drwav_metadata *`.

**Call shape:**

```lm2
audio\dr_wav\drwav_take_ownership_of_metadata(pWav := input_pWav)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dr_wav.h:1040](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1040) · [dr_wav.h:1047](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1047)


<a id="method-capi_e05e581e04562fc8"></a>
## `drwav_target_write_size_bytes`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pFormat` | `const drwav_data_format *` | Parameter of the source C declaration. |
| `totalFrameCount` | `drwav_uint64` | Parameter of the source C declaration. |
| `pMetadata` | `drwav_metadata *` | Parameter of the source C declaration. |
| `metadataCount` | `drwav_uint32` | Parameter of the source C declaration. |

```c
DRWAV_API drwav_uint64 drwav_target_write_size_bytes ( const drwav_data_format * pFormat , drwav_uint64 totalFrameCount , drwav_metadata * pMetadata , drwav_uint32 metadataCount )
```

Utility function to determine the target size of the entire data to be written (including all headers and chunks).

Returns the target size in bytes.

The metadata argument can be NULL meaning no metadata exists.

Useful if the application needs to know the size to allocate.

Only writing to the RIFF chunk and one data chunk is currently supported.

See also: drwav_init_write(), drwav_init_file_write(), drwav_init_memory_write()

**Native result:** `drwav_uint64`.

**Call shape:**

```lm2
audio\dr_wav\drwav_target_write_size_bytes(pFormat := input_pFormat; totalFrameCount := input_totalFrameCount; pMetadata := input_pMetadata; metadataCount := input_metadataCount)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dr_wav.h:1025](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1025) · [dr_wav.h:1038](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1038)


<a id="method-capi_f698380d4dca2a05"></a>
## `drwav_u8_to_f32`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pOut` | `float *` | Parameter of the source C declaration. |
| `pIn` | `const drwav_uint8 *` | Parameter of the source C declaration. |
| `sampleCount` | `size_t` | Parameter of the source C declaration. |

```c
DRWAV_API void drwav_u8_to_f32 ( float * pOut , const drwav_uint8 * pIn , size_t sampleCount )
```

Low-level function for converting unsigned 8-bit PCM samples to IEEE 32-bit floating point samples.

**Native result:** `void`.

**Call shape:**

```lm2
audio\dr_wav\drwav_u8_to_f32(pOut := input_pOut; pIn := input_pIn; sampleCount := input_sampleCount)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dr_wav.h:1178](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1178) · [dr_wav.h:1179](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1179)


<a id="method-capi_409274b761970e24"></a>
## `drwav_u8_to_s16`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pOut` | `drwav_int16 *` | Parameter of the source C declaration. |
| `pIn` | `const drwav_uint8 *` | Parameter of the source C declaration. |
| `sampleCount` | `size_t` | Parameter of the source C declaration. |

```c
DRWAV_API void drwav_u8_to_s16 ( drwav_int16 * pOut , const drwav_uint8 * pIn , size_t sampleCount )
```

Low-level function for converting unsigned 8-bit PCM samples to signed 16-bit PCM samples.

**Native result:** `void`.

**Call shape:**

```lm2
audio\dr_wav\drwav_u8_to_s16(pOut := input_pOut; pIn := input_pIn; sampleCount := input_sampleCount)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dr_wav.h:1143](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1143) · [dr_wav.h:1144](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1144)


<a id="method-capi_678a7efe1fc214b3"></a>
## `drwav_u8_to_s32`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pOut` | `drwav_int32 *` | Parameter of the source C declaration. |
| `pIn` | `const drwav_uint8 *` | Parameter of the source C declaration. |
| `sampleCount` | `size_t` | Parameter of the source C declaration. |

```c
DRWAV_API void drwav_u8_to_s32 ( drwav_int32 * pOut , const drwav_uint8 * pIn , size_t sampleCount )
```

Low-level function for converting unsigned 8-bit PCM samples to signed 32-bit PCM samples.

**Native result:** `void`.

**Call shape:**

```lm2
audio\dr_wav\drwav_u8_to_s32(pOut := input_pOut; pIn := input_pIn; sampleCount := input_sampleCount)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dr_wav.h:1213](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1213) · [dr_wav.h:1214](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1214)


<a id="method-capi_ca3865903a08d756"></a>
## `drwav_uninit`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pWav` | `drwav *` | Parameter of the source C declaration. |

```c
DRWAV_API drwav_result drwav_uninit ( drwav * pWav )
```

Uninitializes the given drwav object.

Use this only for objects initialized with drwav_init*() functions (drwav_init(), drwav_init_ex(), drwav_init_write(), drwav_init_write_sequential()).

**Native result:** `drwav_result`.

**Call shape:**

```lm2
audio\dr_wav\drwav_uninit(pWav := input_pWav)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dr_wav.h:1049](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1049) · [dr_wav.h:1054](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1054)


<a id="method-capi_4fc665aa28ce59d9"></a>
## `drwav_version`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pMajor` | `drwav_uint32 *` | Parameter of the source C declaration. |
| `pMinor` | `drwav_uint32 *` | Parameter of the source C declaration. |
| `pRevision` | `drwav_uint32 *` | Parameter of the source C declaration. |

```c
DRWAV_API void drwav_version ( drwav_uint32 * pMajor , drwav_uint32 * pMinor , drwav_uint32 * pRevision )
```

Flags to pass into drwav_init_ex(), etc.

**Native result:** `void`.

**Call shape:**

```lm2
audio\dr_wav\drwav_version(pMajor := input_pMajor; pMinor := input_pMinor; pRevision := input_pRevision)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dr_wav.h:290](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L290) · [dr_wav.h:294](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L294)


<a id="method-capi_79e3a0ca719132df"></a>
## `drwav_version_string`

### Arguments

No arguments.

```c
DRWAV_API const char * drwav_version_string ( void )
```

**Native result:** `const char *`.

**Call shape:**

```lm2
audio\dr_wav\drwav_version_string()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [dr_wav.h:295](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L295)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_0e5eff81e939f0e6"></a>
## `drwav_write_pcm_frames`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pWav` | `drwav *` | Parameter of the source C declaration. |
| `framesToWrite` | `drwav_uint64` | Parameter of the source C declaration. |
| `pData` | `const void *` | Parameter of the source C declaration. |

```c
DRWAV_API drwav_uint64 drwav_write_pcm_frames ( drwav * pWav , drwav_uint64 framesToWrite , const void * pData )
```

Writes PCM frames.

Returns the number of PCM frames written.

Input samples need to be in native-endian byte order. On big-endian architectures the input data will be converted to
little-endian. Use drwav_write_raw() to write raw audio data without performing any conversion.

**Native result:** `drwav_uint64`.

**Call shape:**

```lm2
audio\dr_wav\drwav_write_pcm_frames(pWav := input_pWav; framesToWrite := input_framesToWrite; pData := input_pData)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dr_wav.h:1115](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1115) · [dr_wav.h:1123](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1123)


<a id="method-capi_938b48c63c9d3c39"></a>
## `drwav_write_pcm_frames_be`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pWav` | `drwav *` | Parameter of the source C declaration. |
| `framesToWrite` | `drwav_uint64` | Parameter of the source C declaration. |
| `pData` | `const void *` | Parameter of the source C declaration. |

```c
DRWAV_API drwav_uint64 drwav_write_pcm_frames_be ( drwav * pWav , drwav_uint64 framesToWrite , const void * pData )
```

**Native result:** `drwav_uint64`.

**Call shape:**

```lm2
audio\dr_wav\drwav_write_pcm_frames_be(pWav := input_pWav; framesToWrite := input_framesToWrite; pData := input_pData)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dr_wav.h:1125](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1125)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1ca2b78155888432"></a>
## `drwav_write_pcm_frames_le`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pWav` | `drwav *` | Parameter of the source C declaration. |
| `framesToWrite` | `drwav_uint64` | Parameter of the source C declaration. |
| `pData` | `const void *` | Parameter of the source C declaration. |

```c
DRWAV_API drwav_uint64 drwav_write_pcm_frames_le ( drwav * pWav , drwav_uint64 framesToWrite , const void * pData )
```

**Native result:** `drwav_uint64`.

**Call shape:**

```lm2
audio\dr_wav\drwav_write_pcm_frames_le(pWav := input_pWav; framesToWrite := input_framesToWrite; pData := input_pData)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dr_wav.h:1124](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1124)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_235f8ad2d7519af8"></a>
## `drwav_write_raw`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pWav` | `drwav *` | Parameter of the source C declaration. |
| `bytesToWrite` | `size_t` | Parameter of the source C declaration. |
| `pData` | `const void *` | Parameter of the source C declaration. |

```c
DRWAV_API size_t drwav_write_raw ( drwav * pWav , size_t bytesToWrite , const void * pData )
```

Writes raw audio data.

Returns the number of bytes actually written. If this differs from bytesToWrite, it indicates an error.

**Native result:** `size_t`.

**Call shape:**

```lm2
audio\dr_wav\drwav_write_raw(pWav := input_pWav; bytesToWrite := input_bytesToWrite; pData := input_pData)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dr_wav.h:1108](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1108) · [dr_wav.h:1113](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1113)
