# media:dr_wav — method reference

Pinned source version: `0.14.7`. License: Unlicense OR MIT-0.

<a id="example"></a>
## LMX example · `drwav_bytes_to_s16`

The two bytes of a WAV sample are stored low byte first. Read hexadecimal bytes `34 12`.

```lm2
WaveSample:
    const: @audio\dr_wav\drwav_uint8: bytes
    return: audio\dr_wav\drwav_int16
    run:
        return: audio\dr_wav\drwav_bytes_to_s16(bytes)
```

The result is `0x1234`, or 4660, in a signed 16-bit sample.

[`drwav_bytes_to_s16`](#method-capi_019ad58396e9b129)

## Practical examples

- [Write and read four WAV samples](#scenario-more_systems_wav_memory)

## Function examples

[`drwav_bytes_to_u16`](#worked-capi_2a94760335a88863) · [`drwav_target_write_size_bytes`](#worked-capi_e05e581e04562fc8)

## Reading the reference

In a call shape, a name starting with `input_` stands for a value in the argument table. Prepare objects and buffers before calling and keep them alive while the library uses them.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a meaning inferred from the argument name, type and purpose of the function. The source links follow each function.

<a id="method-capi_50ba181697b2e286"></a>
## `drwav_alaw_to_f32`

Low-level function for converting A-law samples to IEEE 32-bit floating point samples.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pOut` | `@float` | Destination array receiving the converted 32-bit floating-point samples. † |
| `pIn` | `const: @drwav_uint8` | Input array of A-law encoded samples to convert. † |
| `sampleCount` | `size_t` | Number of individual samples to convert; this count is not a multichannel frame count. † |

```c
DRWAV_API void drwav_alaw_to_f32 ( float * pOut , const drwav_uint8 * pIn , size_t sampleCount )
```

**Native result:** `void`.

**Call shape [`drwav_alaw_to_f32`](../audio.lm2#L4449):**

```lm2
audio\dr_wav\drwav_alaw_to_f32(input_pOut input_pIn input_sampleCount)
```

**Implementation in header:** [dr_wav.h:7689](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-7689) · [LMX adapter: audio.lm2:4440](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4440)

Source: [dr_wav.h:1193](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1193) · [LMX adapter: audio.lm2:4440](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4440) · [dr_wav.h:1194](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1194) · [LMX adapter: audio.lm2:4440](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4440)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1194 (dr_wav: drwav_alaw_to_f32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1194) · [LMX adapter: audio.lm2:4440](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4440)


<a id="method-capi_ab16f5d45c205097"></a>
## `drwav_alaw_to_s16`

Low-level function for converting A-law samples to signed 16-bit PCM samples.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pOut` | `@drwav_int16` | Destination array receiving the converted signed 16-bit PCM samples. † |
| `pIn` | `const: @drwav_uint8` | Input array of A-law encoded samples to convert. † |
| `sampleCount` | `size_t` | Number of individual samples to convert; this count is not a multichannel frame count. † |

```c
DRWAV_API void drwav_alaw_to_s16 ( drwav_int16 * pOut , const drwav_uint8 * pIn , size_t sampleCount )
```

**Native result:** `void`.

**Call shape [`drwav_alaw_to_s16`](../audio.lm2#L4060):**

```lm2
audio\dr_wav\drwav_alaw_to_s16(input_pOut input_pIn input_sampleCount)
```

**Implementation in header:** [dr_wav.h:7258](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-7258) · [LMX adapter: audio.lm2:4051](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4051)

Source: [dr_wav.h:1158](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1158) · [LMX adapter: audio.lm2:4051](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4051) · [dr_wav.h:1159](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1159) · [LMX adapter: audio.lm2:4051](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4051)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1159 (dr_wav: drwav_alaw_to_s16)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1159) · [LMX adapter: audio.lm2:4051](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4051)


<a id="method-capi_f88f3b8907790d75"></a>
## `drwav_alaw_to_s32`

Low-level function for converting A-law samples to signed 32-bit PCM samples.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pOut` | `@drwav_int32` | Destination array receiving the converted signed 32-bit PCM samples. † |
| `pIn` | `const: @drwav_uint8` | Input array of A-law encoded samples to convert. † |
| `sampleCount` | `size_t` | Number of individual samples to convert; this count is not a multichannel frame count. † |

```c
DRWAV_API void drwav_alaw_to_s32 ( drwav_int32 * pOut , const drwav_uint8 * pIn , size_t sampleCount )
```

**Native result:** `void`.

**Call shape [`drwav_alaw_to_s32`](../audio.lm2#L4141):**

```lm2
audio\dr_wav\drwav_alaw_to_s32(input_pOut input_pIn input_sampleCount)
```

**Implementation in header:** [dr_wav.h:8137](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-8137) · [LMX adapter: audio.lm2:4132](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4132)

Source: [dr_wav.h:1228](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1228) · [LMX adapter: audio.lm2:4132](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4132) · [dr_wav.h:1229](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1229) · [LMX adapter: audio.lm2:4132](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4132)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1229 (dr_wav: drwav_alaw_to_s32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1229) · [LMX adapter: audio.lm2:4132](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4132)


<a id="method-capi_a879fc2356f232b2"></a>
## `drwav_bytes_to_f32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `const: @drwav_uint8` | Source sequence of 4 bytes from the WAV stream representing the value to decode. † |

**LMX result type:** `float`.

```c
DRWAV_API float drwav_bytes_to_f32 ( const drwav_uint8 * data )
```

**Native result:** `float`.

**Call shape [`drwav_bytes_to_f32`](../audio.lm2#L4559):**

```lm2
audio\dr_wav\drwav_bytes_to_f32(input_data)
```

**Implementation in header:** [dr_wav.h:8594](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-8594) · [LMX adapter: audio.lm2:4554](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4554)

Source: [dr_wav.h:1337](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1337) · [LMX adapter: audio.lm2:4554](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4554) · [dr_wav.h:1330](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1330) · [LMX adapter: audio.lm2:4554](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4554)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1337 (dr_wav: drwav_bytes_to_f32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1337) · [LMX adapter: audio.lm2:4554](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4554)


<a id="method-capi_019ad58396e9b129"></a>
## `drwav_bytes_to_s16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `const: @drwav_uint8` | Source sequence of 2 bytes from the WAV stream representing the value to decode. † |

**LMX result type:** `drwav_int16`.

```c
DRWAV_API drwav_int16 drwav_bytes_to_s16 ( const drwav_uint8 * data )
```

**Native result:** `drwav_int16`.

**Call shape [`drwav_bytes_to_s16`](../audio.lm2#L4504):**

```lm2
audio\dr_wav\drwav_bytes_to_s16(input_data)
```

**Implementation in header:** [dr_wav.h:8584](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-8584) · [LMX adapter: audio.lm2:4499](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4499)

Source: [dr_wav.h:1332](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1332) · [LMX adapter: audio.lm2:4499](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4499) · [dr_wav.h:1330](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1330) · [LMX adapter: audio.lm2:4499](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4499)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1332 (dr_wav: drwav_bytes_to_s16)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1332) · [LMX adapter: audio.lm2:4499](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4499)


<a id="method-capi_d3ac8e0380cf3b81"></a>
## `drwav_bytes_to_s32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `const: @drwav_uint8` | Source sequence of 4 bytes from the WAV stream representing the value to decode. † |

**LMX result type:** `drwav_int32`.

```c
DRWAV_API drwav_int32 drwav_bytes_to_s32 ( const drwav_uint8 * data )
```

**Native result:** `drwav_int32`.

**Call shape [`drwav_bytes_to_s32`](../audio.lm2#L4513):**

```lm2
audio\dr_wav\drwav_bytes_to_s32(input_data)
```

**Implementation in header:** [dr_wav.h:8605](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-8605) · [LMX adapter: audio.lm2:4508](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4508)

Source: [dr_wav.h:1334](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1334) · [LMX adapter: audio.lm2:4508](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4508) · [dr_wav.h:1330](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1330) · [LMX adapter: audio.lm2:4508](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4508)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1334 (dr_wav: drwav_bytes_to_s32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1334) · [LMX adapter: audio.lm2:4508](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4508)


<a id="method-capi_282be5d5b487e620"></a>
## `drwav_bytes_to_s64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `const: @drwav_uint8` | Source sequence of 8 bytes from the WAV stream representing the value to decode. † |

**LMX result type:** `drwav_int64`.

```c
DRWAV_API drwav_int64 drwav_bytes_to_s64 ( const drwav_uint8 * data )
```

**Native result:** `drwav_int64`.

**Call shape [`drwav_bytes_to_s64`](../audio.lm2#L4522):**

```lm2
audio\dr_wav\drwav_bytes_to_s64(input_data)
```

**Implementation in header:** [dr_wav.h:8617](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-8617) · [LMX adapter: audio.lm2:4517](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4517)

Source: [dr_wav.h:1336](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1336) · [LMX adapter: audio.lm2:4517](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4517) · [dr_wav.h:1330](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1330) · [LMX adapter: audio.lm2:4517](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4517)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1336 (dr_wav: drwav_bytes_to_s64)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1336) · [LMX adapter: audio.lm2:4517](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4517)


<a id="method-capi_2a94760335a88863"></a>
## `drwav_bytes_to_u16`

Converts bytes from a wav stream to a sized type of native endian.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `const: @drwav_uint8` | Source sequence of 2 bytes from the WAV stream representing the value to decode. † |

**LMX result type:** `drwav_uint16`.

```c
DRWAV_API drwav_uint16 drwav_bytes_to_u16 ( const drwav_uint8 * data )
```

**Native result:** `drwav_uint16`.

**Call shape [`drwav_bytes_to_u16`](../audio.lm2#L4532):**

```lm2
audio\dr_wav\drwav_bytes_to_u16(input_data)
```

<a id="worked-capi_2a94760335a88863"></a>
**LMX example · `drwav_bytes_to_u16`**

Collect the inputs of `drwav_bytes_to_u16` in one method description.

```lm2
ReadDrwavBytesToU16:
    const: @audio\dr_wav\drwav_uint8: data
    return: audio\dr_wav\drwav_uint16
    run:
        return: audio\dr_wav\drwav_bytes_to_u16(data)
```

Calling `run` yields a `drwav_uint16` value that another method of the same input type can receive.

**Implementation in header:** [dr_wav.h:8579](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-8579) · [LMX adapter: audio.lm2:4526](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4526)

Source: [dr_wav.h:1330](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1330) · [LMX adapter: audio.lm2:4526](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4526) · [dr_wav.h:1331](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1331) · [LMX adapter: audio.lm2:4526](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4526) · [dr_wav.h:1330](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1330) · [LMX adapter: audio.lm2:4526](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4526)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1331 (dr_wav: drwav_bytes_to_u16)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1331) · [LMX adapter: audio.lm2:4526](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4526)


<a id="method-capi_b21078314434359a"></a>
## `drwav_bytes_to_u32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `const: @drwav_uint8` | Source sequence of 4 bytes from the WAV stream representing the value to decode. † |

**LMX result type:** `drwav_uint32`.

```c
DRWAV_API drwav_uint32 drwav_bytes_to_u32 ( const drwav_uint8 * data )
```

**Native result:** `drwav_uint32`.

**Call shape [`drwav_bytes_to_u32`](../audio.lm2#L4541):**

```lm2
audio\dr_wav\drwav_bytes_to_u32(input_data)
```

**Implementation in header:** [dr_wav.h:8589](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-8589) · [LMX adapter: audio.lm2:4536](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4536)

Source: [dr_wav.h:1333](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1333) · [LMX adapter: audio.lm2:4536](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4536) · [dr_wav.h:1330](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1330) · [LMX adapter: audio.lm2:4536](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4536)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1333 (dr_wav: drwav_bytes_to_u32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1333) · [LMX adapter: audio.lm2:4536](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4536)


<a id="method-capi_a30e011ce2be5874"></a>
## `drwav_bytes_to_u64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `const: @drwav_uint8` | Source sequence of 8 bytes from the WAV stream representing the value to decode. † |

**LMX result type:** `drwav_uint64`.

```c
DRWAV_API drwav_uint64 drwav_bytes_to_u64 ( const drwav_uint8 * data )
```

**Native result:** `drwav_uint64`.

**Call shape [`drwav_bytes_to_u64`](../audio.lm2#L4550):**

```lm2
audio\dr_wav\drwav_bytes_to_u64(input_data)
```

**Implementation in header:** [dr_wav.h:8610](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-8610) · [LMX adapter: audio.lm2:4545](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4545)

Source: [dr_wav.h:1335](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1335) · [LMX adapter: audio.lm2:4545](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4545) · [dr_wav.h:1330](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1330) · [LMX adapter: audio.lm2:4545](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4545)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1335 (dr_wav: drwav_bytes_to_u64)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1335) · [LMX adapter: audio.lm2:4545](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4545)


<a id="method-capi_5cb3d4533bf79bda"></a>
## `drwav_f32_to_s16`

Low-level function for converting IEEE 32-bit floating point samples to signed 16-bit PCM samples.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pOut` | `@drwav_int16` | Destination array receiving the converted signed 16-bit PCM samples. † |
| `pIn` | `const: @float` | Input array of 32-bit floating-point samples to convert. † |
| `sampleCount` | `size_t` | Number of individual samples to convert; this count is not a multichannel frame count. † |

```c
DRWAV_API void drwav_f32_to_s16 ( drwav_int16 * pOut , const float * pIn , size_t sampleCount )
```

**Native result:** `void`.

**Call shape [`drwav_f32_to_s16`](../audio.lm2#L4032):**

```lm2
audio\dr_wav\drwav_f32_to_s16(input_pOut input_pIn input_sampleCount)
```

**Implementation in header:** [dr_wav.h:7224](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-7224) · [LMX adapter: audio.lm2:4023](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4023)

Source: [dr_wav.h:1152](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1152) · [LMX adapter: audio.lm2:4023](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4023) · [dr_wav.h:1153](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1153) · [LMX adapter: audio.lm2:4023](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4023)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1153 (dr_wav: drwav_f32_to_s16)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1153) · [LMX adapter: audio.lm2:4023](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4023)


<a id="method-capi_57774f7e9170ec67"></a>
## `drwav_f32_to_s32`

Low-level function for converting IEEE 32-bit floating point samples to signed 32-bit PCM samples.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pOut` | `@drwav_int32` | Destination array receiving the converted signed 32-bit PCM samples. † |
| `pIn` | `const: @float` | Input array of 32-bit floating-point samples to convert. † |
| `sampleCount` | `size_t` | Number of individual samples to convert; this count is not a multichannel frame count. † |

```c
DRWAV_API void drwav_f32_to_s32 ( drwav_int32 * pOut , const float * pIn , size_t sampleCount )
```

**Native result:** `void`.

**Call shape [`drwav_f32_to_s32`](../audio.lm2#L4113):**

```lm2
audio\dr_wav\drwav_f32_to_s32(input_pOut input_pIn input_sampleCount)
```

**Implementation in header:** [dr_wav.h:8103](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-8103) · [LMX adapter: audio.lm2:4104](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4104)

Source: [dr_wav.h:1222](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1222) · [LMX adapter: audio.lm2:4104](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4104) · [dr_wav.h:1223](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1223) · [LMX adapter: audio.lm2:4104](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4104)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1223 (dr_wav: drwav_f32_to_s32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1223) · [LMX adapter: audio.lm2:4104](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4104)


<a id="method-capi_489b6061adc0fe7f"></a>
## `drwav_f64_to_f32`

Low-level function for converting IEEE 64-bit floating point samples to IEEE 32-bit floating point samples.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pOut` | `@float` | Destination array receiving the converted 32-bit floating-point samples. † |
| `pIn` | `const: @double` | Input array of 64-bit floating-point samples to convert. † |
| `sampleCount` | `size_t` | Number of individual samples to convert; this count is not a multichannel frame count. † |

```c
DRWAV_API void drwav_f64_to_f32 ( float * pOut , const double * pIn , size_t sampleCount )
```

**Native result:** `void`.

**Call shape [`drwav_f64_to_f32`](../audio.lm2#L4407):**

```lm2
audio\dr_wav\drwav_f64_to_f32(input_pOut input_pIn input_sampleCount)
```

**Implementation in header:** [dr_wav.h:7676](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-7676) · [LMX adapter: audio.lm2:4398](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4398)

Source: [dr_wav.h:1190](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1190) · [LMX adapter: audio.lm2:4398](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4398) · [dr_wav.h:1191](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1191) · [LMX adapter: audio.lm2:4398](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4398)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1191 (dr_wav: drwav_f64_to_f32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1191) · [LMX adapter: audio.lm2:4398](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4398)


<a id="method-capi_68c40252bc7395a7"></a>
## `drwav_f64_to_s16`

Low-level function for converting IEEE 64-bit floating point samples to signed 16-bit PCM samples.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pOut` | `@drwav_int16` | Destination array receiving the converted signed 16-bit PCM samples. † |
| `pIn` | `const: @double` | Input array of 64-bit floating-point samples to convert. † |
| `sampleCount` | `size_t` | Number of individual samples to convert; this count is not a multichannel frame count. † |

```c
DRWAV_API void drwav_f64_to_s16 ( drwav_int16 * pOut , const double * pIn , size_t sampleCount )
```

**Native result:** `void`.

**Call shape [`drwav_f64_to_s16`](../audio.lm2#L4018):**

```lm2
audio\dr_wav\drwav_f64_to_s16(input_pOut input_pIn input_sampleCount)
```

**Implementation in header:** [dr_wav.h:7241](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-7241) · [LMX adapter: audio.lm2:4009](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4009)

Source: [dr_wav.h:1155](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1155) · [LMX adapter: audio.lm2:4009](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4009) · [dr_wav.h:1156](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1156) · [LMX adapter: audio.lm2:4009](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4009)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1156 (dr_wav: drwav_f64_to_s16)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1156) · [LMX adapter: audio.lm2:4009](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4009)


<a id="method-capi_d1769036ef2fabe2"></a>
## `drwav_f64_to_s32`

Low-level function for converting IEEE 64-bit floating point samples to signed 32-bit PCM samples.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pOut` | `@drwav_int32` | Destination array receiving the converted signed 32-bit PCM samples. † |
| `pIn` | `const: @double` | Input array of 64-bit floating-point samples to convert. † |
| `sampleCount` | `size_t` | Number of individual samples to convert; this count is not a multichannel frame count. † |

```c
DRWAV_API void drwav_f64_to_s32 ( drwav_int32 * pOut , const double * pIn , size_t sampleCount )
```

**Native result:** `void`.

**Call shape [`drwav_f64_to_s32`](../audio.lm2#L4099):**

```lm2
audio\dr_wav\drwav_f64_to_s32(input_pOut input_pIn input_sampleCount)
```

**Implementation in header:** [dr_wav.h:8120](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-8120) · [LMX adapter: audio.lm2:4090](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4090)

Source: [dr_wav.h:1225](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1225) · [LMX adapter: audio.lm2:4090](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4090) · [dr_wav.h:1226](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1226) · [LMX adapter: audio.lm2:4090](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4090)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1226 (dr_wav: drwav_f64_to_s32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1226) · [LMX adapter: audio.lm2:4090](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4090)


<a id="method-capi_889c7ea4839bccac"></a>
## `drwav_fmt_get_format`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pFMT` | `const: @drwav_fmt` | Parsed WAV format chunk, including the format tag and extensible subformat used to identify the audio encoding. † |

**LMX result type:** `drwav_uint16`.

```c
DRWAV_API drwav_uint16 drwav_fmt_get_format ( const drwav_fmt * pFMT )
```

**Native result:** `drwav_uint16`.

**Call shape [`drwav_fmt_get_format`](../audio.lm2#L4494):**

```lm2
audio\dr_wav\drwav_fmt_get_format(input_pFMT)
```

**Implementation in header:** [dr_wav.h:3157](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-3157) · [LMX adapter: audio.lm2:4488](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4488)

Source: [dr_wav.h:381](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-381) · [LMX adapter: audio.lm2:4488](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4488) · [dr_wav.h:381](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-381) · [LMX adapter: audio.lm2:4488](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4488)

**Further reading:** [DevDocs: Formatted output (related C reference)](https://devdocs.io/c/io/fprintf) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:381 (dr_wav: drwav_fmt_get_format)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-381) · [LMX adapter: audio.lm2:4488](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4488)


<a id="method-capi_001fdb51ec9c13d9"></a>
## `drwav_fourcc_equal`

Compares a four-character-code for the purpose of checking the type of a RIFF chunk.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: @drwav_uint8` | One of the two four-byte RIFF chunk identifiers being compared. † |
| `b` | `const: @char` | One of the two four-byte RIFF chunk identifiers being compared. † |

**LMX result type:** `drwav_bool32`.

```c
DRWAV_API drwav_bool32 drwav_fourcc_equal ( const drwav_uint8 * a , const char * b )
```

**Native result:** `drwav_bool32`.

**Call shape [`drwav_fourcc_equal`](../audio.lm2#L3439):**

```lm2
audio\dr_wav\drwav_fourcc_equal(input_a input_b)
```

**Implementation in header:** [dr_wav.h:8635](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-8635) · [LMX adapter: audio.lm2:3431](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3431)

Source: [dr_wav.h:1342](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1342) · [LMX adapter: audio.lm2:3431](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3431) · [dr_wav.h:1343](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1343) · [LMX adapter: audio.lm2:3431](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3431) · [dr_wav.h:1342](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1342) · [LMX adapter: audio.lm2:3431](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3431)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1343 (dr_wav: drwav_fourcc_equal)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1343) · [LMX adapter: audio.lm2:3431](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3431)


<a id="method-capi_4a4b1f85831acf7e"></a>
## `drwav_free`

Frees data that was allocated internally by dr_wav.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@` | Memory block allocated by dr_wav, such as a decoded audio buffer or detached metadata, to release. † |
| `pAllocationCallbacks` | `const: @drwav_allocation_callbacks` | Prepared WAV codec allocation callback configuration supplied to this operation. † |

```c
DRWAV_API void drwav_free ( void * p , const drwav_allocation_callbacks * pAllocationCallbacks )
```

**Native result:** `void`.

**Call shape [`drwav_free`](../audio.lm2#L3405):**

```lm2
audio\dr_wav\drwav_free(input_p input_pAllocationCallbacks)
```

**Implementation in header:** [dr_wav.h:8570](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-8570) · [LMX adapter: audio.lm2:3397](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3397)

Source: [dr_wav.h:1327](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1327) · [LMX adapter: audio.lm2:3397](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3397) · [dr_wav.h:1328](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1328) · [LMX adapter: audio.lm2:3397](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3397) · [dr_wav.h:1327](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1327) · [LMX adapter: audio.lm2:3397](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3397)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1328 (dr_wav: drwav_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1328) · [LMX adapter: audio.lm2:3397](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3397)


<a id="method-capi_68d4c98938a7aa04"></a>
## `drwav_get_cursor_in_pcm_frames`

Retrieves the current read position in pcm frames.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pWav` | `@drwav` | WAV audio-file decoder or writer state. † |
| `pCursor` | `@drwav_uint64` | Receives the current read position measured in PCM frames from the start of the audio. † |

**LMX result type:** `drwav_result`.

```c
DRWAV_API drwav_result drwav_get_cursor_in_pcm_frames ( drwav * pWav , drwav_uint64 * pCursor )
```

**Native result:** `drwav_result`.

**Call shape [`drwav_get_cursor_in_pcm_frames`](../audio.lm2#L4281):**

```lm2
audio\dr_wav\drwav_get_cursor_in_pcm_frames(input_pWav input_pCursor)
```

**Implementation in header:** [dr_wav.h:6252](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-6252) · [LMX adapter: audio.lm2:4272](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4272)

Source: [dr_wav.h:1097](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1097) · [LMX adapter: audio.lm2:4272](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4272) · [dr_wav.h:1100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1100) · [LMX adapter: audio.lm2:4272](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4272)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1100 (dr_wav: drwav_get_cursor_in_pcm_frames)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1100) · [LMX adapter: audio.lm2:4272](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4272)


<a id="method-capi_f215a85078f5a346"></a>
## `drwav_get_length_in_pcm_frames`

Retrieves the length of the file.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pWav` | `@drwav` | WAV audio-file decoder or writer state. † |
| `pLength` | `@drwav_uint64` | Receives the total length of the audio measured in PCM frames. † |

**LMX result type:** `drwav_result`.

```c
DRWAV_API drwav_result drwav_get_length_in_pcm_frames ( drwav * pWav , drwav_uint64 * pLength )
```

**Native result:** `drwav_result`.

**Call shape [`drwav_get_length_in_pcm_frames`](../audio.lm2#L4293):**

```lm2
audio\dr_wav\drwav_get_length_in_pcm_frames(input_pWav input_pLength)
```

**Implementation in header:** [dr_wav.h:6269](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-6269) · [LMX adapter: audio.lm2:4285](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4285)

Source: [dr_wav.h:1102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1102) · [LMX adapter: audio.lm2:4285](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4285) · [dr_wav.h:1105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1105) · [LMX adapter: audio.lm2:4285](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4285)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1105 (dr_wav: drwav_get_length_in_pcm_frames)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1105) · [LMX adapter: audio.lm2:4285](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4285)


<a id="method-capi_38e735d69d31ee59"></a>
## `drwav_guid_equal`

Compares a GUID for the purpose of checking the type of a Wave64 chunk.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: @[]drwav_uint8` | One of the two 16-byte Wave64 chunk identifiers being compared. † |
| `b` | `const: @[]drwav_uint8` | One of the two 16-byte Wave64 chunk identifiers being compared. † |

**LMX result type:** `drwav_bool32`.

```c
DRWAV_API drwav_bool32 drwav_guid_equal ( const drwav_uint8 a [ 16 ] , const drwav_uint8 b [ 16 ] )
```

**Native result:** `drwav_bool32`.

**Call shape [`drwav_guid_equal`](../audio.lm2#L2949):**

```lm2
audio\dr_wav\drwav_guid_equal(input_a input_b)
```

**Implementation in header:** [dr_wav.h:8623](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-8623) · [LMX adapter: audio.lm2:2941](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2941)

Source: [dr_wav.h:1339](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1339) · [LMX adapter: audio.lm2:2941](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2941) · [dr_wav.h:1340](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1340) · [LMX adapter: audio.lm2:2941](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2941) · [dr_wav.h:1339](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1339) · [LMX adapter: audio.lm2:2941](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2941)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1340 (dr_wav: drwav_guid_equal)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1340) · [LMX adapter: audio.lm2:2941](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2941)


<a id="method-capi_bf92eed806b5b001"></a>
## `drwav_init`

Initializes a pre-allocated drwav object for reading.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pWav` | `@drwav` | WAV audio-file decoder or writer state. † |
| `onRead` | `drwav_read_proc` | Callback that reads bytes from the input stream and returns the number actually read. † |
| `onSeek` | `drwav_seek_proc` | Callback that moves the position in the underlying stream relative to the requested origin. † |
| `onTell` | `drwav_tell_proc` | Callback that reports the current byte position in the underlying stream. † |
| `pUserData` | `@` | Application-defined context associated with this operation or object. † |
| `pAllocationCallbacks` | `const: @drwav_allocation_callbacks` | Prepared WAV codec allocation callback configuration supplied to this operation. † |

**LMX result type:** `drwav_bool32`.

```c
DRWAV_API drwav_bool32 drwav_init ( drwav * pWav , drwav_read_proc onRead , drwav_seek_proc onSeek , drwav_tell_proc onTell , void * pUserData , const drwav_allocation_callbacks * pAllocationCallbacks )
```

**Native result:** `drwav_bool32`.

**Call shape [`drwav_init`](../audio.lm2#L3815):**

```lm2
audio\dr_wav\drwav_init(input_pWav input_onRead input_onSeek input_onTell input_pUserData input_pAllocationCallbacks)
```

<details>
<summary>Details from the library documentation</summary>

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

</details>

**Implementation in header:** [dr_wav.h:4019](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-4019) · [LMX adapter: audio.lm2:3796](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3796)

Source: [dr_wav.h:967](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-967) · [LMX adapter: audio.lm2:3796](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3796) · [dr_wav.h:996](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-996) · [LMX adapter: audio.lm2:3796](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3796)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:996 (dr_wav: drwav_init)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-996) · [LMX adapter: audio.lm2:3796](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3796)


<a id="method-capi_664a01799b441110"></a>
## `drwav_init_ex`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pWav` | `@drwav` | WAV audio-file decoder or writer state. † |
| `onRead` | `drwav_read_proc` | Callback that reads bytes from the input stream and returns the number actually read. † |
| `onSeek` | `drwav_seek_proc` | Callback that moves the position in the underlying stream relative to the requested origin. † |
| `onTell` | `drwav_tell_proc` | Callback that reports the current byte position in the underlying stream. † |
| `onChunk` | `drwav_chunk_proc` | Callback invoked for additional chunks encountered while opening the audio container. † |
| `pReadSeekTellUserData` | `@` | Application context passed to the read, seek and tell callbacks. † |
| `pChunkUserData` | `@` | Application context passed to the chunk-enumeration callback. † |
| `flags` | `drwav_uint32` | Loading-option bit mask: sequential reading avoids backwards seeks; metadata collection is selected by DRWAV_WITH_METADATA. † |
| `pAllocationCallbacks` | `const: @drwav_allocation_callbacks` | Prepared WAV codec allocation callback configuration supplied to this operation. † |

**LMX result type:** `drwav_bool32`.

```c
DRWAV_API drwav_bool32 drwav_init_ex ( drwav * pWav , drwav_read_proc onRead , drwav_seek_proc onSeek , drwav_tell_proc onTell , drwav_chunk_proc onChunk , void * pReadSeekTellUserData , void * pChunkUserData , drwav_uint32 flags , const drwav_allocation_callbacks * pAllocationCallbacks )
```

**Native result:** `drwav_bool32`.

**Call shape [`drwav_init_ex`](../audio.lm2#L3765):**

```lm2
audio\dr_wav\drwav_init_ex(input_pWav input_onRead input_onSeek input_onTell input_onChunk input_pReadSeekTellUserData input_pChunkUserData input_flags input_pAllocationCallbacks)
```

**Implementation in header:** [dr_wav.h:4024](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-4024) · [LMX adapter: audio.lm2:3739](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3739)

Source: [dr_wav.h:997](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-997) · [LMX adapter: audio.lm2:3739](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3739) · [dr_wav.h:290](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-290) · [LMX adapter: audio.lm2:3739](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3739)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:997 (dr_wav: drwav_init_ex)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-997) · [LMX adapter: audio.lm2:3739](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3739)


<a id="method-capi_1d78958808f43284"></a>
## `drwav_init_file`

Helper for initializing a wave file for reading using stdio.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pWav` | `@drwav` | WAV audio-file decoder or writer state. † |
| `filename` | `const: @char` | Filesystem path of the file or directory accessed by the operation. † |
| `pAllocationCallbacks` | `const: @drwav_allocation_callbacks` | Prepared WAV codec allocation callback configuration supplied to this operation. † |

**LMX result type:** `drwav_bool32`.

```c
DRWAV_API drwav_bool32 drwav_init_file ( drwav * pWav , const char * filename , const drwav_allocation_callbacks * pAllocationCallbacks )
```

**Native result:** `drwav_bool32`.

**Call shape [`drwav_init_file`](../audio.lm2#L3496):**

```lm2
audio\dr_wav\drwav_init_file(input_pWav input_filename input_pAllocationCallbacks)
```

<details>
<summary>Details from the library documentation</summary>

This holds the internal FILE object until drwav_uninit() is called. Keep this in mind if you're caching drwav
objects because the operating system may restrict the number of file handles an application can have open at
any given time.

</details>

**Implementation in header:** [dr_wav.h:5459](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-5459) · [LMX adapter: audio.lm2:3485](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3485)

Source: [dr_wav.h:1240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1240) · [LMX adapter: audio.lm2:3485](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3485) · [dr_wav.h:1247](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1247) · [LMX adapter: audio.lm2:3485](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3485)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1247 (dr_wav: drwav_init_file)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1247) · [LMX adapter: audio.lm2:3485](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3485)


<a id="method-capi_bdb4ba251bae1f39"></a>
## `drwav_init_file_ex`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pWav` | `@drwav` | WAV audio-file decoder or writer state. † |
| `filename` | `const: @char` | Filesystem path of the file or directory accessed by the operation. † |
| `onChunk` | `drwav_chunk_proc` | Callback invoked for additional chunks encountered while opening the audio container. † |
| `pChunkUserData` | `@` | Application context passed to the chunk-enumeration callback. † |
| `flags` | `drwav_uint32` | Loading-option bit mask: sequential reading avoids backwards seeks; metadata collection is selected by DRWAV_WITH_METADATA. † |
| `pAllocationCallbacks` | `const: @drwav_allocation_callbacks` | Prepared WAV codec allocation callback configuration supplied to this operation. † |

**LMX result type:** `drwav_bool32`.

```c
DRWAV_API drwav_bool32 drwav_init_file_ex ( drwav * pWav , const char * filename , drwav_chunk_proc onChunk , void * pChunkUserData , drwav_uint32 flags , const drwav_allocation_callbacks * pAllocationCallbacks )
```

**Native result:** `drwav_bool32`.

**Call shape [`drwav_init_file_ex`](../audio.lm2#L3462):**

```lm2
audio\dr_wav\drwav_init_file_ex(input_pWav input_filename input_onChunk input_pChunkUserData input_flags input_pAllocationCallbacks)
```

**Implementation in header:** [dr_wav.h:5484](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-5484) · [LMX adapter: audio.lm2:3444](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3444)

Source: [dr_wav.h:1248](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1248) · [LMX adapter: audio.lm2:3444](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3444) · [dr_wav.h:290](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-290) · [LMX adapter: audio.lm2:3444](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3444)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1248 (dr_wav: drwav_init_file_ex)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1248) · [LMX adapter: audio.lm2:3444](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3444)


<a id="method-capi_0dbcb2b914e434eb"></a>
## `drwav_init_file_ex_w`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pWav` | `@drwav` | WAV audio-file decoder or writer state. † |
| `filename` | `const: @wchar_t` | Filesystem path of the audio file, supplied as a wide-character string. † |
| `onChunk` | `drwav_chunk_proc` | Callback invoked for additional chunks encountered while opening the audio container. † |
| `pChunkUserData` | `@` | Application context passed to the chunk-enumeration callback. † |
| `flags` | `drwav_uint32` | Loading-option bit mask: sequential reading avoids backwards seeks; metadata collection is selected by DRWAV_WITH_METADATA. † |
| `pAllocationCallbacks` | `const: @drwav_allocation_callbacks` | Prepared WAV codec allocation callback configuration supplied to this operation. † |

**LMX result type:** `drwav_bool32`.

```c
DRWAV_API drwav_bool32 drwav_init_file_ex_w ( drwav * pWav , const wchar_t * filename , drwav_chunk_proc onChunk , void * pChunkUserData , drwav_uint32 flags , const drwav_allocation_callbacks * pAllocationCallbacks )
```

**Native result:** `drwav_bool32`.

**Call shape [`drwav_init_file_ex_w`](../audio.lm2#L3642):**

```lm2
audio\dr_wav\drwav_init_file_ex_w(input_pWav input_filename input_onChunk input_pChunkUserData input_flags input_pAllocationCallbacks)
```

**Implementation in header:** [dr_wav.h:5501](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-5501) · [LMX adapter: audio.lm2:3624](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3624)

Source: [dr_wav.h:1250](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1250) · [LMX adapter: audio.lm2:3624](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3624) · [dr_wav.h:290](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-290) · [LMX adapter: audio.lm2:3624](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3624)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1250 (dr_wav: drwav_init_file_ex_w)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1250) · [LMX adapter: audio.lm2:3624](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3624)


<a id="method-capi_ae6952e90e5b4c19"></a>
## `drwav_init_file_w`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pWav` | `@drwav` | WAV audio-file decoder or writer state. † |
| `filename` | `const: @wchar_t` | Filesystem path of the audio file, supplied as a wide-character string. † |
| `pAllocationCallbacks` | `const: @drwav_allocation_callbacks` | Prepared WAV codec allocation callback configuration supplied to this operation. † |

**LMX result type:** `drwav_bool32`.

```c
DRWAV_API drwav_bool32 drwav_init_file_w ( drwav * pWav , const wchar_t * filename , const drwav_allocation_callbacks * pAllocationCallbacks )
```

**Native result:** `drwav_bool32`.

**Call shape [`drwav_init_file_w`](../audio.lm2#L3675):**

```lm2
audio\dr_wav\drwav_init_file_w(input_pWav input_filename input_pAllocationCallbacks)
```

**Implementation in header:** [dr_wav.h:5496](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-5496) · [LMX adapter: audio.lm2:3665](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3665)

Source: [dr_wav.h:1249](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1249) · [LMX adapter: audio.lm2:3665](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3665)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1249 (dr_wav: drwav_init_file_w)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1249) · [LMX adapter: audio.lm2:3665](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3665)


<a id="method-capi_2f4312725931e61f"></a>
## `drwav_init_file_with_metadata`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pWav` | `@drwav` | WAV audio-file decoder or writer state. † |
| `filename` | `const: @char` | Filesystem path of the file or directory accessed by the operation. † |
| `flags` | `drwav_uint32` | Loading-option bit mask: sequential reading avoids backwards seeks; metadata collection is selected by DRWAV_WITH_METADATA. † |
| `pAllocationCallbacks` | `const: @drwav_allocation_callbacks` | Prepared WAV codec allocation callback configuration supplied to this operation. † |

**LMX result type:** `drwav_bool32`.

```c
DRWAV_API drwav_bool32 drwav_init_file_with_metadata ( drwav * pWav , const char * filename , drwav_uint32 flags , const drwav_allocation_callbacks * pAllocationCallbacks )
```

**Native result:** `drwav_bool32`.

**Call shape [`drwav_init_file_with_metadata`](../audio.lm2#L3480):**

```lm2
audio\dr_wav\drwav_init_file_with_metadata(input_pWav input_filename input_flags input_pAllocationCallbacks)
```

**Implementation in header:** [dr_wav.h:5513](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-5513) · [LMX adapter: audio.lm2:3467](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3467)

Source: [dr_wav.h:1251](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1251) · [LMX adapter: audio.lm2:3467](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3467) · [dr_wav.h:290](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-290) · [LMX adapter: audio.lm2:3467](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3467)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1251 (dr_wav: drwav_init_file_with_metadata)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1251) · [LMX adapter: audio.lm2:3467](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3467)


<a id="method-capi_bc9efb2203fd2538"></a>
## `drwav_init_file_with_metadata_w`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pWav` | `@drwav` | WAV audio-file decoder or writer state. † |
| `filename` | `const: @wchar_t` | Filesystem path of the audio file, supplied as a wide-character string. † |
| `flags` | `drwav_uint32` | Loading-option bit mask: sequential reading avoids backwards seeks; metadata collection is selected by DRWAV_WITH_METADATA. † |
| `pAllocationCallbacks` | `const: @drwav_allocation_callbacks` | Prepared WAV codec allocation callback configuration supplied to this operation. † |

**LMX result type:** `drwav_bool32`.

```c
DRWAV_API drwav_bool32 drwav_init_file_with_metadata_w ( drwav * pWav , const wchar_t * filename , drwav_uint32 flags , const drwav_allocation_callbacks * pAllocationCallbacks )
```

**Native result:** `drwav_bool32`.

**Call shape [`drwav_init_file_with_metadata_w`](../audio.lm2#L3660):**

```lm2
audio\dr_wav\drwav_init_file_with_metadata_w(input_pWav input_filename input_flags input_pAllocationCallbacks)
```

**Implementation in header:** [dr_wav.h:5525](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-5525) · [LMX adapter: audio.lm2:3647](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3647)

Source: [dr_wav.h:1252](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1252) · [LMX adapter: audio.lm2:3647](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3647) · [dr_wav.h:290](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-290) · [LMX adapter: audio.lm2:3647](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3647)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1252 (dr_wav: drwav_init_file_with_metadata_w)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1252) · [LMX adapter: audio.lm2:3647](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3647)


<a id="method-capi_db60c6ab041f16ff"></a>
## `drwav_init_file_write`

Helper for initializing a wave file for writing using stdio.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pWav` | `@drwav` | WAV audio-file decoder or writer state. † |
| `filename` | `const: @char` | Filesystem path of the file or directory accessed by the operation. † |
| `pFormat` | `const: @drwav_data_format` | Output audio description: container, encoding, channel count, sample rate and bits per sample. † |
| `pAllocationCallbacks` | `const: @drwav_allocation_callbacks` | Prepared WAV codec allocation callback configuration supplied to this operation. † |

**LMX result type:** `drwav_bool32`.

```c
DRWAV_API drwav_bool32 drwav_init_file_write ( drwav * pWav , const char * filename , const drwav_data_format * pFormat , const drwav_allocation_callbacks * pAllocationCallbacks )
```

**Native result:** `drwav_bool32`.

**Call shape [`drwav_init_file_write`](../audio.lm2#L3556):**

```lm2
audio\dr_wav\drwav_init_file_write(input_pWav input_filename input_pFormat input_pAllocationCallbacks)
```

<details>
<summary>Details from the library documentation</summary>

This holds the internal FILE object until drwav_uninit() is called. Keep this in mind if you're caching drwav
objects because the operating system may restrict the number of file handles an application can have open at
any given time.

</details>

**Implementation in header:** [dr_wav.h:5581](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-5581) · [LMX adapter: audio.lm2:3542](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3542)

Source: [dr_wav.h:1255](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1255) · [LMX adapter: audio.lm2:3542](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3542) · [dr_wav.h:1262](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1262) · [LMX adapter: audio.lm2:3542](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3542)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1262 (dr_wav: drwav_init_file_write)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1262) · [LMX adapter: audio.lm2:3542](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3542)


<a id="method-capi_ac9ae8dcf2e64baf"></a>
## `drwav_init_file_write_sequential`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pWav` | `@drwav` | WAV audio-file decoder or writer state. † |
| `filename` | `const: @char` | Filesystem path of the file or directory accessed by the operation. † |
| `pFormat` | `const: @drwav_data_format` | Output audio description: container, encoding, channel count, sample rate and bits per sample. † |
| `totalSampleCount` | `drwav_uint64` | Total number of individual samples to write, including samples from every channel; used to size the sequential file header. † |
| `pAllocationCallbacks` | `const: @drwav_allocation_callbacks` | Prepared WAV codec allocation callback configuration supplied to this operation. † |

**LMX result type:** `drwav_bool32`.

```c
DRWAV_API drwav_bool32 drwav_init_file_write_sequential ( drwav * pWav , const char * filename , const drwav_data_format * pFormat , drwav_uint64 totalSampleCount , const drwav_allocation_callbacks * pAllocationCallbacks )
```

**Native result:** `drwav_bool32`.

**Call shape [`drwav_init_file_write_sequential`](../audio.lm2#L3537):**

```lm2
audio\dr_wav\drwav_init_file_write_sequential(input_pWav input_filename input_pFormat input_totalSampleCount input_pAllocationCallbacks)
```

**Implementation in header:** [dr_wav.h:5586](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-5586) · [LMX adapter: audio.lm2:3521](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3521)

Source: [dr_wav.h:1263](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1263) · [LMX adapter: audio.lm2:3521](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3521)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1263 (dr_wav: drwav_init_file_write_sequential)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1263) · [LMX adapter: audio.lm2:3521](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3521)


<a id="method-capi_12e57dc248a5d080"></a>
## `drwav_init_file_write_sequential_pcm_frames`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pWav` | `@drwav` | WAV audio-file decoder or writer state. † |
| `filename` | `const: @char` | Filesystem path of the file or directory accessed by the operation. † |
| `pFormat` | `const: @drwav_data_format` | Output audio description: container, encoding, channel count, sample rate and bits per sample. † |
| `totalPCMFrameCount` | `drwav_uint64` | Total number of PCM frames to write; each frame contains one sample for every channel. † |
| `pAllocationCallbacks` | `const: @drwav_allocation_callbacks` | Prepared WAV codec allocation callback configuration supplied to this operation. † |

**LMX result type:** `drwav_bool32`.

```c
DRWAV_API drwav_bool32 drwav_init_file_write_sequential_pcm_frames ( drwav * pWav , const char * filename , const drwav_data_format * pFormat , drwav_uint64 totalPCMFrameCount , const drwav_allocation_callbacks * pAllocationCallbacks )
```

**Native result:** `drwav_bool32`.

**Call shape [`drwav_init_file_write_sequential_pcm_frames`](../audio.lm2#L3517):**

```lm2
audio\dr_wav\drwav_init_file_write_sequential_pcm_frames(input_pWav input_filename input_pFormat input_totalPCMFrameCount input_pAllocationCallbacks)
```

**Implementation in header:** [dr_wav.h:5591](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-5591) · [LMX adapter: audio.lm2:3501](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3501)

Source: [dr_wav.h:1264](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1264) · [LMX adapter: audio.lm2:3501](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3501)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1264 (dr_wav: drwav_init_file_write_sequential_pcm_frames)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1264) · [LMX adapter: audio.lm2:3501](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3501)


<a id="method-capi_1d82ea451ad3ce6c"></a>
## `drwav_init_file_write_sequential_pcm_frames_w`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pWav` | `@drwav` | WAV audio-file decoder or writer state. † |
| `filename` | `const: @wchar_t` | Filesystem path of the audio file, supplied as a wide-character string. † |
| `pFormat` | `const: @drwav_data_format` | Output audio description: container, encoding, channel count, sample rate and bits per sample. † |
| `totalPCMFrameCount` | `drwav_uint64` | Total number of PCM frames to write; each frame contains one sample for every channel. † |
| `pAllocationCallbacks` | `const: @drwav_allocation_callbacks` | Prepared WAV codec allocation callback configuration supplied to this operation. † |

**LMX result type:** `drwav_bool32`.

```c
DRWAV_API drwav_bool32 drwav_init_file_write_sequential_pcm_frames_w ( drwav * pWav , const wchar_t * filename , const drwav_data_format * pFormat , drwav_uint64 totalPCMFrameCount , const drwav_allocation_callbacks * pAllocationCallbacks )
```

**Native result:** `drwav_bool32`.

**Call shape [`drwav_init_file_write_sequential_pcm_frames_w`](../audio.lm2#L3696):**

```lm2
audio\dr_wav\drwav_init_file_write_sequential_pcm_frames_w(input_pWav input_filename input_pFormat input_totalPCMFrameCount input_pAllocationCallbacks)
```

**Implementation in header:** [dr_wav.h:5611](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-5611) · [LMX adapter: audio.lm2:3680](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3680)

Source: [dr_wav.h:1267](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1267) · [LMX adapter: audio.lm2:3680](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3680)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1267 (dr_wav: drwav_init_file_write_sequential_pcm_frames_w)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1267) · [LMX adapter: audio.lm2:3680](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3680)


<a id="method-capi_25c77a1b7346429d"></a>
## `drwav_init_file_write_sequential_w`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pWav` | `@drwav` | WAV audio-file decoder or writer state. † |
| `filename` | `const: @wchar_t` | Filesystem path of the audio file, supplied as a wide-character string. † |
| `pFormat` | `const: @drwav_data_format` | Output audio description: container, encoding, channel count, sample rate and bits per sample. † |
| `totalSampleCount` | `drwav_uint64` | Total number of individual samples to write, including samples from every channel; used to size the sequential file header. † |
| `pAllocationCallbacks` | `const: @drwav_allocation_callbacks` | Prepared WAV codec allocation callback configuration supplied to this operation. † |

**LMX result type:** `drwav_bool32`.

```c
DRWAV_API drwav_bool32 drwav_init_file_write_sequential_w ( drwav * pWav , const wchar_t * filename , const drwav_data_format * pFormat , drwav_uint64 totalSampleCount , const drwav_allocation_callbacks * pAllocationCallbacks )
```

**Native result:** `drwav_bool32`.

**Call shape [`drwav_init_file_write_sequential_w`](../audio.lm2#L3716):**

```lm2
audio\dr_wav\drwav_init_file_write_sequential_w(input_pWav input_filename input_pFormat input_totalSampleCount input_pAllocationCallbacks)
```

**Implementation in header:** [dr_wav.h:5606](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-5606) · [LMX adapter: audio.lm2:3700](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3700)

Source: [dr_wav.h:1266](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1266) · [LMX adapter: audio.lm2:3700](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3700)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1266 (dr_wav: drwav_init_file_write_sequential_w)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1266) · [LMX adapter: audio.lm2:3700](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3700)


<a id="method-capi_0b03cdc1bd25015b"></a>
## `drwav_init_file_write_w`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pWav` | `@drwav` | WAV audio-file decoder or writer state. † |
| `filename` | `const: @wchar_t` | Filesystem path of the audio file, supplied as a wide-character string. † |
| `pFormat` | `const: @drwav_data_format` | Output audio description: container, encoding, channel count, sample rate and bits per sample. † |
| `pAllocationCallbacks` | `const: @drwav_allocation_callbacks` | Prepared WAV codec allocation callback configuration supplied to this operation. † |

**LMX result type:** `drwav_bool32`.

```c
DRWAV_API drwav_bool32 drwav_init_file_write_w ( drwav * pWav , const wchar_t * filename , const drwav_data_format * pFormat , const drwav_allocation_callbacks * pAllocationCallbacks )
```

**Native result:** `drwav_bool32`.

**Call shape [`drwav_init_file_write_w`](../audio.lm2#L3734):**

```lm2
audio\dr_wav\drwav_init_file_write_w(input_pWav input_filename input_pFormat input_pAllocationCallbacks)
```

**Implementation in header:** [dr_wav.h:5601](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-5601) · [LMX adapter: audio.lm2:3721](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3721)

Source: [dr_wav.h:1265](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1265) · [LMX adapter: audio.lm2:3721](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3721)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1265 (dr_wav: drwav_init_file_write_w)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1265) · [LMX adapter: audio.lm2:3721](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3721)


<a id="method-capi_6ed06742887fccb8"></a>
## `drwav_init_memory`

Helper for initializing a loader from a pre-allocated memory buffer.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pWav` | `@drwav` | WAV audio-file decoder or writer state. † |
| `data` | `const: @` | Memory buffer containing the encoded WAV/audio-container file to open and decode. † |
| `dataSize` | `size_t` | Length or extent of the data referenced by `data`. † |
| `pAllocationCallbacks` | `const: @drwav_allocation_callbacks` | Prepared WAV codec allocation callback configuration supplied to this operation. † |

**LMX result type:** `drwav_bool32`.

```c
DRWAV_API drwav_bool32 drwav_init_memory ( drwav * pWav , const void * data , size_t dataSize , const drwav_allocation_callbacks * pAllocationCallbacks )
```

**Native result:** `drwav_bool32`.

**Call shape [`drwav_init_memory`](../audio.lm2#L3619):**

```lm2
audio\dr_wav\drwav_init_memory(input_pWav input_data input_dataSize input_pAllocationCallbacks)
```

<details>
<summary>Details from the library documentation</summary>

This does not create a copy of the data. It is up to the application to ensure the buffer remains valid for
the lifetime of the drwav object.

The buffer should contain the contents of the entire wave file, not just the sample data.

</details>

**Implementation in header:** [dr_wav.h:5759](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-5759) · [LMX adapter: audio.lm2:3606](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3606)

Source: [dr_wav.h:1270](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1270) · [LMX adapter: audio.lm2:3606](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3606) · [dr_wav.h:1278](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1278) · [LMX adapter: audio.lm2:3606](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3606)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1278 (dr_wav: drwav_init_memory)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1278) · [LMX adapter: audio.lm2:3606](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3606)


<a id="method-capi_9bb5d557a237e455"></a>
## `drwav_init_memory_ex`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pWav` | `@drwav` | WAV audio-file decoder or writer state. † |
| `data` | `const: @` | Memory buffer containing the encoded WAV/audio-container file to open and decode. † |
| `dataSize` | `size_t` | Length or extent of the data referenced by `data`. † |
| `onChunk` | `drwav_chunk_proc` | Callback invoked for additional chunks encountered while opening the audio container. † |
| `pChunkUserData` | `@` | Application context passed to the chunk-enumeration callback. † |
| `flags` | `drwav_uint32` | Loading-option bit mask: sequential reading avoids backwards seeks; metadata collection is selected by DRWAV_WITH_METADATA. † |
| `pAllocationCallbacks` | `const: @drwav_allocation_callbacks` | Prepared WAV codec allocation callback configuration supplied to this operation. † |

**LMX result type:** `drwav_bool32`.

```c
DRWAV_API drwav_bool32 drwav_init_memory_ex ( drwav * pWav , const void * data , size_t dataSize , drwav_chunk_proc onChunk , void * pChunkUserData , drwav_uint32 flags , const drwav_allocation_callbacks * pAllocationCallbacks )
```

**Native result:** `drwav_bool32`.

**Call shape [`drwav_init_memory_ex`](../audio.lm2#L3581):**

```lm2
audio\dr_wav\drwav_init_memory_ex(input_pWav input_data input_dataSize input_onChunk input_pChunkUserData input_flags input_pAllocationCallbacks)
```

**Implementation in header:** [dr_wav.h:5764](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-5764) · [LMX adapter: audio.lm2:3561](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3561)

Source: [dr_wav.h:1279](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1279) · [LMX adapter: audio.lm2:3561](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3561) · [dr_wav.h:290](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-290) · [LMX adapter: audio.lm2:3561](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3561)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1279 (dr_wav: drwav_init_memory_ex)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1279) · [LMX adapter: audio.lm2:3561](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3561)


<a id="method-capi_f3e6635e89d45395"></a>
## `drwav_init_memory_with_metadata`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pWav` | `@drwav` | WAV audio-file decoder or writer state. † |
| `data` | `const: @` | Memory buffer containing the encoded WAV/audio-container file to open and decode. † |
| `dataSize` | `size_t` | Length or extent of the data referenced by `data`. † |
| `flags` | `drwav_uint32` | Loading-option bit mask: sequential reading avoids backwards seeks; metadata collection is selected by DRWAV_WITH_METADATA. † |
| `pAllocationCallbacks` | `const: @drwav_allocation_callbacks` | Prepared WAV codec allocation callback configuration supplied to this operation. † |

**LMX result type:** `drwav_bool32`.

```c
DRWAV_API drwav_bool32 drwav_init_memory_with_metadata ( drwav * pWav , const void * data , size_t dataSize , drwav_uint32 flags , const drwav_allocation_callbacks * pAllocationCallbacks )
```

**Native result:** `drwav_bool32`.

**Call shape [`drwav_init_memory_with_metadata`](../audio.lm2#L3601):**

```lm2
audio\dr_wav\drwav_init_memory_with_metadata(input_pWav input_data input_dataSize input_flags input_pAllocationCallbacks)
```

**Implementation in header:** [dr_wav.h:5781](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-5781) · [LMX adapter: audio.lm2:3586](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3586)

Source: [dr_wav.h:1280](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1280) · [LMX adapter: audio.lm2:3586](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3586) · [dr_wav.h:290](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-290) · [LMX adapter: audio.lm2:3586](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3586)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1280 (dr_wav: drwav_init_memory_with_metadata)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1280) · [LMX adapter: audio.lm2:3586](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3586)


<a id="method-capi_f98514bfe0f9373f"></a>
## `drwav_init_memory_write`

Helper for initializing a writer which outputs data to a memory buffer.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pWav` | `@drwav` | WAV audio-file decoder or writer state. † |
| `ppData` | `@@` | Receives the allocated output-file buffer; use the completed buffer after drwav_uninit and release it with drwav_free. † |
| `pDataSize` | `@size_t` | Receives the current size, in bytes, of the encoded output-file buffer. † |
| `pFormat` | `const: @drwav_data_format` | Output audio description: container, encoding, channel count, sample rate and bits per sample. † |
| `pAllocationCallbacks` | `const: @drwav_allocation_callbacks` | Prepared WAV codec allocation callback configuration supplied to this operation. † |

**LMX result type:** `drwav_bool32`.

```c
DRWAV_API drwav_bool32 drwav_init_memory_write ( drwav * pWav , void * * ppData , size_t * pDataSize , const drwav_data_format * pFormat , const drwav_allocation_callbacks * pAllocationCallbacks )
```

**Native result:** `drwav_bool32`.

**Call shape [`drwav_init_memory_write`](../audio.lm2#L4362):**

```lm2
audio\dr_wav\drwav_init_memory_write(input_pWav input_ppData input_pDataSize input_pFormat input_pAllocationCallbacks)
```

<details>
<summary>Details from the library documentation</summary>

dr_wav will manage the memory allocations, however it is up to the caller to free the data with drwav_free().

The buffer will remain allocated even after drwav_uninit() is called. The buffer should not be considered valid
until after drwav_uninit() has been called.

</details>

**Implementation in header:** [dr_wav.h:5821](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-5821) · [LMX adapter: audio.lm2:4345](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4345)

Source: [dr_wav.h:1282](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1282) · [LMX adapter: audio.lm2:4345](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4345) · [dr_wav.h:1290](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1290) · [LMX adapter: audio.lm2:4345](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4345) · [dr_wav.h:1287](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1287) · [LMX adapter: audio.lm2:4345](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4345)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1290 (dr_wav: drwav_init_memory_write)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1290) · [LMX adapter: audio.lm2:4345](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4345)

<a id="scenario-more_systems_wav_memory"></a>
**Write and read four WAV samples**

Create a mono WAV in memory at 8000 samples per second with 16-bit samples. Closing the writer completes the container header.

```lm3
include: "../bindings/audio.lm2"
include: "../bindings/standard.lm2"
include: "../bindings/extensions/media_dr_wav.lm2"

MoreSystemsWavMemory:
    return: int
    run:
        audio\dr_wav\drwav: writer
        audio\dr_wav\drwav: reader
        DrWavNative\Format: format
        format\container := DrWavNative\drwav_container_riff()
        format\format := DrWavNative\DR_WAVE_FORMAT_PCM()
        format\channels := 1
        format\sampleRate := 8000
        format\bitsPerSample := 16
        []short: samples := [-1000 0 1000 2000]
        [4]short: restored
        @: bytes := 0
        size_t: size := 0
        Standard\assert(audio\dr_wav\drwav_init_memory_write(@writer @bytes @size @format 0))
        Standard\assert(audio\dr_wav\drwav_write_pcm_frames(@writer 4 @samples[0]) = 4)
        Standard\assert(audio\dr_wav\drwav_uninit(@writer) = DrWavNative\DRWAV_SUCCESS())
        Standard\assert(audio\dr_wav\drwav_init_memory(@reader bytes size 0))
        Standard\assert(reader\channels = 1 && reader\sampleRate = 8000 && reader\totalPCMFrameCount = 4)
        Standard\assert(audio\dr_wav\drwav_read_pcm_frames_s16(@reader 4 @restored[0]) = 4)
        Standard\assert(Standard\memcmp(@samples[0] @restored[0] 8) = 0)
        Standard\assert(audio\dr_wav\drwav_uninit(@reader) = DrWavNative\DRWAV_SUCCESS())
        audio\dr_wav\drwav_free(bytes 0)
        Standard\puts("WAV: 8000 Hz mono, 4 samples preserved")
        return: 0
```

The reader sees one channel and four samples; −1000, 0, 1000 and 2000 are preserved exactly. Release the reader and its backing buffer separately.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_wav_memory.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_wav_memory.lm3&lang=en&ref=main#line-1)


<a id="method-capi_73d71d2acb2d9525"></a>
## `drwav_init_memory_write_sequential`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pWav` | `@drwav` | WAV audio-file decoder or writer state. † |
| `ppData` | `@@` | Receives the allocated output-file buffer; use the completed buffer after drwav_uninit and release it with drwav_free. † |
| `pDataSize` | `@size_t` | Receives the current size, in bytes, of the encoded output-file buffer. † |
| `pFormat` | `const: @drwav_data_format` | Output audio description: container, encoding, channel count, sample rate and bits per sample. † |
| `totalSampleCount` | `drwav_uint64` | Total number of individual samples to write, including samples from every channel; used to size the sequential file header. † |
| `pAllocationCallbacks` | `const: @drwav_allocation_callbacks` | Prepared WAV codec allocation callback configuration supplied to this operation. † |

**LMX result type:** `drwav_bool32`.

```c
DRWAV_API drwav_bool32 drwav_init_memory_write_sequential ( drwav * pWav , void * * ppData , size_t * pDataSize , const drwav_data_format * pFormat , drwav_uint64 totalSampleCount , const drwav_allocation_callbacks * pAllocationCallbacks )
```

**Native result:** `drwav_bool32`.

**Call shape [`drwav_init_memory_write_sequential`](../audio.lm2#L4340):**

```lm2
audio\dr_wav\drwav_init_memory_write_sequential(input_pWav input_ppData input_pDataSize input_pFormat input_totalSampleCount input_pAllocationCallbacks)
```

**Implementation in header:** [dr_wav.h:5826](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-5826) · [LMX adapter: audio.lm2:4321](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4321)

Source: [dr_wav.h:1291](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1291) · [LMX adapter: audio.lm2:4321](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4321) · [dr_wav.h:1287](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1287) · [LMX adapter: audio.lm2:4321](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4321)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1291 (dr_wav: drwav_init_memory_write_sequential)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1291) · [LMX adapter: audio.lm2:4321](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4321)


<a id="method-capi_7ab3db6729362b0e"></a>
## `drwav_init_memory_write_sequential_pcm_frames`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pWav` | `@drwav` | WAV audio-file decoder or writer state. † |
| `ppData` | `@@` | Receives the allocated output-file buffer; use the completed buffer after drwav_uninit and release it with drwav_free. † |
| `pDataSize` | `@size_t` | Receives the current size, in bytes, of the encoded output-file buffer. † |
| `pFormat` | `const: @drwav_data_format` | Output audio description: container, encoding, channel count, sample rate and bits per sample. † |
| `totalPCMFrameCount` | `drwav_uint64` | Total number of PCM frames to write; each frame contains one sample for every channel. † |
| `pAllocationCallbacks` | `const: @drwav_allocation_callbacks` | Prepared WAV codec allocation callback configuration supplied to this operation. † |

**LMX result type:** `drwav_bool32`.

```c
DRWAV_API drwav_bool32 drwav_init_memory_write_sequential_pcm_frames ( drwav * pWav , void * * ppData , size_t * pDataSize , const drwav_data_format * pFormat , drwav_uint64 totalPCMFrameCount , const drwav_allocation_callbacks * pAllocationCallbacks )
```

**Native result:** `drwav_bool32`.

**Call shape [`drwav_init_memory_write_sequential_pcm_frames`](../audio.lm2#L4317):**

```lm2
audio\dr_wav\drwav_init_memory_write_sequential_pcm_frames(input_pWav input_ppData input_pDataSize input_pFormat input_totalPCMFrameCount input_pAllocationCallbacks)
```

**Implementation in header:** [dr_wav.h:5831](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-5831) · [LMX adapter: audio.lm2:4298](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4298)

Source: [dr_wav.h:1292](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1292) · [LMX adapter: audio.lm2:4298](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4298) · [dr_wav.h:1287](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1287) · [LMX adapter: audio.lm2:4298](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4298)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1292 (dr_wav: drwav_init_memory_write_sequential_pcm_frames)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1292) · [LMX adapter: audio.lm2:4298](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4298)


<a id="method-capi_a4d5473131f1a8f2"></a>
## `drwav_init_with_metadata`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pWav` | `@drwav` | WAV audio-file decoder or writer state. † |
| `onRead` | `drwav_read_proc` | Callback that reads bytes from the input stream and returns the number actually read. † |
| `onSeek` | `drwav_seek_proc` | Callback that moves the position in the underlying stream relative to the requested origin. † |
| `onTell` | `drwav_tell_proc` | Callback that reports the current byte position in the underlying stream. † |
| `pUserData` | `@` | Application-defined context associated with this operation or object. † |
| `flags` | `drwav_uint32` | Loading-option bit mask: sequential reading avoids backwards seeks; metadata collection is selected by DRWAV_WITH_METADATA. † |
| `pAllocationCallbacks` | `const: @drwav_allocation_callbacks` | Prepared WAV codec allocation callback configuration supplied to this operation. † |

**LMX result type:** `drwav_bool32`.

```c
DRWAV_API drwav_bool32 drwav_init_with_metadata ( drwav * pWav , drwav_read_proc onRead , drwav_seek_proc onSeek , drwav_tell_proc onTell , void * pUserData , drwav_uint32 flags , const drwav_allocation_callbacks * pAllocationCallbacks )
```

**Native result:** `drwav_bool32`.

**Call shape [`drwav_init_with_metadata`](../audio.lm2#L3791):**

```lm2
audio\dr_wav\drwav_init_with_metadata(input_pWav input_onRead input_onSeek input_onTell input_pUserData input_flags input_pAllocationCallbacks)
```

**Implementation in header:** [dr_wav.h:4033](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-4033) · [LMX adapter: audio.lm2:3770](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3770)

Source: [dr_wav.h:998](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-998) · [LMX adapter: audio.lm2:3770](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3770) · [dr_wav.h:290](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-290) · [LMX adapter: audio.lm2:3770](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3770)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:998 (dr_wav: drwav_init_with_metadata)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-998) · [LMX adapter: audio.lm2:3770](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3770)


<a id="method-capi_1f882198d69d8dd6"></a>
## `drwav_init_write`

Initializes a pre-allocated drwav object for writing.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pWav` | `@drwav` | WAV audio-file decoder or writer state. † |
| `pFormat` | `const: @drwav_data_format` | Output audio description: container, encoding, channel count, sample rate and bits per sample. † |
| `onWrite` | `drwav_write_proc` | Callback that writes supplied bytes to the output stream and returns the number actually written. † |
| `onSeek` | `drwav_seek_proc` | Callback that moves the position in the underlying stream relative to the requested origin. † |
| `pUserData` | `@` | Application-defined context associated with this operation or object. † |
| `pAllocationCallbacks` | `const: @drwav_allocation_callbacks` | Prepared WAV codec allocation callback configuration supplied to this operation. † |

**LMX result type:** `drwav_bool32`.

```c
DRWAV_API drwav_bool32 drwav_init_write ( drwav * pWav , const drwav_data_format * pFormat , drwav_write_proc onWrite , drwav_seek_proc onSeek , void * pUserData , const drwav_allocation_callbacks * pAllocationCallbacks )
```

**Native result:** `drwav_bool32`.

**Call shape [`drwav_init_write`](../audio.lm2#L4267):**

```lm2
audio\dr_wav\drwav_init_write(input_pWav input_pFormat input_onWrite input_onSeek input_pUserData input_pAllocationCallbacks)
```

<details>
<summary>Details from the library documentation</summary>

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

</details>

**Implementation in header:** [dr_wav.h:4778](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-4778) · [LMX adapter: audio.lm2:4247](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4247)

Source: [dr_wav.h:1000](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1000) · [LMX adapter: audio.lm2:4247](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4247) · [dr_wav.h:1020](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1020) · [LMX adapter: audio.lm2:4247](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4247)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1020 (dr_wav: drwav_init_write)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1020) · [LMX adapter: audio.lm2:4247](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4247)


<a id="method-capi_4a9606290c578405"></a>
## `drwav_init_write_sequential`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pWav` | `@drwav` | WAV audio-file decoder or writer state. † |
| `pFormat` | `const: @drwav_data_format` | Output audio description: container, encoding, channel count, sample rate and bits per sample. † |
| `totalSampleCount` | `drwav_uint64` | Total number of individual samples to write, including samples from every channel; used to size the sequential file header. † |
| `onWrite` | `drwav_write_proc` | Callback that writes supplied bytes to the output stream and returns the number actually written. † |
| `pUserData` | `@` | Application-defined context associated with this operation or object. † |
| `pAllocationCallbacks` | `const: @drwav_allocation_callbacks` | Prepared WAV codec allocation callback configuration supplied to this operation. † |

**LMX result type:** `drwav_bool32`.

```c
DRWAV_API drwav_bool32 drwav_init_write_sequential ( drwav * pWav , const drwav_data_format * pFormat , drwav_uint64 totalSampleCount , drwav_write_proc onWrite , void * pUserData , const drwav_allocation_callbacks * pAllocationCallbacks )
```

**Native result:** `drwav_bool32`.

**Call shape [`drwav_init_write_sequential`](../audio.lm2#L4213):**

```lm2
audio\dr_wav\drwav_init_write_sequential(input_pWav input_pFormat input_totalSampleCount input_onWrite input_pUserData input_pAllocationCallbacks)
```

**Implementation in header:** [dr_wav.h:4787](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-4787) · [LMX adapter: audio.lm2:4194](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4194)

Source: [dr_wav.h:1021](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1021) · [LMX adapter: audio.lm2:4194](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4194)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1021 (dr_wav: drwav_init_write_sequential)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1021) · [LMX adapter: audio.lm2:4194](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4194)


<a id="method-capi_5d348bbd54e12a2c"></a>
## `drwav_init_write_sequential_pcm_frames`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pWav` | `@drwav` | WAV audio-file decoder or writer state. † |
| `pFormat` | `const: @drwav_data_format` | Output audio description: container, encoding, channel count, sample rate and bits per sample. † |
| `totalPCMFrameCount` | `drwav_uint64` | Total number of PCM frames to write; each frame contains one sample for every channel. † |
| `onWrite` | `drwav_write_proc` | Callback that writes supplied bytes to the output stream and returns the number actually written. † |
| `pUserData` | `@` | Application-defined context associated with this operation or object. † |
| `pAllocationCallbacks` | `const: @drwav_allocation_callbacks` | Prepared WAV codec allocation callback configuration supplied to this operation. † |

**LMX result type:** `drwav_bool32`.

```c
DRWAV_API drwav_bool32 drwav_init_write_sequential_pcm_frames ( drwav * pWav , const drwav_data_format * pFormat , drwav_uint64 totalPCMFrameCount , drwav_write_proc onWrite , void * pUserData , const drwav_allocation_callbacks * pAllocationCallbacks )
```

**Native result:** `drwav_bool32`.

**Call shape [`drwav_init_write_sequential_pcm_frames`](../audio.lm2#L4190):**

```lm2
audio\dr_wav\drwav_init_write_sequential_pcm_frames(input_pWav input_pFormat input_totalPCMFrameCount input_onWrite input_pUserData input_pAllocationCallbacks)
```

**Implementation in header:** [dr_wav.h:4796](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-4796) · [LMX adapter: audio.lm2:4171](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4171)

Source: [dr_wav.h:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1022) · [LMX adapter: audio.lm2:4171](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4171)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1022 (dr_wav: drwav_init_write_sequential_pcm_frames)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1022) · [LMX adapter: audio.lm2:4171](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4171)


<a id="method-capi_645be2f8bc53cf30"></a>
## `drwav_init_write_with_metadata`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pWav` | `@drwav` | WAV audio-file decoder or writer state. † |
| `pFormat` | `const: @drwav_data_format` | Output audio description: container, encoding, channel count, sample rate and bits per sample. † |
| `onWrite` | `drwav_write_proc` | Callback that writes supplied bytes to the output stream and returns the number actually written. † |
| `onSeek` | `drwav_seek_proc` | Callback that moves the position in the underlying stream relative to the requested origin. † |
| `pUserData` | `@` | Application-defined context associated with this operation or object. † |
| `pAllocationCallbacks` | `const: @drwav_allocation_callbacks` | Prepared WAV codec allocation callback configuration supplied to this operation. † |
| `pMetadata` | `@drwav_metadata` | Array of additional container metadata to write or include in the target-size estimate. † |
| `metadataCount` | `drwav_uint32` | Number of metadata records in the pMetadata array. † |

**LMX result type:** `drwav_bool32`.

```c
DRWAV_API drwav_bool32 drwav_init_write_with_metadata ( drwav * pWav , const drwav_data_format * pFormat , drwav_write_proc onWrite , drwav_seek_proc onSeek , void * pUserData , const drwav_allocation_callbacks * pAllocationCallbacks , drwav_metadata * pMetadata , drwav_uint32 metadataCount )
```

**Native result:** `drwav_bool32`.

**Call shape [`drwav_init_write_with_metadata`](../audio.lm2#L4242):**

```lm2
audio\dr_wav\drwav_init_write_with_metadata(input_pWav input_pFormat input_onWrite input_onSeek input_pUserData input_pAllocationCallbacks input_pMetadata input_metadataCount)
```

**Implementation in header:** [dr_wav.h:4805](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-4805) · [LMX adapter: audio.lm2:4218](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4218)

Source: [dr_wav.h:1023](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1023) · [LMX adapter: audio.lm2:4218](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4218)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1023 (dr_wav: drwav_init_write_with_metadata)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1023) · [LMX adapter: audio.lm2:4218](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4218)


<a id="method-capi_d109876f7a7ed32f"></a>
## `drwav_mulaw_to_f32`

Low-level function for converting u-law samples to IEEE 32-bit floating point samples.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pOut` | `@float` | Storage for the result produced by the operation. † |
| `pIn` | `const: @drwav_uint8` | Input array of mu-law encoded samples to convert. † |
| `sampleCount` | `size_t` | Number of individual samples to convert; this count is not a multichannel frame count. † |

```c
DRWAV_API void drwav_mulaw_to_f32 ( float * pOut , const drwav_uint8 * pIn , size_t sampleCount )
```

**Native result:** `void`.

**Call shape [`drwav_mulaw_to_f32`](../audio.lm2#L4457):**

```lm2
audio\dr_wav\drwav_mulaw_to_f32(input_pOut input_pIn input_sampleCount)
```

**Implementation in header:** [dr_wav.h:7702](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-7702) · [LMX adapter: audio.lm2:4440](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4440)

Source: [dr_wav.h:1196](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1196) · [LMX adapter: audio.lm2:4440](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4440) · [dr_wav.h:1197](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1197) · [LMX adapter: audio.lm2:4440](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4440)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1197 (dr_wav: drwav_mulaw_to_f32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1197) · [LMX adapter: audio.lm2:4440](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4440)


<a id="method-capi_76893a747d24d299"></a>
## `drwav_mulaw_to_s16`

Low-level function for converting u-law samples to signed 16-bit PCM samples.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pOut` | `@drwav_int16` | Destination array receiving the converted signed 16-bit PCM samples. † |
| `pIn` | `const: @drwav_uint8` | Input array of mu-law encoded samples to convert. † |
| `sampleCount` | `size_t` | Number of individual samples to convert; this count is not a multichannel frame count. † |

```c
DRWAV_API void drwav_mulaw_to_s16 ( drwav_int16 * pOut , const drwav_uint8 * pIn , size_t sampleCount )
```

**Native result:** `void`.

**Call shape [`drwav_mulaw_to_s16`](../audio.lm2#L4068):**

```lm2
audio\dr_wav\drwav_mulaw_to_s16(input_pOut input_pIn input_sampleCount)
```

**Implementation in header:** [dr_wav.h:7266](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-7266) · [LMX adapter: audio.lm2:4051](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4051)

Source: [dr_wav.h:1161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1161) · [LMX adapter: audio.lm2:4051](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4051) · [dr_wav.h:1162](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1162) · [LMX adapter: audio.lm2:4051](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4051)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1162 (dr_wav: drwav_mulaw_to_s16)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1162) · [LMX adapter: audio.lm2:4051](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4051)


<a id="method-capi_aa01665184b3d8e7"></a>
## `drwav_mulaw_to_s32`

Low-level function for converting u-law samples to signed 32-bit PCM samples.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pOut` | `@drwav_int32` | Destination array receiving the converted signed 32-bit PCM samples. † |
| `pIn` | `const: @drwav_uint8` | Input array of mu-law encoded samples to convert. † |
| `sampleCount` | `size_t` | Number of individual samples to convert; this count is not a multichannel frame count. † |

```c
DRWAV_API void drwav_mulaw_to_s32 ( drwav_int32 * pOut , const drwav_uint8 * pIn , size_t sampleCount )
```

**Native result:** `void`.

**Call shape [`drwav_mulaw_to_s32`](../audio.lm2#L4149):**

```lm2
audio\dr_wav\drwav_mulaw_to_s32(input_pOut input_pIn input_sampleCount)
```

**Implementation in header:** [dr_wav.h:8150](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-8150) · [LMX adapter: audio.lm2:4132](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4132)

Source: [dr_wav.h:1231](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1231) · [LMX adapter: audio.lm2:4132](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4132) · [dr_wav.h:1232](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1232) · [LMX adapter: audio.lm2:4132](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4132)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1232 (dr_wav: drwav_mulaw_to_s32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1232) · [LMX adapter: audio.lm2:4132](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4132)


<a id="method-capi_f5fcd4760cf15ddf"></a>
## `drwav_open_and_read_pcm_frames_f32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `onRead` | `drwav_read_proc` | Callback that reads bytes from the input stream and returns the number actually read. † |
| `onSeek` | `drwav_seek_proc` | Callback that moves the position in the underlying stream relative to the requested origin. † |
| `onTell` | `drwav_tell_proc` | Callback that reports the current byte position in the underlying stream. † |
| `pUserData` | `@` | Application-defined context associated with this operation or object. † |
| `channelsOut` | `@uint` | Receives the number of channels in the decoded audio. † |
| `sampleRateOut` | `@uint` | Receives the audio sample rate in hertz. † |
| `totalFrameCountOut` | `@drwav_uint64` | Receives the number of PCM frames in the returned decoded-audio buffer. † |
| `pAllocationCallbacks` | `const: @drwav_allocation_callbacks` | Prepared WAV codec allocation callback configuration supplied to this operation. † |

**LMX result type:** `@float`.

```c
DRWAV_API float * drwav_open_and_read_pcm_frames_f32 ( drwav_read_proc onRead , drwav_seek_proc onSeek , drwav_tell_proc onTell , void * pUserData , unsigned int * channelsOut , unsigned int * sampleRateOut , drwav_uint64 * totalFrameCountOut , const drwav_allocation_callbacks * pAllocationCallbacks )
```

**Native result:** `float *`.

**Call shape [`drwav_open_and_read_pcm_frames_f32`](../audio.lm2#L3365):**

```lm2
audio\dr_wav\drwav_open_and_read_pcm_frames_f32(input_onRead input_onSeek input_onTell input_pUserData input_channelsOut input_sampleRateOut input_totalFrameCountOut input_pAllocationCallbacks)
```

**Implementation in header:** [dr_wav.h:8332](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-8332) · [LMX adapter: audio.lm2:3343](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3343)

Source: [dr_wav.h:1302](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1302) · [LMX adapter: audio.lm2:3343](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3343)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1302 (dr_wav: drwav_open_and_read_pcm_frames_f32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1302) · [LMX adapter: audio.lm2:3343](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3343)


<a id="method-capi_77ff4621b798a080"></a>
## `drwav_open_and_read_pcm_frames_s16`

Opens and reads an entire wav file in a single operation.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `onRead` | `drwav_read_proc` | Callback that reads bytes from the input stream and returns the number actually read. † |
| `onSeek` | `drwav_seek_proc` | Callback that moves the position in the underlying stream relative to the requested origin. † |
| `onTell` | `drwav_tell_proc` | Callback that reports the current byte position in the underlying stream. † |
| `pUserData` | `@` | Application-defined context associated with this operation or object. † |
| `channelsOut` | `@uint` | Receives the number of channels in the decoded audio. † |
| `sampleRateOut` | `@uint` | Receives the audio sample rate in hertz. † |
| `totalFrameCountOut` | `@drwav_uint64` | Receives the number of PCM frames in the returned decoded-audio buffer. † |
| `pAllocationCallbacks` | `const: @drwav_allocation_callbacks` | Prepared WAV codec allocation callback configuration supplied to this operation. † |

**LMX result type:** `@drwav_int16`.

```c
DRWAV_API drwav_int16 * drwav_open_and_read_pcm_frames_s16 ( drwav_read_proc onRead , drwav_seek_proc onSeek , drwav_tell_proc onTell , void * pUserData , unsigned int * channelsOut , unsigned int * sampleRateOut , drwav_uint64 * totalFrameCountOut , const drwav_allocation_callbacks * pAllocationCallbacks )
```

**Native result:** `drwav_int16 *`.

**Call shape [`drwav_open_and_read_pcm_frames_s16`](../audio.lm2#L3392):**

```lm2
audio\dr_wav\drwav_open_and_read_pcm_frames_s16(input_onRead input_onSeek input_onTell input_pUserData input_channelsOut input_sampleRateOut input_totalFrameCountOut input_pAllocationCallbacks)
```

<details>
<summary>Details from the library documentation</summary>

The return value is a heap-allocated buffer containing the audio data. Use drwav_free() to free the buffer.

</details>

**Implementation in header:** [dr_wav.h:8311](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-8311) · [LMX adapter: audio.lm2:3369](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3369)

Source: [dr_wav.h:1296](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1296) · [LMX adapter: audio.lm2:3369](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3369) · [dr_wav.h:1301](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1301) · [LMX adapter: audio.lm2:3369](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3369)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1301 (dr_wav: drwav_open_and_read_pcm_frames_s16)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1301) · [LMX adapter: audio.lm2:3369](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3369)


<a id="method-capi_167eb6d7fe93afa5"></a>
## `drwav_open_and_read_pcm_frames_s32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `onRead` | `drwav_read_proc` | Callback that reads bytes from the input stream and returns the number actually read. † |
| `onSeek` | `drwav_seek_proc` | Callback that moves the position in the underlying stream relative to the requested origin. † |
| `onTell` | `drwav_tell_proc` | Callback that reports the current byte position in the underlying stream. † |
| `pUserData` | `@` | Application-defined context associated with this operation or object. † |
| `channelsOut` | `@uint` | Receives the number of channels in the decoded audio. † |
| `sampleRateOut` | `@uint` | Receives the audio sample rate in hertz. † |
| `totalFrameCountOut` | `@drwav_uint64` | Receives the number of PCM frames in the returned decoded-audio buffer. † |
| `pAllocationCallbacks` | `const: @drwav_allocation_callbacks` | Prepared WAV codec allocation callback configuration supplied to this operation. † |

**LMX result type:** `@drwav_int32`.

```c
DRWAV_API drwav_int32 * drwav_open_and_read_pcm_frames_s32 ( drwav_read_proc onRead , drwav_seek_proc onSeek , drwav_tell_proc onTell , void * pUserData , unsigned int * channelsOut , unsigned int * sampleRateOut , drwav_uint64 * totalFrameCountOut , const drwav_allocation_callbacks * pAllocationCallbacks )
```

**Native result:** `drwav_int32 *`.

**Call shape [`drwav_open_and_read_pcm_frames_s32`](../audio.lm2#L3339):**

```lm2
audio\dr_wav\drwav_open_and_read_pcm_frames_s32(input_onRead input_onSeek input_onTell input_pUserData input_channelsOut input_sampleRateOut input_totalFrameCountOut input_pAllocationCallbacks)
```

**Implementation in header:** [dr_wav.h:8353](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-8353) · [LMX adapter: audio.lm2:3317](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3317)

Source: [dr_wav.h:1303](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1303) · [LMX adapter: audio.lm2:3317](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3317)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1303 (dr_wav: drwav_open_and_read_pcm_frames_s32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1303) · [LMX adapter: audio.lm2:3317](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3317)


<a id="method-capi_f35251402823d34b"></a>
## `drwav_open_file_and_read_pcm_frames_f32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `filename` | `const: @char` | Filesystem path of the file or directory accessed by the operation. † |
| `channelsOut` | `@uint` | Receives the number of channels in the decoded audio. † |
| `sampleRateOut` | `@uint` | Receives the audio sample rate in hertz. † |
| `totalFrameCountOut` | `@drwav_uint64` | Receives the number of PCM frames in the returned decoded-audio buffer. † |
| `pAllocationCallbacks` | `const: @drwav_allocation_callbacks` | Prepared WAV codec allocation callback configuration supplied to this operation. † |

**LMX result type:** `@float`.

```c
DRWAV_API float * drwav_open_file_and_read_pcm_frames_f32 ( const char * filename , unsigned int * channelsOut , unsigned int * sampleRateOut , drwav_uint64 * totalFrameCountOut , const drwav_allocation_callbacks * pAllocationCallbacks )
```

**Native result:** `float *`.

**Call shape [`drwav_open_file_and_read_pcm_frames_f32`](../audio.lm2#L3195):**

```lm2
audio\dr_wav\drwav_open_file_and_read_pcm_frames_f32(input_filename input_channelsOut input_sampleRateOut input_totalFrameCountOut input_pAllocationCallbacks)
```

**Implementation in header:** [dr_wav.h:8396](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-8396) · [LMX adapter: audio.lm2:3181](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3181)

Source: [dr_wav.h:1311](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1311) · [LMX adapter: audio.lm2:3181](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3181)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1311 (dr_wav: drwav_open_file_and_read_pcm_frames_f32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1311) · [LMX adapter: audio.lm2:3181](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3181)


<a id="method-capi_ca17a62c788ce4c2"></a>
## `drwav_open_file_and_read_pcm_frames_f32_w`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `filename` | `const: @wchar_t` | Filesystem path of the audio file, supplied as a wide-character string. † |
| `channelsOut` | `@uint` | Receives the number of channels in the decoded audio. † |
| `sampleRateOut` | `@uint` | Receives the audio sample rate in hertz. † |
| `totalFrameCountOut` | `@drwav_uint64` | Receives the number of PCM frames in the returned decoded-audio buffer. † |
| `pAllocationCallbacks` | `const: @drwav_allocation_callbacks` | Prepared WAV codec allocation callback configuration supplied to this operation. † |

**LMX result type:** `@float`.

```c
DRWAV_API float * drwav_open_file_and_read_pcm_frames_f32_w ( const wchar_t * filename , unsigned int * channelsOut , unsigned int * sampleRateOut , drwav_uint64 * totalFrameCountOut , const drwav_allocation_callbacks * pAllocationCallbacks )
```

**Native result:** `float *`.

**Call shape [`drwav_open_file_and_read_pcm_frames_f32_w`](../audio.lm2#L3312):**

```lm2
audio\dr_wav\drwav_open_file_and_read_pcm_frames_f32_w(input_filename input_channelsOut input_sampleRateOut input_totalFrameCountOut input_pAllocationCallbacks)
```

**Implementation in header:** [dr_wav.h:8461](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-8461) · [LMX adapter: audio.lm2:3298](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3298)

Source: [dr_wav.h:1314](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1314) · [LMX adapter: audio.lm2:3298](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3298)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1314 (dr_wav: drwav_open_file_and_read_pcm_frames_f32_w)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1314) · [LMX adapter: audio.lm2:3298](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3298)


<a id="method-capi_74821280f041fba7"></a>
## `drwav_open_file_and_read_pcm_frames_s16`

Opens and decodes an entire wav file in a single operation.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `filename` | `const: @char` | Filesystem path of the file or directory accessed by the operation. † |
| `channelsOut` | `@uint` | Receives the number of channels in the decoded audio. † |
| `sampleRateOut` | `@uint` | Receives the audio sample rate in hertz. † |
| `totalFrameCountOut` | `@drwav_uint64` | Receives the number of PCM frames in the returned decoded-audio buffer. † |
| `pAllocationCallbacks` | `const: @drwav_allocation_callbacks` | Prepared WAV codec allocation callback configuration supplied to this operation. † |

**LMX result type:** `@drwav_int16`.

```c
DRWAV_API drwav_int16 * drwav_open_file_and_read_pcm_frames_s16 ( const char * filename , unsigned int * channelsOut , unsigned int * sampleRateOut , drwav_uint64 * totalFrameCountOut , const drwav_allocation_callbacks * pAllocationCallbacks )
```

**Native result:** `drwav_int16 *`.

**Call shape [`drwav_open_file_and_read_pcm_frames_s16`](../audio.lm2#L3177):**

```lm2
audio\dr_wav\drwav_open_file_and_read_pcm_frames_s16(input_filename input_channelsOut input_sampleRateOut input_totalFrameCountOut input_pAllocationCallbacks)
```

<details>
<summary>Details from the library documentation</summary>

The return value is a heap-allocated buffer containing the audio data. Use drwav_free() to free the buffer.

</details>

**Implementation in header:** [dr_wav.h:8375](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-8375) · [LMX adapter: audio.lm2:3162](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3162)

Source: [dr_wav.h:1305](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1305) · [LMX adapter: audio.lm2:3162](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3162) · [dr_wav.h:1310](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1310) · [LMX adapter: audio.lm2:3162](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3162)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1310 (dr_wav: drwav_open_file_and_read_pcm_frames_s16)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1310) · [LMX adapter: audio.lm2:3162](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3162)


<a id="method-capi_c1af2b5ae0c356ca"></a>
## `drwav_open_file_and_read_pcm_frames_s16_w`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `filename` | `const: @wchar_t` | Filesystem path of the audio file, supplied as a wide-character string. † |
| `channelsOut` | `@uint` | Receives the number of channels in the decoded audio. † |
| `sampleRateOut` | `@uint` | Receives the audio sample rate in hertz. † |
| `totalFrameCountOut` | `@drwav_uint64` | Receives the number of PCM frames in the returned decoded-audio buffer. † |
| `pAllocationCallbacks` | `const: @drwav_allocation_callbacks` | Prepared WAV codec allocation callback configuration supplied to this operation. † |

**LMX result type:** `@drwav_int16`.

```c
DRWAV_API drwav_int16 * drwav_open_file_and_read_pcm_frames_s16_w ( const wchar_t * filename , unsigned int * channelsOut , unsigned int * sampleRateOut , drwav_uint64 * totalFrameCountOut , const drwav_allocation_callbacks * pAllocationCallbacks )
```

**Native result:** `drwav_int16 *`.

**Call shape [`drwav_open_file_and_read_pcm_frames_s16_w`](../audio.lm2#L3294):**

```lm2
audio\dr_wav\drwav_open_file_and_read_pcm_frames_s16_w(input_filename input_channelsOut input_sampleRateOut input_totalFrameCountOut input_pAllocationCallbacks)
```

**Implementation in header:** [dr_wav.h:8440](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-8440) · [LMX adapter: audio.lm2:3280](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3280)

Source: [dr_wav.h:1313](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1313) · [LMX adapter: audio.lm2:3280](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3280)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1313 (dr_wav: drwav_open_file_and_read_pcm_frames_s16_w)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1313) · [LMX adapter: audio.lm2:3280](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3280)


<a id="method-capi_6052c3db8740cc7b"></a>
## `drwav_open_file_and_read_pcm_frames_s32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `filename` | `const: @char` | Filesystem path of the file or directory accessed by the operation. † |
| `channelsOut` | `@uint` | Receives the number of channels in the decoded audio. † |
| `sampleRateOut` | `@uint` | Receives the audio sample rate in hertz. † |
| `totalFrameCountOut` | `@drwav_uint64` | Receives the number of PCM frames in the returned decoded-audio buffer. † |
| `pAllocationCallbacks` | `const: @drwav_allocation_callbacks` | Prepared WAV codec allocation callback configuration supplied to this operation. † |

**LMX result type:** `@drwav_int32`.

```c
DRWAV_API drwav_int32 * drwav_open_file_and_read_pcm_frames_s32 ( const char * filename , unsigned int * channelsOut , unsigned int * sampleRateOut , drwav_uint64 * totalFrameCountOut , const drwav_allocation_callbacks * pAllocationCallbacks )
```

**Native result:** `drwav_int32 *`.

**Call shape [`drwav_open_file_and_read_pcm_frames_s32`](../audio.lm2#L3158):**

```lm2
audio\dr_wav\drwav_open_file_and_read_pcm_frames_s32(input_filename input_channelsOut input_sampleRateOut input_totalFrameCountOut input_pAllocationCallbacks)
```

**Implementation in header:** [dr_wav.h:8417](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-8417) · [LMX adapter: audio.lm2:3144](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3144)

Source: [dr_wav.h:1312](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1312) · [LMX adapter: audio.lm2:3144](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3144)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1312 (dr_wav: drwav_open_file_and_read_pcm_frames_s32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1312) · [LMX adapter: audio.lm2:3144](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3144)


<a id="method-capi_eed503c64fe737a3"></a>
## `drwav_open_file_and_read_pcm_frames_s32_w`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `filename` | `const: @wchar_t` | Filesystem path of the audio file, supplied as a wide-character string. † |
| `channelsOut` | `@uint` | Receives the number of channels in the decoded audio. † |
| `sampleRateOut` | `@uint` | Receives the audio sample rate in hertz. † |
| `totalFrameCountOut` | `@drwav_uint64` | Receives the number of PCM frames in the returned decoded-audio buffer. † |
| `pAllocationCallbacks` | `const: @drwav_allocation_callbacks` | Prepared WAV codec allocation callback configuration supplied to this operation. † |

**LMX result type:** `@drwav_int32`.

```c
DRWAV_API drwav_int32 * drwav_open_file_and_read_pcm_frames_s32_w ( const wchar_t * filename , unsigned int * channelsOut , unsigned int * sampleRateOut , drwav_uint64 * totalFrameCountOut , const drwav_allocation_callbacks * pAllocationCallbacks )
```

**Native result:** `drwav_int32 *`.

**Call shape [`drwav_open_file_and_read_pcm_frames_s32_w`](../audio.lm2#L3276):**

```lm2
audio\dr_wav\drwav_open_file_and_read_pcm_frames_s32_w(input_filename input_channelsOut input_sampleRateOut input_totalFrameCountOut input_pAllocationCallbacks)
```

**Implementation in header:** [dr_wav.h:8482](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-8482) · [LMX adapter: audio.lm2:3262](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3262)

Source: [dr_wav.h:1315](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1315) · [LMX adapter: audio.lm2:3262](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3262)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1315 (dr_wav: drwav_open_file_and_read_pcm_frames_s32_w)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1315) · [LMX adapter: audio.lm2:3262](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3262)


<a id="method-capi_0c84cea94cae767c"></a>
## `drwav_open_memory_and_read_pcm_frames_f32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `const: @` | Memory buffer containing the encoded WAV/audio-container file to open and decode. † |
| `dataSize` | `size_t` | Length or extent of the data referenced by `data`. † |
| `channelsOut` | `@uint` | Receives the number of channels in the decoded audio. † |
| `sampleRateOut` | `@uint` | Receives the audio sample rate in hertz. † |
| `totalFrameCountOut` | `@drwav_uint64` | Receives the number of PCM frames in the returned decoded-audio buffer. † |
| `pAllocationCallbacks` | `const: @drwav_allocation_callbacks` | Prepared WAV codec allocation callback configuration supplied to this operation. † |

**LMX result type:** `@float`.

```c
DRWAV_API float * drwav_open_memory_and_read_pcm_frames_f32 ( const void * data , size_t dataSize , unsigned int * channelsOut , unsigned int * sampleRateOut , drwav_uint64 * totalFrameCountOut , const drwav_allocation_callbacks * pAllocationCallbacks )
```

**Native result:** `float *`.

**Call shape [`drwav_open_memory_and_read_pcm_frames_f32`](../audio.lm2#L3237):**

```lm2
audio\dr_wav\drwav_open_memory_and_read_pcm_frames_f32(input_data input_dataSize input_channelsOut input_sampleRateOut input_totalFrameCountOut input_pAllocationCallbacks)
```

**Implementation in header:** [dr_wav.h:8526](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-8526) · [LMX adapter: audio.lm2:3221](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3221)

Source: [dr_wav.h:1323](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1323) · [LMX adapter: audio.lm2:3221](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3221)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1323 (dr_wav: drwav_open_memory_and_read_pcm_frames_f32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1323) · [LMX adapter: audio.lm2:3221](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3221)


<a id="method-capi_117d7d0a27773e19"></a>
## `drwav_open_memory_and_read_pcm_frames_s16`

Opens and decodes an entire wav file from a block of memory in a single operation.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `const: @` | Memory buffer containing the encoded WAV/audio-container file to open and decode. † |
| `dataSize` | `size_t` | Length or extent of the data referenced by `data`. † |
| `channelsOut` | `@uint` | Receives the number of channels in the decoded audio. † |
| `sampleRateOut` | `@uint` | Receives the audio sample rate in hertz. † |
| `totalFrameCountOut` | `@drwav_uint64` | Receives the number of PCM frames in the returned decoded-audio buffer. † |
| `pAllocationCallbacks` | `const: @drwav_allocation_callbacks` | Prepared WAV codec allocation callback configuration supplied to this operation. † |

**LMX result type:** `@drwav_int16`.

```c
DRWAV_API drwav_int16 * drwav_open_memory_and_read_pcm_frames_s16 ( const void * data , size_t dataSize , unsigned int * channelsOut , unsigned int * sampleRateOut , drwav_uint64 * totalFrameCountOut , const drwav_allocation_callbacks * pAllocationCallbacks )
```

**Native result:** `drwav_int16 *`.

**Call shape [`drwav_open_memory_and_read_pcm_frames_s16`](../audio.lm2#L3217):**

```lm2
audio\dr_wav\drwav_open_memory_and_read_pcm_frames_s16(input_data input_dataSize input_channelsOut input_sampleRateOut input_totalFrameCountOut input_pAllocationCallbacks)
```

<details>
<summary>Details from the library documentation</summary>

The return value is a heap-allocated buffer containing the audio data. Use drwav_free() to free the buffer.

</details>

**Implementation in header:** [dr_wav.h:8505](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-8505) · [LMX adapter: audio.lm2:3200](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3200)

Source: [dr_wav.h:1317](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1317) · [LMX adapter: audio.lm2:3200](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3200) · [dr_wav.h:1322](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1322) · [LMX adapter: audio.lm2:3200](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3200)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1322 (dr_wav: drwav_open_memory_and_read_pcm_frames_s16)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1322) · [LMX adapter: audio.lm2:3200](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3200)


<a id="method-capi_913fb1d9b85f4ca0"></a>
## `drwav_open_memory_and_read_pcm_frames_s32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `const: @` | Memory buffer containing the encoded WAV/audio-container file to open and decode. † |
| `dataSize` | `size_t` | Length or extent of the data referenced by `data`. † |
| `channelsOut` | `@uint` | Receives the number of channels in the decoded audio. † |
| `sampleRateOut` | `@uint` | Receives the audio sample rate in hertz. † |
| `totalFrameCountOut` | `@drwav_uint64` | Receives the number of PCM frames in the returned decoded-audio buffer. † |
| `pAllocationCallbacks` | `const: @drwav_allocation_callbacks` | Prepared WAV codec allocation callback configuration supplied to this operation. † |

**LMX result type:** `@drwav_int32`.

```c
DRWAV_API drwav_int32 * drwav_open_memory_and_read_pcm_frames_s32 ( const void * data , size_t dataSize , unsigned int * channelsOut , unsigned int * sampleRateOut , drwav_uint64 * totalFrameCountOut , const drwav_allocation_callbacks * pAllocationCallbacks )
```

**Native result:** `drwav_int32 *`.

**Call shape [`drwav_open_memory_and_read_pcm_frames_s32`](../audio.lm2#L3257):**

```lm2
audio\dr_wav\drwav_open_memory_and_read_pcm_frames_s32(input_data input_dataSize input_channelsOut input_sampleRateOut input_totalFrameCountOut input_pAllocationCallbacks)
```

**Implementation in header:** [dr_wav.h:8547](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-8547) · [LMX adapter: audio.lm2:3241](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3241)

Source: [dr_wav.h:1324](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1324) · [LMX adapter: audio.lm2:3241](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3241)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1324 (dr_wav: drwav_open_memory_and_read_pcm_frames_s32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1324) · [LMX adapter: audio.lm2:3241](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3241)


<a id="method-capi_3a67d69966095e3f"></a>
## `drwav_read_pcm_frames`

Reads up to the specified number of PCM frames from the WAV file.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pWav` | `@drwav` | WAV audio-file decoder or writer state. † |
| `framesToRead` | `drwav_uint64` | Maximum number of PCM frames to read; a frame contains one sample per audio channel. † |
| `pBufferOut` | `@` | Buffer receiving the read PCM frames in the sample format and byte order selected by this read operation. † |

**LMX result type:** `drwav_uint64`.

```c
DRWAV_API drwav_uint64 drwav_read_pcm_frames ( drwav * pWav , drwav_uint64 framesToRead , void * pBufferOut )
```

**Native result:** `drwav_uint64`.

**Call shape [`drwav_read_pcm_frames`](../audio.lm2#L3881):**

```lm2
audio\dr_wav\drwav_read_pcm_frames(input_pWav input_framesToRead input_pBufferOut)
```

<details>
<summary>Details from the library documentation</summary>

The output data will be in the file's internal format, converted to native-endian byte order. Use
drwav_read_pcm_frames_s16/f32/s32() to read data in a specific format.

If the return value is less than <framesToRead> it means the end of the file has been reached or
you have requested more PCM frames than can possibly fit in the output buffer.

This function will only work when sample data is of a fixed size and uncompressed. If you are
using a compressed format consider using drwav_read_raw() or drwav_read_pcm_frames_s16/s32/f32().

pBufferOut can be NULL in which case a seek will be performed.

</details>

**Implementation in header:** [dr_wav.h:6067](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-6067) · [LMX adapter: audio.lm2:3869](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3869)

Source: [dr_wav.h:1072](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1072) · [LMX adapter: audio.lm2:3869](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3869) · [dr_wav.h:1086](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1086) · [LMX adapter: audio.lm2:3869](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3869)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1086 (dr_wav: drwav_read_pcm_frames)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1086) · [LMX adapter: audio.lm2:3869](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3869)


<a id="method-capi_ddb265b12d242270"></a>
## `drwav_read_pcm_frames_be`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pWav` | `@drwav` | WAV audio-file decoder or writer state. † |
| `framesToRead` | `drwav_uint64` | Maximum number of PCM frames to read; a frame contains one sample per audio channel. † |
| `pBufferOut` | `@` | Buffer receiving the read PCM frames in the sample format and byte order selected by this read operation. † |

**LMX result type:** `drwav_uint64`.

```c
DRWAV_API drwav_uint64 drwav_read_pcm_frames_be ( drwav * pWav , drwav_uint64 framesToRead , void * pBufferOut )
```

**Native result:** `drwav_uint64`.

**Call shape [`drwav_read_pcm_frames_be`](../audio.lm2#L3890):**

```lm2
audio\dr_wav\drwav_read_pcm_frames_be(input_pWav input_framesToRead input_pBufferOut)
```

**Implementation in header:** [dr_wav.h:6051](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-6051) · [LMX adapter: audio.lm2:3869](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3869)

Source: [dr_wav.h:1088](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1088) · [LMX adapter: audio.lm2:3869](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3869)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1088 (dr_wav: drwav_read_pcm_frames_be)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1088) · [LMX adapter: audio.lm2:3869](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3869)


<a id="method-capi_22fbebefbef5e9eb"></a>
## `drwav_read_pcm_frames_f32`

Reads a chunk of audio data and converts it to IEEE 32-bit floating point samples.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pWav` | `@drwav` | WAV audio-file decoder or writer state. † |
| `framesToRead` | `drwav_uint64` | Maximum number of PCM frames to read; a frame contains one sample per audio channel. † |
| `pBufferOut` | `@float` | Buffer receiving the read PCM frames in the sample format and byte order selected by this read operation. † |

**LMX result type:** `drwav_uint64`.

```c
DRWAV_API drwav_uint64 drwav_read_pcm_frames_f32 ( drwav * pWav , drwav_uint64 framesToRead , float * pBufferOut )
```

**Native result:** `drwav_uint64`.

**Call shape [`drwav_read_pcm_frames_f32`](../audio.lm2#L3986):**

```lm2
audio\dr_wav\drwav_read_pcm_frames_f32(input_pWav input_framesToRead input_pBufferOut)
```

<details>
<summary>Details from the library documentation</summary>

pBufferOut can be NULL in which case a seek will be performed.

Returns the number of PCM frames actually read.

If the return value is less than <framesToRead> it means the end of the file has been reached.

</details>

**Implementation in header:** [dr_wav.h:7566](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-7566) · [LMX adapter: audio.lm2:3974](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3974)

Source: [dr_wav.h:1165](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1165) · [LMX adapter: audio.lm2:3974](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3974) · [dr_wav.h:1174](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1174) · [LMX adapter: audio.lm2:3974](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3974)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1174 (dr_wav: drwav_read_pcm_frames_f32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1174) · [LMX adapter: audio.lm2:3974](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3974)


<a id="method-capi_12f5ed0e72f48cf0"></a>
## `drwav_read_pcm_frames_f32be`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pWav` | `@drwav` | WAV audio-file decoder or writer state. † |
| `framesToRead` | `drwav_uint64` | Maximum number of PCM frames to read; a frame contains one sample per audio channel. † |
| `pBufferOut` | `@float` | Buffer receiving the read PCM frames in the sample format and byte order selected by this read operation. † |

**LMX result type:** `drwav_uint64`.

```c
DRWAV_API drwav_uint64 drwav_read_pcm_frames_f32be ( drwav * pWav , drwav_uint64 framesToRead , float * pBufferOut )
```

**Native result:** `drwav_uint64`.

**Call shape [`drwav_read_pcm_frames_f32be`](../audio.lm2#L3995):**

```lm2
audio\dr_wav\drwav_read_pcm_frames_f32be(input_pWav input_framesToRead input_pBufferOut)
```

**Implementation in header:** [dr_wav.h:7614](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-7614) · [LMX adapter: audio.lm2:3974](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3974)

Source: [dr_wav.h:1176](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1176) · [LMX adapter: audio.lm2:3974](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3974)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1176 (dr_wav: drwav_read_pcm_frames_f32be)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1176) · [LMX adapter: audio.lm2:3974](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3974)


<a id="method-capi_90046c70917c294d"></a>
## `drwav_read_pcm_frames_f32le`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pWav` | `@drwav` | WAV audio-file decoder or writer state. † |
| `framesToRead` | `drwav_uint64` | Maximum number of PCM frames to read; a frame contains one sample per audio channel. † |
| `pBufferOut` | `@float` | Buffer receiving the read PCM frames in the sample format and byte order selected by this read operation. † |

**LMX result type:** `drwav_uint64`.

```c
DRWAV_API drwav_uint64 drwav_read_pcm_frames_f32le ( drwav * pWav , drwav_uint64 framesToRead , float * pBufferOut )
```

**Native result:** `drwav_uint64`.

**Call shape [`drwav_read_pcm_frames_f32le`](../audio.lm2#L4004):**

```lm2
audio\dr_wav\drwav_read_pcm_frames_f32le(input_pWav input_framesToRead input_pBufferOut)
```

**Implementation in header:** [dr_wav.h:7604](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-7604) · [LMX adapter: audio.lm2:3974](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3974)

Source: [dr_wav.h:1175](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1175) · [LMX adapter: audio.lm2:3974](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3974)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1175 (dr_wav: drwav_read_pcm_frames_f32le)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1175) · [LMX adapter: audio.lm2:3974](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3974)


<a id="method-capi_85c25c75e85248bb"></a>
## `drwav_read_pcm_frames_le`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pWav` | `@drwav` | WAV audio-file decoder or writer state. † |
| `framesToRead` | `drwav_uint64` | Maximum number of PCM frames to read; a frame contains one sample per audio channel. † |
| `pBufferOut` | `@` | Buffer receiving the read PCM frames in the sample format and byte order selected by this read operation. † |

**LMX result type:** `drwav_uint64`.

```c
DRWAV_API drwav_uint64 drwav_read_pcm_frames_le ( drwav * pWav , drwav_uint64 framesToRead , void * pBufferOut )
```

**Native result:** `drwav_uint64`.

**Call shape [`drwav_read_pcm_frames_le`](../audio.lm2#L3899):**

```lm2
audio\dr_wav\drwav_read_pcm_frames_le(input_pWav input_framesToRead input_pBufferOut)
```

**Implementation in header:** [dr_wav.h:6009](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-6009) · [LMX adapter: audio.lm2:3869](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3869)

Source: [dr_wav.h:1087](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1087) · [LMX adapter: audio.lm2:3869](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3869)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1087 (dr_wav: drwav_read_pcm_frames_le)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1087) · [LMX adapter: audio.lm2:3869](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3869)


<a id="method-capi_320367d21209cd34"></a>
## `drwav_read_pcm_frames_s16`

Reads a chunk of audio data and converts it to signed 16-bit PCM samples.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pWav` | `@drwav` | WAV audio-file decoder or writer state. † |
| `framesToRead` | `drwav_uint64` | Maximum number of PCM frames to read; a frame contains one sample per audio channel. † |
| `pBufferOut` | `@drwav_int16` | Buffer receiving the read PCM frames in the sample format and byte order selected by this read operation. † |

**LMX result type:** `drwav_uint64`.

```c
DRWAV_API drwav_uint64 drwav_read_pcm_frames_s16 ( drwav * pWav , drwav_uint64 framesToRead , drwav_int16 * pBufferOut )
```

**Native result:** `drwav_uint64`.

**Call shape [`drwav_read_pcm_frames_s16`](../audio.lm2#L3916):**

```lm2
audio\dr_wav\drwav_read_pcm_frames_s16(input_pWav input_framesToRead input_pBufferOut)
```

<details>
<summary>Details from the library documentation</summary>

pBufferOut can be NULL in which case a seek will be performed.

Returns the number of PCM frames actually read.

If the return value is less than <framesToRead> it means the end of the file has been reached.

</details>

**Implementation in header:** [dr_wav.h:7121](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-7121) · [LMX adapter: audio.lm2:3904](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3904)

Source: [dr_wav.h:1130](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1130) · [LMX adapter: audio.lm2:3904](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3904) · [dr_wav.h:1139](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1139) · [LMX adapter: audio.lm2:3904](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3904)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1139 (dr_wav: drwav_read_pcm_frames_s16)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1139) · [LMX adapter: audio.lm2:3904](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3904)


<a id="method-capi_eea3e89123a29b8f"></a>
## `drwav_read_pcm_frames_s16be`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pWav` | `@drwav` | WAV audio-file decoder or writer state. † |
| `framesToRead` | `drwav_uint64` | Maximum number of PCM frames to read; a frame contains one sample per audio channel. † |
| `pBufferOut` | `@drwav_int16` | Buffer receiving the read PCM frames in the sample format and byte order selected by this read operation. † |

**LMX result type:** `drwav_uint64`.

```c
DRWAV_API drwav_uint64 drwav_read_pcm_frames_s16be ( drwav * pWav , drwav_uint64 framesToRead , drwav_int16 * pBufferOut )
```

**Native result:** `drwav_uint64`.

**Call shape [`drwav_read_pcm_frames_s16be`](../audio.lm2#L3925):**

```lm2
audio\dr_wav\drwav_read_pcm_frames_s16be(input_pWav input_framesToRead input_pBufferOut)
```

**Implementation in header:** [dr_wav.h:7173](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-7173) · [LMX adapter: audio.lm2:3904](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3904)

Source: [dr_wav.h:1141](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1141) · [LMX adapter: audio.lm2:3904](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3904)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1141 (dr_wav: drwav_read_pcm_frames_s16be)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1141) · [LMX adapter: audio.lm2:3904](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3904)


<a id="method-capi_6fd5eea3255302be"></a>
## `drwav_read_pcm_frames_s16le`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pWav` | `@drwav` | WAV audio-file decoder or writer state. † |
| `framesToRead` | `drwav_uint64` | Maximum number of PCM frames to read; a frame contains one sample per audio channel. † |
| `pBufferOut` | `@drwav_int16` | Buffer receiving the read PCM frames in the sample format and byte order selected by this read operation. † |

**LMX result type:** `drwav_uint64`.

```c
DRWAV_API drwav_uint64 drwav_read_pcm_frames_s16le ( drwav * pWav , drwav_uint64 framesToRead , drwav_int16 * pBufferOut )
```

**Native result:** `drwav_uint64`.

**Call shape [`drwav_read_pcm_frames_s16le`](../audio.lm2#L3934):**

```lm2
audio\dr_wav\drwav_read_pcm_frames_s16le(input_pWav input_framesToRead input_pBufferOut)
```

**Implementation in header:** [dr_wav.h:7163](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-7163) · [LMX adapter: audio.lm2:3904](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3904)

Source: [dr_wav.h:1140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1140) · [LMX adapter: audio.lm2:3904](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3904)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1140 (dr_wav: drwav_read_pcm_frames_s16le)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1140) · [LMX adapter: audio.lm2:3904](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3904)


<a id="method-capi_9752ad971985c899"></a>
## `drwav_read_pcm_frames_s32`

Reads a chunk of audio data and converts it to signed 32-bit PCM samples.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pWav` | `@drwav` | WAV audio-file decoder or writer state. † |
| `framesToRead` | `drwav_uint64` | Maximum number of PCM frames to read; a frame contains one sample per audio channel. † |
| `pBufferOut` | `@drwav_int32` | Buffer receiving the read PCM frames in the sample format and byte order selected by this read operation. † |

**LMX result type:** `drwav_uint64`.

```c
DRWAV_API drwav_uint64 drwav_read_pcm_frames_s32 ( drwav * pWav , drwav_uint64 framesToRead , drwav_int32 * pBufferOut )
```

**Native result:** `drwav_uint64`.

**Call shape [`drwav_read_pcm_frames_s32`](../audio.lm2#L3951):**

```lm2
audio\dr_wav\drwav_read_pcm_frames_s32(input_pWav input_framesToRead input_pBufferOut)
```

<details>
<summary>Details from the library documentation</summary>

pBufferOut can be NULL in which case a seek will be performed.

Returns the number of PCM frames actually read.

If the return value is less than <framesToRead> it means the end of the file has been reached.

</details>

**Implementation in header:** [dr_wav.h:8005](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-8005) · [LMX adapter: audio.lm2:3939](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3939)

Source: [dr_wav.h:1200](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1200) · [LMX adapter: audio.lm2:3939](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3939) · [dr_wav.h:1209](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1209) · [LMX adapter: audio.lm2:3939](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3939)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1209 (dr_wav: drwav_read_pcm_frames_s32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1209) · [LMX adapter: audio.lm2:3939](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3939)


<a id="method-capi_db39b5f2ce2827fb"></a>
## `drwav_read_pcm_frames_s32be`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pWav` | `@drwav` | WAV audio-file decoder or writer state. † |
| `framesToRead` | `drwav_uint64` | Maximum number of PCM frames to read; a frame contains one sample per audio channel. † |
| `pBufferOut` | `@drwav_int32` | Buffer receiving the read PCM frames in the sample format and byte order selected by this read operation. † |

**LMX result type:** `drwav_uint64`.

```c
DRWAV_API drwav_uint64 drwav_read_pcm_frames_s32be ( drwav * pWav , drwav_uint64 framesToRead , drwav_int32 * pBufferOut )
```

**Native result:** `drwav_uint64`.

**Call shape [`drwav_read_pcm_frames_s32be`](../audio.lm2#L3960):**

```lm2
audio\dr_wav\drwav_read_pcm_frames_s32be(input_pWav input_framesToRead input_pBufferOut)
```

**Implementation in header:** [dr_wav.h:8053](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-8053) · [LMX adapter: audio.lm2:3939](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3939)

Source: [dr_wav.h:1211](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1211) · [LMX adapter: audio.lm2:3939](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3939)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1211 (dr_wav: drwav_read_pcm_frames_s32be)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1211) · [LMX adapter: audio.lm2:3939](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3939)


<a id="method-capi_6fe3860e12a2027f"></a>
## `drwav_read_pcm_frames_s32le`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pWav` | `@drwav` | WAV audio-file decoder or writer state. † |
| `framesToRead` | `drwav_uint64` | Maximum number of PCM frames to read; a frame contains one sample per audio channel. † |
| `pBufferOut` | `@drwav_int32` | Buffer receiving the read PCM frames in the sample format and byte order selected by this read operation. † |

**LMX result type:** `drwav_uint64`.

```c
DRWAV_API drwav_uint64 drwav_read_pcm_frames_s32le ( drwav * pWav , drwav_uint64 framesToRead , drwav_int32 * pBufferOut )
```

**Native result:** `drwav_uint64`.

**Call shape [`drwav_read_pcm_frames_s32le`](../audio.lm2#L3969):**

```lm2
audio\dr_wav\drwav_read_pcm_frames_s32le(input_pWav input_framesToRead input_pBufferOut)
```

**Implementation in header:** [dr_wav.h:8043](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-8043) · [LMX adapter: audio.lm2:3939](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3939)

Source: [dr_wav.h:1210](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1210) · [LMX adapter: audio.lm2:3939](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3939)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1210 (dr_wav: drwav_read_pcm_frames_s32le)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1210) · [LMX adapter: audio.lm2:3939](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3939)


<a id="method-capi_9fc407beecafe0c6"></a>
## `drwav_read_raw`

Reads raw audio data.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pWav` | `@drwav` | WAV audio-file decoder or writer state. † |
| `bytesToRead` | `size_t` | Maximum number of bytes of raw, internally encoded audio data to read. † |
| `pBufferOut` | `@` | Buffer receiving raw audio bytes; a null buffer advances the stream without copying the bytes. † |

**LMX result type:** `size_t`.

```c
DRWAV_API size_t drwav_read_raw ( drwav * pWav , size_t bytesToRead , void * pBufferOut )
```

**Native result:** `size_t`.

**Call shape [`drwav_read_raw`](../audio.lm2#L4393):**

```lm2
audio\dr_wav\drwav_read_raw(input_pWav input_bytesToRead input_pBufferOut)
```

<details>
<summary>Details from the library documentation</summary>

This is the lowest level function for reading audio data. It simply reads the given number of
bytes of the raw internal sample data.

Consider using drwav_read_pcm_frames_s16(), drwav_read_pcm_frames_s32() or drwav_read_pcm_frames_f32() for
reading sample data in a consistent format.

pBufferOut can be NULL in which case a seek will be performed.

Returns the number of bytes actually read.

</details>

**Implementation in header:** [dr_wav.h:5943](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-5943) · [LMX adapter: audio.lm2:4382](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4382)

Source: [dr_wav.h:1057](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1057) · [LMX adapter: audio.lm2:4382](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4382) · [dr_wav.h:1070](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1070) · [LMX adapter: audio.lm2:4382](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4382) · [dr_wav.h:1066](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1066) · [LMX adapter: audio.lm2:4382](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4382)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1070 (dr_wav: drwav_read_raw)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1070) · [LMX adapter: audio.lm2:4382](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4382)


<a id="method-capi_ce6ed1c6f5da1a71"></a>
## `drwav_s16_to_f32`

Low-level function for converting signed 16-bit PCM samples to IEEE 32-bit floating point samples.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pOut` | `@float` | Destination array receiving the converted 32-bit floating-point samples. † |
| `pIn` | `const: @drwav_int16` | Input array of signed 16-bit PCM samples to convert. † |
| `sampleCount` | `size_t` | Number of individual samples to convert; this count is not a multichannel frame count. † |

```c
DRWAV_API void drwav_s16_to_f32 ( float * pOut , const drwav_int16 * pIn , size_t sampleCount )
```

**Native result:** `void`.

**Call shape [`drwav_s16_to_f32`](../audio.lm2#L4421):**

```lm2
audio\dr_wav\drwav_s16_to_f32(input_pOut input_pIn input_sampleCount)
```

**Implementation in header:** [dr_wav.h:7638](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-7638) · [LMX adapter: audio.lm2:4412](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4412)

Source: [dr_wav.h:1181](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1181) · [LMX adapter: audio.lm2:4412](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4412) · [dr_wav.h:1182](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1182) · [LMX adapter: audio.lm2:4412](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4412)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1182 (dr_wav: drwav_s16_to_f32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1182) · [LMX adapter: audio.lm2:4412](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4412)


<a id="method-capi_ff26cbd7a1b69c77"></a>
## `drwav_s16_to_s32`

Low-level function for converting signed 16-bit PCM samples to signed 32-bit PCM samples.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pOut` | `@drwav_int32` | Destination array receiving the converted signed 32-bit PCM samples. † |
| `pIn` | `const: @drwav_int16` | Input array of signed 16-bit PCM samples to convert. † |
| `sampleCount` | `size_t` | Number of individual samples to convert; this count is not a multichannel frame count. † |

```c
DRWAV_API void drwav_s16_to_s32 ( drwav_int32 * pOut , const drwav_int16 * pIn , size_t sampleCount )
```

**Native result:** `void`.

**Call shape [`drwav_s16_to_s32`](../audio.lm2#L4127):**

```lm2
audio\dr_wav\drwav_s16_to_s32(input_pOut input_pIn input_sampleCount)
```

**Implementation in header:** [dr_wav.h:8077](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-8077) · [LMX adapter: audio.lm2:4118](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4118)

Source: [dr_wav.h:1216](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1216) · [LMX adapter: audio.lm2:4118](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4118) · [dr_wav.h:1217](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1217) · [LMX adapter: audio.lm2:4118](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4118)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1217 (dr_wav: drwav_s16_to_s32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1217) · [LMX adapter: audio.lm2:4118](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4118)


<a id="method-capi_d58252c9ef3ae40e"></a>
## `drwav_s24_to_f32`

Low-level function for converting packed signed 24-bit PCM samples in native byte order to IEEE 32-bit floating point samples.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pOut` | `@float` | Destination array receiving the converted 32-bit floating-point samples. † |
| `pIn` | `const: @drwav_uint8` | Input array of packed signed 24-bit PCM samples to convert. † |
| `sampleCount` | `size_t` | Number of individual samples to convert; this count is not a multichannel frame count. † |

```c
DRWAV_API void drwav_s24_to_f32 ( float * pOut , const drwav_uint8 * pIn , size_t sampleCount )
```

**Native result:** `void`.

**Call shape [`drwav_s24_to_f32`](../audio.lm2#L4466):**

```lm2
audio\dr_wav\drwav_s24_to_f32(input_pOut input_pIn input_sampleCount)
```

**Implementation in header:** [dr_wav.h:7651](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-7651) · [LMX adapter: audio.lm2:4440](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4440)

Source: [dr_wav.h:1184](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1184) · [LMX adapter: audio.lm2:4440](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4440) · [dr_wav.h:1185](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1185) · [LMX adapter: audio.lm2:4440](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4440)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1185 (dr_wav: drwav_s24_to_f32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1185) · [LMX adapter: audio.lm2:4440](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4440)


<a id="method-capi_9ad4e033e44ef42a"></a>
## `drwav_s24_to_s16`

Low-level function for converting packed signed 24-bit PCM samples in native byte order to signed 16-bit PCM samples.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pOut` | `@drwav_int16` | Destination array receiving the converted signed 16-bit PCM samples. † |
| `pIn` | `const: @drwav_uint8` | Input array of packed signed 24-bit PCM samples to convert. † |
| `sampleCount` | `size_t` | Number of individual samples to convert; this count is not a multichannel frame count. † |

```c
DRWAV_API void drwav_s24_to_s16 ( drwav_int16 * pOut , const drwav_uint8 * pIn , size_t sampleCount )
```

**Native result:** `void`.

**Call shape [`drwav_s24_to_s16`](../audio.lm2#L4077):**

```lm2
audio\dr_wav\drwav_s24_to_s16(input_pOut input_pIn input_sampleCount)
```

**Implementation in header:** [dr_wav.h:7205](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-7205) · [LMX adapter: audio.lm2:4051](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4051)

Source: [dr_wav.h:1146](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1146) · [LMX adapter: audio.lm2:4051](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4051) · [dr_wav.h:1147](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1147) · [LMX adapter: audio.lm2:4051](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4051)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1147 (dr_wav: drwav_s24_to_s16)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1147) · [LMX adapter: audio.lm2:4051](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4051)


<a id="method-capi_bd1512e94bf85461"></a>
## `drwav_s24_to_s32`

Low-level function for converting packed signed 24-bit PCM samples in native byte order to signed 32-bit PCM samples.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pOut` | `@drwav_int32` | Destination array receiving the converted signed 32-bit PCM samples. † |
| `pIn` | `const: @drwav_uint8` | Input array of packed signed 24-bit PCM samples to convert. † |
| `sampleCount` | `size_t` | Number of individual samples to convert; this count is not a multichannel frame count. † |

```c
DRWAV_API void drwav_s24_to_s32 ( drwav_int32 * pOut , const drwav_uint8 * pIn , size_t sampleCount )
```

**Native result:** `void`.

**Call shape [`drwav_s24_to_s32`](../audio.lm2#L4158):**

```lm2
audio\dr_wav\drwav_s24_to_s32(input_pOut input_pIn input_sampleCount)
```

**Implementation in header:** [dr_wav.h:8090](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-8090) · [LMX adapter: audio.lm2:4132](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4132)

Source: [dr_wav.h:1219](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1219) · [LMX adapter: audio.lm2:4132](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4132) · [dr_wav.h:1220](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1220) · [LMX adapter: audio.lm2:4132](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4132)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1220 (dr_wav: drwav_s24_to_s32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1220) · [LMX adapter: audio.lm2:4132](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4132)


<a id="method-capi_5455c8aeab8280ee"></a>
## `drwav_s32_to_f32`

Low-level function for converting signed 32-bit PCM samples to IEEE 32-bit floating point samples.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pOut` | `@float` | Destination array receiving the converted 32-bit floating-point samples. † |
| `pIn` | `const: @drwav_int32` | Input array of signed 32-bit PCM samples to convert. † |
| `sampleCount` | `size_t` | Number of individual samples to convert; this count is not a multichannel frame count. † |

```c
DRWAV_API void drwav_s32_to_f32 ( float * pOut , const drwav_int32 * pIn , size_t sampleCount )
```

**Native result:** `void`.

**Call shape [`drwav_s32_to_f32`](../audio.lm2#L4435):**

```lm2
audio\dr_wav\drwav_s32_to_f32(input_pOut input_pIn input_sampleCount)
```

**Implementation in header:** [dr_wav.h:7664](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-7664) · [LMX adapter: audio.lm2:4426](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4426)

Source: [dr_wav.h:1187](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1187) · [LMX adapter: audio.lm2:4426](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4426) · [dr_wav.h:1188](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1188) · [LMX adapter: audio.lm2:4426](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4426)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1188 (dr_wav: drwav_s32_to_f32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1188) · [LMX adapter: audio.lm2:4426](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4426)


<a id="method-capi_10f3c5c600bbb7b1"></a>
## `drwav_s32_to_s16`

Low-level function for converting signed 32-bit PCM samples to signed 16-bit PCM samples.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pOut` | `@drwav_int16` | Destination array receiving the converted signed 16-bit PCM samples. † |
| `pIn` | `const: @drwav_int32` | Input array of signed 32-bit PCM samples to convert. † |
| `sampleCount` | `size_t` | Number of individual samples to convert; this count is not a multichannel frame count. † |

```c
DRWAV_API void drwav_s32_to_s16 ( drwav_int16 * pOut , const drwav_int32 * pIn , size_t sampleCount )
```

**Native result:** `void`.

**Call shape [`drwav_s32_to_s16`](../audio.lm2#L4046):**

```lm2
audio\dr_wav\drwav_s32_to_s16(input_pOut input_pIn input_sampleCount)
```

**Implementation in header:** [dr_wav.h:7213](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-7213) · [LMX adapter: audio.lm2:4037](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4037)

Source: [dr_wav.h:1149](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1149) · [LMX adapter: audio.lm2:4037](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4037) · [dr_wav.h:1150](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1150) · [LMX adapter: audio.lm2:4037](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4037)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1150 (dr_wav: drwav_s32_to_s16)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1150) · [LMX adapter: audio.lm2:4037](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4037)


<a id="method-capi_820ca0f0465b43c5"></a>
## `drwav_seek_to_pcm_frame`

Seeks to the given PCM frame.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pWav` | `@drwav` | WAV audio-file decoder or writer state. † |
| `targetFrameIndex` | `drwav_uint64` | Index of the PCM frame to seek to, counted from the beginning of the audio stream. † |

**LMX result type:** `drwav_bool32`.

```c
DRWAV_API drwav_bool32 drwav_seek_to_pcm_frame ( drwav * pWav , drwav_uint64 targetFrameIndex )
```

**Native result:** `drwav_bool32`.

**Call shape [`drwav_seek_to_pcm_frame`](../audio.lm2#L3829):**

```lm2
audio\dr_wav\drwav_seek_to_pcm_frame(input_pWav input_targetFrameIndex)
```

<details>
<summary>Details from the library documentation</summary>

Returns true if successful; false otherwise.

</details>

**Implementation in header:** [dr_wav.h:6144](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-6144) · [LMX adapter: audio.lm2:3820](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3820)

Source: [dr_wav.h:1090](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1090) · [LMX adapter: audio.lm2:3820](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3820) · [dr_wav.h:1095](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1095) · [LMX adapter: audio.lm2:3820](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3820)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1095 (dr_wav: drwav_seek_to_pcm_frame)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1095) · [LMX adapter: audio.lm2:3820](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3820)


<a id="method-capi_4871cdaee08a9380"></a>
## `drwav_take_ownership_of_metadata`

Take ownership of the metadata objects that were allocated via one of the init_with_metadata() function calls. The init_with_metdata functions perform a single heap allocation for this metadata.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pWav` | `@drwav` | WAV audio-file decoder or writer state. † |

**LMX result type:** `@drwav_metadata`.

```c
DRWAV_API drwav_metadata * drwav_take_ownership_of_metadata ( drwav * pWav )
```

**Native result:** `drwav_metadata *`.

**Call shape [`drwav_take_ownership_of_metadata`](../audio.lm2#L4581):**

```lm2
audio\dr_wav\drwav_take_ownership_of_metadata(input_pWav)
```

<details>
<summary>Details from the library documentation</summary>

Useful if you want the data to persist beyond the lifetime of the drwav object.

You must free the data returned from this function using drwav_free().

</details>

**Implementation in header:** [dr_wav.h:4042](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-4042) · [LMX adapter: audio.lm2:4574](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4574)

Source: [dr_wav.h:1040](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1040) · [LMX adapter: audio.lm2:4574](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4574) · [dr_wav.h:1047](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1047) · [LMX adapter: audio.lm2:4574](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4574)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1047 (dr_wav: drwav_take_ownership_of_metadata)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1047) · [LMX adapter: audio.lm2:4574](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4574)


<a id="method-capi_e05e581e04562fc8"></a>
## `drwav_target_write_size_bytes`

Utility function to determine the target size of the entire data to be written (including all headers and chunks).

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pFormat` | `const: @drwav_data_format` | Output audio description: container, encoding, channel count, sample rate and bits per sample. † |
| `totalFrameCount` | `drwav_uint64` | Number of PCM frames whose encoded data and container overhead are included in the size estimate. † |
| `pMetadata` | `@drwav_metadata` | Array of additional container metadata to write or include in the target-size estimate. † |
| `metadataCount` | `drwav_uint32` | Number of metadata records in the pMetadata array. † |

**LMX result type:** `drwav_uint64`.

```c
DRWAV_API drwav_uint64 drwav_target_write_size_bytes ( const drwav_data_format * pFormat , drwav_uint64 totalFrameCount , drwav_metadata * pMetadata , drwav_uint32 metadataCount )
```

**Native result:** `drwav_uint64`.

**Call shape [`drwav_target_write_size_bytes`](../audio.lm2#L3426):**

```lm2
audio\dr_wav\drwav_target_write_size_bytes(input_pFormat input_totalFrameCount input_pMetadata input_metadataCount)
```

<a id="worked-capi_e05e581e04562fc8"></a>
**LMX example · `drwav_target_write_size_bytes`**

Collect the inputs of `drwav_target_write_size_bytes` in one method description.

```lm2
ReadDrwavTargetWriteSizeBytes:
    const: @audio\dr_wav\drwav_data_format: pFormat
    audio\dr_wav\drwav_uint64: totalFrameCount
    @audio\dr_wav\drwav_metadata: pMetadata
    audio\dr_wav\drwav_uint32: metadataCount
    return: audio\dr_wav\drwav_uint64
    run:
        return: audio\dr_wav\drwav_target_write_size_bytes(pFormat totalFrameCount pMetadata metadataCount)
```

Calling `run` yields a `drwav_uint64` value that another method of the same input type can receive.

<details>
<summary>Details from the library documentation</summary>

Returns the target size in bytes.

The metadata argument can be NULL meaning no metadata exists.

Useful if the application needs to know the size to allocate.

Only writing to the RIFF chunk and one data chunk is currently supported.

See also: drwav_init_write(), drwav_init_file_write(), drwav_init_memory_write()

</details>

**Implementation in header:** [dr_wav.h:4818](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-4818) · [LMX adapter: audio.lm2:3410](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3410)

Source: [dr_wav.h:1025](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1025) · [LMX adapter: audio.lm2:3410](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3410) · [dr_wav.h:1038](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1038) · [LMX adapter: audio.lm2:3410](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3410)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1038 (dr_wav: drwav_target_write_size_bytes)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1038) · [LMX adapter: audio.lm2:3410](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3410)


<a id="method-capi_f698380d4dca2a05"></a>
## `drwav_u8_to_f32`

Low-level function for converting unsigned 8-bit PCM samples to IEEE 32-bit floating point samples.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pOut` | `@float` | Destination array receiving the converted 32-bit floating-point samples. † |
| `pIn` | `const: @drwav_uint8` | Input array of unsigned 8-bit PCM samples to convert. † |
| `sampleCount` | `size_t` | Number of individual samples to convert; this count is not a multichannel frame count. † |

```c
DRWAV_API void drwav_u8_to_f32 ( float * pOut , const drwav_uint8 * pIn , size_t sampleCount )
```

**Native result:** `void`.

**Call shape [`drwav_u8_to_f32`](../audio.lm2#L4474):**

```lm2
audio\dr_wav\drwav_u8_to_f32(input_pOut input_pIn input_sampleCount)
```

**Implementation in header:** [dr_wav.h:7625](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-7625) · [LMX adapter: audio.lm2:4440](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4440)

Source: [dr_wav.h:1178](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1178) · [LMX adapter: audio.lm2:4440](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4440) · [dr_wav.h:1179](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1179) · [LMX adapter: audio.lm2:4440](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4440)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1179 (dr_wav: drwav_u8_to_f32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1179) · [LMX adapter: audio.lm2:4440](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4440)


<a id="method-capi_409274b761970e24"></a>
## `drwav_u8_to_s16`

Low-level function for converting unsigned 8-bit PCM samples to signed 16-bit PCM samples.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pOut` | `@drwav_int16` | Destination array receiving the converted signed 16-bit PCM samples. † |
| `pIn` | `const: @drwav_uint8` | Input array of unsigned 8-bit PCM samples to convert. † |
| `sampleCount` | `size_t` | Number of individual samples to convert; this count is not a multichannel frame count. † |

```c
DRWAV_API void drwav_u8_to_s16 ( drwav_int16 * pOut , const drwav_uint8 * pIn , size_t sampleCount )
```

**Native result:** `void`.

**Call shape [`drwav_u8_to_s16`](../audio.lm2#L4085):**

```lm2
audio\dr_wav\drwav_u8_to_s16(input_pOut input_pIn input_sampleCount)
```

**Implementation in header:** [dr_wav.h:7184](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-7184) · [LMX adapter: audio.lm2:4051](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4051)

Source: [dr_wav.h:1143](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1143) · [LMX adapter: audio.lm2:4051](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4051) · [dr_wav.h:1144](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1144) · [LMX adapter: audio.lm2:4051](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4051)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1144 (dr_wav: drwav_u8_to_s16)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1144) · [LMX adapter: audio.lm2:4051](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4051)


<a id="method-capi_678a7efe1fc214b3"></a>
## `drwav_u8_to_s32`

Low-level function for converting unsigned 8-bit PCM samples to signed 32-bit PCM samples.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pOut` | `@drwav_int32` | Destination array receiving the converted signed 32-bit PCM samples. † |
| `pIn` | `const: @drwav_uint8` | Input array of unsigned 8-bit PCM samples to convert. † |
| `sampleCount` | `size_t` | Number of individual samples to convert; this count is not a multichannel frame count. † |

```c
DRWAV_API void drwav_u8_to_s32 ( drwav_int32 * pOut , const drwav_uint8 * pIn , size_t sampleCount )
```

**Native result:** `void`.

**Call shape [`drwav_u8_to_s32`](../audio.lm2#L4166):**

```lm2
audio\dr_wav\drwav_u8_to_s32(input_pOut input_pIn input_sampleCount)
```

**Implementation in header:** [dr_wav.h:8064](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-8064) · [LMX adapter: audio.lm2:4132](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4132)

Source: [dr_wav.h:1213](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1213) · [LMX adapter: audio.lm2:4132](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4132) · [dr_wav.h:1214](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1214) · [LMX adapter: audio.lm2:4132](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4132)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1214 (dr_wav: drwav_u8_to_s32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1214) · [LMX adapter: audio.lm2:4132](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4132)


<a id="method-capi_ca3865903a08d756"></a>
## `drwav_uninit`

Uninitializes the given drwav object.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pWav` | `@drwav` | WAV audio-file decoder or writer state. † |

**LMX result type:** `drwav_result`.

```c
DRWAV_API drwav_result drwav_uninit ( drwav * pWav )
```

**Native result:** `drwav_result`.

**Call shape [`drwav_uninit`](../audio.lm2#L4570):**

```lm2
audio\dr_wav\drwav_uninit(input_pWav)
```

<details>
<summary>Details from the library documentation</summary>

Use this only for objects initialized with drwav_init*() functions (drwav_init(), drwav_init_ex(), drwav_init_write(), drwav_init_write_sequential()).

</details>

**Implementation in header:** [dr_wav.h:5903](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-5903) · [LMX adapter: audio.lm2:4564](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4564)

Source: [dr_wav.h:1049](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1049) · [LMX adapter: audio.lm2:4564](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4564) · [dr_wav.h:1054](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1054) · [LMX adapter: audio.lm2:4564](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4564)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1054 (dr_wav: drwav_uninit)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1054) · [LMX adapter: audio.lm2:4564](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4564)


<a id="method-capi_4fc665aa28ce59d9"></a>
## `drwav_version`

Flags to pass into drwav_init_ex(), etc.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pMajor` | `@drwav_uint32` | Receives the major component of the dr_wav library version. † |
| `pMinor` | `@drwav_uint32` | Receives the minor component of the dr_wav library version. † |
| `pRevision` | `@drwav_uint32` | Receives the revision component of the dr_wav library version. † |

```c
DRWAV_API void drwav_version ( drwav_uint32 * pMajor , drwav_uint32 * pMinor , drwav_uint32 * pRevision )
```

**Native result:** `void`.

**Call shape [`drwav_version`](../audio.lm2#L4595):**

```lm2
audio\dr_wav\drwav_version(input_pMajor input_pMinor input_pRevision)
```

**Implementation in header:** [dr_wav.h:1492](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1492) · [LMX adapter: audio.lm2:4586](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4586)

Source: [dr_wav.h:290](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-290) · [LMX adapter: audio.lm2:4586](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4586) · [dr_wav.h:294](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-294) · [LMX adapter: audio.lm2:4586](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4586)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:294 (dr_wav: drwav_version)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-294) · [LMX adapter: audio.lm2:4586](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4586)


<a id="method-capi_79e3a0ca719132df"></a>
## `drwav_version_string`

### Arguments

No arguments.

**LMX result type:** `const: @char`.

```c
DRWAV_API const char * drwav_version_string ( void )
```

**Native result:** `const char *`.

**Call shape [`drwav_version_string`](../audio.lm2#L4483):**

```lm2
audio\dr_wav\drwav_version_string()
```

**Implementation in header:** [dr_wav.h:1507](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1507) · [LMX adapter: audio.lm2:4478](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4478)

Source: [dr_wav.h:295](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-295) · [LMX adapter: audio.lm2:4478](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4478)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:295 (dr_wav: drwav_version_string)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-295) · [LMX adapter: audio.lm2:4478](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4478)


<a id="method-capi_0e5eff81e939f0e6"></a>
## `drwav_write_pcm_frames`

Writes PCM frames.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pWav` | `@drwav` | WAV audio-file decoder or writer state. † |
| `framesToWrite` | `drwav_uint64` | Number of PCM frames supplied for writing; each frame includes a sample for every channel. † |
| `pData` | `const: @` | Input PCM frames to write, in the configured sample representation and the byte order of this write variant. † |

**LMX result type:** `drwav_uint64`.

```c
DRWAV_API drwav_uint64 drwav_write_pcm_frames ( drwav * pWav , drwav_uint64 framesToWrite , const void * pData )
```

**Native result:** `drwav_uint64`.

**Call shape [`drwav_write_pcm_frames`](../audio.lm2#L3846):**

```lm2
audio\dr_wav\drwav_write_pcm_frames(input_pWav input_framesToWrite input_pData)
```

<details>
<summary>Details from the library documentation</summary>

Returns the number of PCM frames written.

Input samples need to be in native-endian byte order. On big-endian architectures the input data will be converted to
little-endian. Use drwav_write_raw() to write raw audio data without performing any conversion.

</details>

**Implementation in header:** [dr_wav.h:6413](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-6413) · [LMX adapter: audio.lm2:3834](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3834)

Source: [dr_wav.h:1115](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1115) · [LMX adapter: audio.lm2:3834](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3834) · [dr_wav.h:1123](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1123) · [LMX adapter: audio.lm2:3834](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3834)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1123 (dr_wav: drwav_write_pcm_frames)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1123) · [LMX adapter: audio.lm2:3834](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3834)


<a id="method-capi_938b48c63c9d3c39"></a>
## `drwav_write_pcm_frames_be`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pWav` | `@drwav` | WAV audio-file decoder or writer state. † |
| `framesToWrite` | `drwav_uint64` | Number of PCM frames supplied for writing; each frame includes a sample for every channel. † |
| `pData` | `const: @` | Input PCM frames to write, in the configured sample representation and the byte order of this write variant. † |

**LMX result type:** `drwav_uint64`.

```c
DRWAV_API drwav_uint64 drwav_write_pcm_frames_be ( drwav * pWav , drwav_uint64 framesToWrite , const void * pData )
```

**Native result:** `drwav_uint64`.

**Call shape [`drwav_write_pcm_frames_be`](../audio.lm2#L3855):**

```lm2
audio\dr_wav\drwav_write_pcm_frames_be(input_pWav input_framesToWrite input_pData)
```

**Implementation in header:** [dr_wav.h:6354](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-6354) · [LMX adapter: audio.lm2:3834](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3834)

Source: [dr_wav.h:1125](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1125) · [LMX adapter: audio.lm2:3834](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3834)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1125 (dr_wav: drwav_write_pcm_frames_be)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1125) · [LMX adapter: audio.lm2:3834](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3834)


<a id="method-capi_1ca2b78155888432"></a>
## `drwav_write_pcm_frames_le`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pWav` | `@drwav` | WAV audio-file decoder or writer state. † |
| `framesToWrite` | `drwav_uint64` | Number of PCM frames supplied for writing; each frame includes a sample for every channel. † |
| `pData` | `const: @` | Input PCM frames to write, in the configured sample representation and the byte order of this write variant. † |

**LMX result type:** `drwav_uint64`.

```c
DRWAV_API drwav_uint64 drwav_write_pcm_frames_le ( drwav * pWav , drwav_uint64 framesToWrite , const void * pData )
```

**Native result:** `drwav_uint64`.

**Call shape [`drwav_write_pcm_frames_le`](../audio.lm2#L3864):**

```lm2
audio\dr_wav\drwav_write_pcm_frames_le(input_pWav input_framesToWrite input_pData)
```

**Implementation in header:** [dr_wav.h:6316](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-6316) · [LMX adapter: audio.lm2:3834](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3834)

Source: [dr_wav.h:1124](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1124) · [LMX adapter: audio.lm2:3834](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3834)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1124 (dr_wav: drwav_write_pcm_frames_le)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1124) · [LMX adapter: audio.lm2:3834](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3834)


<a id="method-capi_235f8ad2d7519af8"></a>
## `drwav_write_raw`

Writes raw audio data.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pWav` | `@drwav` | WAV audio-file decoder or writer state. † |
| `bytesToWrite` | `size_t` | Number of raw audio-data bytes supplied for writing. † |
| `pData` | `const: @` | Raw audio-data bytes to append to the output audio-data chunk. † |

**LMX result type:** `size_t`.

```c
DRWAV_API size_t drwav_write_raw ( drwav * pWav , size_t bytesToWrite , const void * pData )
```

**Native result:** `size_t`.

**Call shape [`drwav_write_raw`](../audio.lm2#L4377):**

```lm2
audio\dr_wav\drwav_write_raw(input_pWav input_bytesToWrite input_pData)
```

<details>
<summary>Details from the library documentation</summary>

Returns the number of bytes actually written. If this differs from bytesToWrite, it indicates an error.

</details>

**Implementation in header:** [dr_wav.h:6287](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-6287) · [LMX adapter: audio.lm2:4367](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4367)

Source: [dr_wav.h:1108](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1108) · [LMX adapter: audio.lm2:4367](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4367) · [dr_wav.h:1113](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1113) · [LMX adapter: audio.lm2:4367](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4367)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1113 (dr_wav: drwav_write_raw)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1113) · [LMX adapter: audio.lm2:4367](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4367)
