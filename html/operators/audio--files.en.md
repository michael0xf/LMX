# Files, containers and seeking

Files, containers and seeking — the dr_wav and miniaudio libraries.

[All operator groups](../operators.en.md) · [Audio](audio.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `audio`.

The file interface manages a container and read position. Audio lengths and positions are often measured in PCM frames; byte operations address the container itself. Close an open file when reading or writing is complete.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| dr_wav | [Help](../../docs/core_catalog/bindings/media_dr_wav.help.lm2) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L2886) | Read and write WAV audio and convert packed sample bytes independently of host byte order. |
| miniaudio | [Help](../../docs/core_catalog/bindings/media_miniaudio.help.lm2) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L40077) | Create audio devices and process PCM with explicit ownership; scalar gain conversion needs no audio device. |

<a id="purpose-files"></a>
## Files, containers and seeking


<a id="family-audio-wav"></a>
### WAV data

| Arguments | Meaning and use |
| --- | --- |
| `pWav` | WAV-file state with the current read position. |
| `pIn`, `pOut`, `sampleCount` | Format-conversion buffers and individual sample count across all channels. |
| `data`, `dataSize`, `filename` | WAV bytes in memory and their size, or a filename. |
| `onRead`, `onSeek`, `onTell`, `pUserData`, `onChunk`, `pChunkUserData` | Read/seek/tell and chunk-processing callbacks with their respective user data. |
| `flags`, `pAllocationCallbacks` | Opening flags and memory-allocation callbacks. |

- [`audio\drwav_alaw_to_f32`](../../docs/core_catalog/bindings/audio.lm2#L4298)

  Low-level function for converting A-law samples to IEEE 32-bit floating point samples.

  **Call shape [`drwav_alaw_to_f32`](../../docs/core_catalog/bindings/audio.lm2#L4298):**

  ```lm2
  audio\dr_wav\drwav_alaw_to_f32(input_pOut input_pIn input_sampleCount)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [dr_wav.h:7689](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-7689)

  Source: [dr_wav.h:1193](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1193) · [dr_wav.h:1194](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1194)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_50ba181697b2e286).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [Repository: dr_wav: drwav_alaw_to_f32](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1194)

- [`audio\drwav_alaw_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L3939)

  Low-level function for converting A-law samples to signed 16-bit PCM samples.

  **Call shape [`drwav_alaw_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L3939):**

  ```lm2
  audio\dr_wav\drwav_alaw_to_s16(input_pOut input_pIn input_sampleCount)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [dr_wav.h:7258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-7258)

  Source: [dr_wav.h:1158](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1158) · [dr_wav.h:1159](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1159)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_ab16f5d45c205097).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [Repository: dr_wav: drwav_alaw_to_s16](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1159)

- [`audio\drwav_alaw_to_s32`](../../docs/core_catalog/bindings/audio.lm2#L4020)

  Low-level function for converting A-law samples to signed 32-bit PCM samples.

  **Call shape [`drwav_alaw_to_s32`](../../docs/core_catalog/bindings/audio.lm2#L4020):**

  ```lm2
  audio\dr_wav\drwav_alaw_to_s32(input_pOut input_pIn input_sampleCount)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [dr_wav.h:8137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-8137)

  Source: [dr_wav.h:1228](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1228) · [dr_wav.h:1229](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1229)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_f88f3b8907790d75).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [Repository: dr_wav: drwav_alaw_to_s32](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1229)

- [`audio\drwav_bytes_to_f32`](../../docs/core_catalog/bindings/audio.lm2#L4407)

  **Call shape [`drwav_bytes_to_f32`](../../docs/core_catalog/bindings/audio.lm2#L4407):**

  ```lm2
  audio\dr_wav\drwav_bytes_to_f32(input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [dr_wav.h:8594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-8594)

  Source: [dr_wav.h:1337](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1337) · [dr_wav.h:1330](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/dr_libs/dr_wav.h#L1330)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_a879fc2356f232b2).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [Repository: dr_wav: drwav_bytes_to_f32](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1337)

- [`audio\drwav_bytes_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L4352)

  **Call shape [`drwav_bytes_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L4352):**

  ```lm2
  audio\dr_wav\drwav_bytes_to_s16(input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [dr_wav.h:8584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-8584)

  Source: [dr_wav.h:1332](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1332) · [dr_wav.h:1330](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/dr_libs/dr_wav.h#L1330)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_019ad58396e9b129).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [Repository: dr_wav: drwav_bytes_to_s16](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1332)

- [`audio\drwav_bytes_to_s32`](../../docs/core_catalog/bindings/audio.lm2#L4361)

  **Call shape [`drwav_bytes_to_s32`](../../docs/core_catalog/bindings/audio.lm2#L4361):**

  ```lm2
  audio\dr_wav\drwav_bytes_to_s32(input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [dr_wav.h:8605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-8605)

  Source: [dr_wav.h:1334](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1334) · [dr_wav.h:1330](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/dr_libs/dr_wav.h#L1330)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_d3ac8e0380cf3b81).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [Repository: dr_wav: drwav_bytes_to_s32](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1334)

- [`audio\drwav_bytes_to_s64`](../../docs/core_catalog/bindings/audio.lm2#L4370)

  **Call shape [`drwav_bytes_to_s64`](../../docs/core_catalog/bindings/audio.lm2#L4370):**

  ```lm2
  audio\dr_wav\drwav_bytes_to_s64(input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [dr_wav.h:8617](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-8617)

  Source: [dr_wav.h:1336](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1336) · [dr_wav.h:1330](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/dr_libs/dr_wav.h#L1330)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_282be5d5b487e620).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [Repository: dr_wav: drwav_bytes_to_s64](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1336)

- [`audio\drwav_bytes_to_u16`](../../docs/core_catalog/bindings/audio.lm2#L4380)

  Converts bytes from a wav stream to a sized type of native endian.

  **Call shape [`drwav_bytes_to_u16`](../../docs/core_catalog/bindings/audio.lm2#L4380):**

  ```lm2
  audio\dr_wav\drwav_bytes_to_u16(input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [dr_wav.h:8579](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-8579)

  Source: [dr_wav.h:1330](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1330) · [dr_wav.h:1331](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1331)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_2a94760335a88863).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [Repository: dr_wav: drwav_bytes_to_u16](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1331)

- [`audio\drwav_bytes_to_u32`](../../docs/core_catalog/bindings/audio.lm2#L4389)

  **Call shape [`drwav_bytes_to_u32`](../../docs/core_catalog/bindings/audio.lm2#L4389):**

  ```lm2
  audio\dr_wav\drwav_bytes_to_u32(input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [dr_wav.h:8589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-8589)

  Source: [dr_wav.h:1333](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1333) · [dr_wav.h:1330](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/dr_libs/dr_wav.h#L1330)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_b21078314434359a).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [Repository: dr_wav: drwav_bytes_to_u32](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1333)

- [`audio\drwav_bytes_to_u64`](../../docs/core_catalog/bindings/audio.lm2#L4398)

  **Call shape [`drwav_bytes_to_u64`](../../docs/core_catalog/bindings/audio.lm2#L4398):**

  ```lm2
  audio\dr_wav\drwav_bytes_to_u64(input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [dr_wav.h:8610](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-8610)

  Source: [dr_wav.h:1335](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1335) · [dr_wav.h:1330](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/dr_libs/dr_wav.h#L1330)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_a30e011ce2be5874).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [Repository: dr_wav: drwav_bytes_to_u64](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1335)

- [`audio\drwav_f32_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L3911)

  Low-level function for converting IEEE 32-bit floating point samples to signed 16-bit PCM samples.

  **Call shape [`drwav_f32_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L3911):**

  ```lm2
  audio\dr_wav\drwav_f32_to_s16(input_pOut input_pIn input_sampleCount)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [dr_wav.h:7224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-7224)

  Source: [dr_wav.h:1152](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1152) · [dr_wav.h:1153](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1153)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_5cb3d4533bf79bda).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [Repository: dr_wav: drwav_f32_to_s16](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1153)

- [`audio\drwav_f32_to_s32`](../../docs/core_catalog/bindings/audio.lm2#L3992)

  Low-level function for converting IEEE 32-bit floating point samples to signed 32-bit PCM samples.

  **Call shape [`drwav_f32_to_s32`](../../docs/core_catalog/bindings/audio.lm2#L3992):**

  ```lm2
  audio\dr_wav\drwav_f32_to_s32(input_pOut input_pIn input_sampleCount)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [dr_wav.h:8103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-8103)

  Source: [dr_wav.h:1222](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1222) · [dr_wav.h:1223](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1223)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_57774f7e9170ec67).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [Repository: dr_wav: drwav_f32_to_s32](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1223)

- [`audio\drwav_f64_to_f32`](../../docs/core_catalog/bindings/audio.lm2#L4256)

  Low-level function for converting IEEE 64-bit floating point samples to IEEE 32-bit floating point samples.

  **Call shape [`drwav_f64_to_f32`](../../docs/core_catalog/bindings/audio.lm2#L4256):**

  ```lm2
  audio\dr_wav\drwav_f64_to_f32(input_pOut input_pIn input_sampleCount)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [dr_wav.h:7676](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-7676)

  Source: [dr_wav.h:1190](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1190) · [dr_wav.h:1191](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1191)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_489b6061adc0fe7f).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [Repository: dr_wav: drwav_f64_to_f32](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1191)

- [`audio\drwav_f64_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L3897)

  Low-level function for converting IEEE 64-bit floating point samples to signed 16-bit PCM samples.

  **Call shape [`drwav_f64_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L3897):**

  ```lm2
  audio\dr_wav\drwav_f64_to_s16(input_pOut input_pIn input_sampleCount)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [dr_wav.h:7241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-7241)

  Source: [dr_wav.h:1155](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1155) · [dr_wav.h:1156](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1156)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_68c40252bc7395a7).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [Repository: dr_wav: drwav_f64_to_s16](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1156)

- [`audio\drwav_f64_to_s32`](../../docs/core_catalog/bindings/audio.lm2#L3978)

  Low-level function for converting IEEE 64-bit floating point samples to signed 32-bit PCM samples.

  **Call shape [`drwav_f64_to_s32`](../../docs/core_catalog/bindings/audio.lm2#L3978):**

  ```lm2
  audio\dr_wav\drwav_f64_to_s32(input_pOut input_pIn input_sampleCount)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [dr_wav.h:8120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-8120)

  Source: [dr_wav.h:1225](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1225) · [dr_wav.h:1226](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1226)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_d1769036ef2fabe2).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [Repository: dr_wav: drwav_f64_to_s32](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1226)

- [`audio\drwav_fmt_get_format`](../../docs/core_catalog/bindings/audio.lm2#L4342)

  **Call shape [`drwav_fmt_get_format`](../../docs/core_catalog/bindings/audio.lm2#L4342):**

  ```lm2
  audio\dr_wav\drwav_fmt_get_format(input_pFMT)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [dr_wav.h:3157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-3157)

  Source: [dr_wav.h:381](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L381) · [dr_wav.h:381](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/dr_libs/dr_wav.h#L381)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_889c7ea4839bccac).

  **Further reading:** [DevDocs: Formatted output (related C reference)](https://devdocs.io/c/io/fprintf) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [Repository: dr_wav: drwav_fmt_get_format](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L381)

- [`audio\drwav_fourcc_equal`](../../docs/core_catalog/bindings/audio.lm2#L3395)

  Compares a four-character-code for the purpose of checking the type of a RIFF chunk.

  **Call shape [`drwav_fourcc_equal`](../../docs/core_catalog/bindings/audio.lm2#L3395):**

  ```lm2
  audio\dr_wav\drwav_fourcc_equal(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [dr_wav.h:8635](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-8635)

  Source: [dr_wav.h:1342](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1342) · [dr_wav.h:1343](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1343)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_001fdb51ec9c13d9).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [Repository: dr_wav: drwav_fourcc_equal](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1343)

- [`audio\drwav_free`](../../docs/core_catalog/bindings/audio.lm2#L3364)

  Frees data that was allocated internally by dr_wav.

  **Call shape [`drwav_free`](../../docs/core_catalog/bindings/audio.lm2#L3364):**

  ```lm2
  audio\dr_wav\drwav_free(input_p input_pAllocationCallbacks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [dr_wav.h:8570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-8570)

  Source: [dr_wav.h:1327](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1327) · [dr_wav.h:1328](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1328)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_4a4b1f85831acf7e).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [Repository: dr_wav: drwav_free](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1328)

- [`audio\drwav_get_cursor_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L4142)

  Retrieves the current read position in pcm frames.

  **Call shape [`drwav_get_cursor_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L4142):**

  ```lm2
  audio\dr_wav\drwav_get_cursor_in_pcm_frames(input_pWav input_pCursor)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [dr_wav.h:6252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-6252)

  Source: [dr_wav.h:1097](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1097) · [dr_wav.h:1100](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1100)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_68d4c98938a7aa04).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [Repository: dr_wav: drwav_get_cursor_in_pcm_frames](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1100)

- [`audio\drwav_get_length_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L4154)

  Retrieves the length of the file.

  **Call shape [`drwav_get_length_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L4154):**

  ```lm2
  audio\dr_wav\drwav_get_length_in_pcm_frames(input_pWav input_pLength)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [dr_wav.h:6269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-6269)

  Source: [dr_wav.h:1102](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1102) · [dr_wav.h:1105](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1105)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_f215a85078f5a346).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [Repository: dr_wav: drwav_get_length_in_pcm_frames](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1105)

- [`audio\drwav_guid_equal`](../../docs/core_catalog/bindings/audio.lm2#L2967)

  Compares a GUID for the purpose of checking the type of a Wave64 chunk.

  **Call shape [`drwav_guid_equal`](../../docs/core_catalog/bindings/audio.lm2#L2967):**

  ```lm2
  audio\dr_wav\drwav_guid_equal(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [dr_wav.h:8623](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-8623)

  Source: [dr_wav.h:1339](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1339) · [dr_wav.h:1340](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1340)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_38e735d69d31ee59).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [Repository: dr_wav: drwav_guid_equal](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1340)

- [`audio\drwav_init`](../../docs/core_catalog/bindings/audio.lm2#L3725)

  Initializes a pre-allocated drwav object for reading.

  **Call shape [`drwav_init`](../../docs/core_catalog/bindings/audio.lm2#L3725):**

  ```lm2
  audio\dr_wav\drwav_init(input_pWav input_onRead input_onSeek input_onTell input_pUserData input_pAllocationCallbacks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [dr_wav.h:4019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-4019)

  Source: [dr_wav.h:967](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L967) · [dr_wav.h:996](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L996)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_bf92eed806b5b001).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [Repository: dr_wav: drwav_init](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L996)

- [`audio\drwav_init_ex`](../../docs/core_catalog/bindings/audio.lm2#L3682)

  **Call shape [`drwav_init_ex`](../../docs/core_catalog/bindings/audio.lm2#L3682):**

  ```lm2
  audio\dr_wav\drwav_init_ex(input_pWav input_onRead input_onSeek input_onTell input_onChunk input_pReadSeekTellUserData input_pChunkUserData input_flags input_pAllocationCallbacks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [dr_wav.h:4024](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-4024)

  Source: [dr_wav.h:997](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L997) · [dr_wav.h:290](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/dr_libs/dr_wav.h#L290)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_664a01799b441110).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [Repository: dr_wav: drwav_init_ex](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L997)

- [`audio\drwav_init_file`](../../docs/core_catalog/bindings/audio.lm2#L3446)

  Helper for initializing a wave file for reading using stdio.

  **Call shape [`drwav_init_file`](../../docs/core_catalog/bindings/audio.lm2#L3446):**

  ```lm2
  audio\dr_wav\drwav_init_file(input_pWav input_filename input_pAllocationCallbacks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [dr_wav.h:5459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-5459)

  Source: [dr_wav.h:1240](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1240) · [dr_wav.h:1247](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1247)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_1d78958808f43284).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [Repository: dr_wav: drwav_init_file](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1247)

- [`audio\drwav_init_file_ex`](../../docs/core_catalog/bindings/audio.lm2#L3415)

  **Call shape [`drwav_init_file_ex`](../../docs/core_catalog/bindings/audio.lm2#L3415):**

  ```lm2
  audio\dr_wav\drwav_init_file_ex(input_pWav input_filename input_onChunk input_pChunkUserData input_flags input_pAllocationCallbacks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [dr_wav.h:5484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-5484)

  Source: [dr_wav.h:1248](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1248) · [dr_wav.h:290](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/dr_libs/dr_wav.h#L290)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_bdb4ba251bae1f39).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [Repository: dr_wav: drwav_init_file_ex](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1248)

- [`audio\drwav_init_file_ex_w`](../../docs/core_catalog/bindings/audio.lm2#L3575)

  **Call shape [`drwav_init_file_ex_w`](../../docs/core_catalog/bindings/audio.lm2#L3575):**

  ```lm2
  audio\dr_wav\drwav_init_file_ex_w(input_pWav input_filename input_onChunk input_pChunkUserData input_flags input_pAllocationCallbacks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [dr_wav.h:5501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-5501)

  Source: [dr_wav.h:1250](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1250) · [dr_wav.h:290](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/dr_libs/dr_wav.h#L290)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_0dbcb2b914e434eb).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [Repository: dr_wav: drwav_init_file_ex_w](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1250)

- [`audio\drwav_init_file_w`](../../docs/core_catalog/bindings/audio.lm2#L3605)

  **Call shape [`drwav_init_file_w`](../../docs/core_catalog/bindings/audio.lm2#L3605):**

  ```lm2
  audio\dr_wav\drwav_init_file_w(input_pWav input_filename input_pAllocationCallbacks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [dr_wav.h:5496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-5496)

  Source: [dr_wav.h:1249](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1249)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_ae6952e90e5b4c19).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [Repository: dr_wav: drwav_init_file_w](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1249)

- [`audio\drwav_init_file_with_metadata`](../../docs/core_catalog/bindings/audio.lm2#L3431)

  **Call shape [`drwav_init_file_with_metadata`](../../docs/core_catalog/bindings/audio.lm2#L3431):**

  ```lm2
  audio\dr_wav\drwav_init_file_with_metadata(input_pWav input_filename input_flags input_pAllocationCallbacks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [dr_wav.h:5513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-5513)

  Source: [dr_wav.h:1251](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1251) · [dr_wav.h:290](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/dr_libs/dr_wav.h#L290)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_2f4312725931e61f).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [Repository: dr_wav: drwav_init_file_with_metadata](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1251)

- [`audio\drwav_init_file_with_metadata_w`](../../docs/core_catalog/bindings/audio.lm2#L3591)

  **Call shape [`drwav_init_file_with_metadata_w`](../../docs/core_catalog/bindings/audio.lm2#L3591):**

  ```lm2
  audio\dr_wav\drwav_init_file_with_metadata_w(input_pWav input_filename input_flags input_pAllocationCallbacks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [dr_wav.h:5525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-5525)

  Source: [dr_wav.h:1252](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1252) · [dr_wav.h:290](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/dr_libs/dr_wav.h#L290)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_bc9efb2203fd2538).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [Repository: dr_wav: drwav_init_file_with_metadata_w](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1252)

- [`audio\drwav_init_memory`](../../docs/core_catalog/bindings/audio.lm2#L3555)

  Helper for initializing a loader from a pre-allocated memory buffer.

  **Call shape [`drwav_init_memory`](../../docs/core_catalog/bindings/audio.lm2#L3555):**

  ```lm2
  audio\dr_wav\drwav_init_memory(input_pWav input_data input_dataSize input_pAllocationCallbacks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [dr_wav.h:5759](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-5759)

  Source: [dr_wav.h:1270](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1270) · [dr_wav.h:1278](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1278)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_6ed06742887fccb8).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [Repository: dr_wav: drwav_init_memory](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1278)

- [`audio\drwav_init_memory_ex`](../../docs/core_catalog/bindings/audio.lm2#L3520)

  **Call shape [`drwav_init_memory_ex`](../../docs/core_catalog/bindings/audio.lm2#L3520):**

  ```lm2
  audio\dr_wav\drwav_init_memory_ex(input_pWav input_data input_dataSize input_onChunk input_pChunkUserData input_flags input_pAllocationCallbacks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [dr_wav.h:5764](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-5764)

  Source: [dr_wav.h:1279](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1279) · [dr_wav.h:290](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/dr_libs/dr_wav.h#L290)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_9bb5d557a237e455).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [Repository: dr_wav: drwav_init_memory_ex](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1279)

- [`audio\drwav_init_memory_with_metadata`](../../docs/core_catalog/bindings/audio.lm2#L3538)

  **Call shape [`drwav_init_memory_with_metadata`](../../docs/core_catalog/bindings/audio.lm2#L3538):**

  ```lm2
  audio\dr_wav\drwav_init_memory_with_metadata(input_pWav input_data input_dataSize input_flags input_pAllocationCallbacks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [dr_wav.h:5781](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-5781)

  Source: [dr_wav.h:1280](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1280) · [dr_wav.h:290](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/dr_libs/dr_wav.h#L290)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_f3e6635e89d45395).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [Repository: dr_wav: drwav_init_memory_with_metadata](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1280)

- [`audio\drwav_init_with_metadata`](../../docs/core_catalog/bindings/audio.lm2#L3704)

  **Call shape [`drwav_init_with_metadata`](../../docs/core_catalog/bindings/audio.lm2#L3704):**

  ```lm2
  audio\dr_wav\drwav_init_with_metadata(input_pWav input_onRead input_onSeek input_onTell input_pUserData input_flags input_pAllocationCallbacks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [dr_wav.h:4033](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-4033)

  Source: [dr_wav.h:998](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L998) · [dr_wav.h:290](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/dr_libs/dr_wav.h#L290)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_a4d5473131f1a8f2).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [Repository: dr_wav: drwav_init_with_metadata](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L998)

- [`audio\drwav_mulaw_to_f32`](../../docs/core_catalog/bindings/audio.lm2#L4306)

  Low-level function for converting u-law samples to IEEE 32-bit floating point samples.

  **Call shape [`drwav_mulaw_to_f32`](../../docs/core_catalog/bindings/audio.lm2#L4306):**

  ```lm2
  audio\dr_wav\drwav_mulaw_to_f32(input_pOut input_pIn input_sampleCount)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [dr_wav.h:7702](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-7702)

  Source: [dr_wav.h:1196](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1196) · [dr_wav.h:1197](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1197)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_d109876f7a7ed32f).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [Repository: dr_wav: drwav_mulaw_to_f32](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1197)

- [`audio\drwav_mulaw_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L3947)

  Low-level function for converting u-law samples to signed 16-bit PCM samples.

  **Call shape [`drwav_mulaw_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L3947):**

  ```lm2
  audio\dr_wav\drwav_mulaw_to_s16(input_pOut input_pIn input_sampleCount)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [dr_wav.h:7266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-7266)

  Source: [dr_wav.h:1161](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1161) · [dr_wav.h:1162](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1162)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_76893a747d24d299).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [Repository: dr_wav: drwav_mulaw_to_s16](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1162)

- [`audio\drwav_mulaw_to_s32`](../../docs/core_catalog/bindings/audio.lm2#L4028)

  Low-level function for converting u-law samples to signed 32-bit PCM samples.

  **Call shape [`drwav_mulaw_to_s32`](../../docs/core_catalog/bindings/audio.lm2#L4028):**

  ```lm2
  audio\dr_wav\drwav_mulaw_to_s32(input_pOut input_pIn input_sampleCount)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [dr_wav.h:8150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-8150)

  Source: [dr_wav.h:1231](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1231) · [dr_wav.h:1232](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1232)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_aa01665184b3d8e7).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [Repository: dr_wav: drwav_mulaw_to_s32](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1232)

- [`audio\drwav_s16_to_f32`](../../docs/core_catalog/bindings/audio.lm2#L4270)

  Low-level function for converting signed 16-bit PCM samples to IEEE 32-bit floating point samples.

  **Call shape [`drwav_s16_to_f32`](../../docs/core_catalog/bindings/audio.lm2#L4270):**

  ```lm2
  audio\dr_wav\drwav_s16_to_f32(input_pOut input_pIn input_sampleCount)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [dr_wav.h:7638](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-7638)

  Source: [dr_wav.h:1181](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1181) · [dr_wav.h:1182](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1182)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_ce6ed1c6f5da1a71).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [Repository: dr_wav: drwav_s16_to_f32](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1182)

- [`audio\drwav_s16_to_s32`](../../docs/core_catalog/bindings/audio.lm2#L4006)

  Low-level function for converting signed 16-bit PCM samples to signed 32-bit PCM samples.

  **Call shape [`drwav_s16_to_s32`](../../docs/core_catalog/bindings/audio.lm2#L4006):**

  ```lm2
  audio\dr_wav\drwav_s16_to_s32(input_pOut input_pIn input_sampleCount)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [dr_wav.h:8077](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-8077)

  Source: [dr_wav.h:1216](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1216) · [dr_wav.h:1217](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1217)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_ff26cbd7a1b69c77).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [Repository: dr_wav: drwav_s16_to_s32](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1217)

- [`audio\drwav_s24_to_f32`](../../docs/core_catalog/bindings/audio.lm2#L4315)

  Low-level function for converting packed signed 24-bit PCM samples in native byte order to IEEE 32-bit floating point samples.

  **Call shape [`drwav_s24_to_f32`](../../docs/core_catalog/bindings/audio.lm2#L4315):**

  ```lm2
  audio\dr_wav\drwav_s24_to_f32(input_pOut input_pIn input_sampleCount)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [dr_wav.h:7651](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-7651)

  Source: [dr_wav.h:1184](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1184) · [dr_wav.h:1185](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1185)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_d58252c9ef3ae40e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [Repository: dr_wav: drwav_s24_to_f32](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1185)

- [`audio\drwav_s24_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L3956)

  Low-level function for converting packed signed 24-bit PCM samples in native byte order to signed 16-bit PCM samples.

  **Call shape [`drwav_s24_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L3956):**

  ```lm2
  audio\dr_wav\drwav_s24_to_s16(input_pOut input_pIn input_sampleCount)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [dr_wav.h:7205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-7205)

  Source: [dr_wav.h:1146](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1146) · [dr_wav.h:1147](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1147)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_9ad4e033e44ef42a).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [Repository: dr_wav: drwav_s24_to_s16](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1147)

- [`audio\drwav_s24_to_s32`](../../docs/core_catalog/bindings/audio.lm2#L4037)

  Low-level function for converting packed signed 24-bit PCM samples in native byte order to signed 32-bit PCM samples.

  **Call shape [`drwav_s24_to_s32`](../../docs/core_catalog/bindings/audio.lm2#L4037):**

  ```lm2
  audio\dr_wav\drwav_s24_to_s32(input_pOut input_pIn input_sampleCount)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [dr_wav.h:8090](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-8090)

  Source: [dr_wav.h:1219](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1219) · [dr_wav.h:1220](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1220)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_bd1512e94bf85461).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [Repository: dr_wav: drwav_s24_to_s32](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1220)

- [`audio\drwav_s32_to_f32`](../../docs/core_catalog/bindings/audio.lm2#L4284)

  Low-level function for converting signed 32-bit PCM samples to IEEE 32-bit floating point samples.

  **Call shape [`drwav_s32_to_f32`](../../docs/core_catalog/bindings/audio.lm2#L4284):**

  ```lm2
  audio\dr_wav\drwav_s32_to_f32(input_pOut input_pIn input_sampleCount)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [dr_wav.h:7664](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-7664)

  Source: [dr_wav.h:1187](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1187) · [dr_wav.h:1188](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1188)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_5455c8aeab8280ee).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [Repository: dr_wav: drwav_s32_to_f32](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1188)

- [`audio\drwav_s32_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L3925)

  Low-level function for converting signed 32-bit PCM samples to signed 16-bit PCM samples.

  **Call shape [`drwav_s32_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L3925):**

  ```lm2
  audio\dr_wav\drwav_s32_to_s16(input_pOut input_pIn input_sampleCount)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [dr_wav.h:7213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-7213)

  Source: [dr_wav.h:1149](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1149) · [dr_wav.h:1150](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1150)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_10f3c5c600bbb7b1).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [Repository: dr_wav: drwav_s32_to_s16](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1150)

- [`audio\drwav_seek_to_pcm_frame`](../../docs/core_catalog/bindings/audio.lm2#L3738)

  Seeks to the given PCM frame.

  **Call shape [`drwav_seek_to_pcm_frame`](../../docs/core_catalog/bindings/audio.lm2#L3738):**

  ```lm2
  audio\dr_wav\drwav_seek_to_pcm_frame(input_pWav input_targetFrameIndex)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [dr_wav.h:6144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-6144)

  Source: [dr_wav.h:1090](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1090) · [dr_wav.h:1095](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1095)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_820ca0f0465b43c5).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [Repository: dr_wav: drwav_seek_to_pcm_frame](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1095)

- [`audio\drwav_take_ownership_of_metadata`](../../docs/core_catalog/bindings/audio.lm2#L4429)

  Take ownership of the metadata objects that were allocated via one of the init_with_metadata() function calls. The init_with_metdata functions perform a single heap allocation for this metadata.

  **Call shape [`drwav_take_ownership_of_metadata`](../../docs/core_catalog/bindings/audio.lm2#L4429):**

  ```lm2
  audio\dr_wav\drwav_take_ownership_of_metadata(input_pWav)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [dr_wav.h:4042](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-4042)

  Source: [dr_wav.h:1040](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1040) · [dr_wav.h:1047](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1047)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_4871cdaee08a9380).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [Repository: dr_wav: drwav_take_ownership_of_metadata](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1047)

- [`audio\drwav_u8_to_f32`](../../docs/core_catalog/bindings/audio.lm2#L4323)

  Low-level function for converting unsigned 8-bit PCM samples to IEEE 32-bit floating point samples.

  **Call shape [`drwav_u8_to_f32`](../../docs/core_catalog/bindings/audio.lm2#L4323):**

  ```lm2
  audio\dr_wav\drwav_u8_to_f32(input_pOut input_pIn input_sampleCount)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [dr_wav.h:7625](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-7625)

  Source: [dr_wav.h:1178](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1178) · [dr_wav.h:1179](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1179)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_f698380d4dca2a05).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [Repository: dr_wav: drwav_u8_to_f32](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1179)

- [`audio\drwav_u8_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L3964)

  Low-level function for converting unsigned 8-bit PCM samples to signed 16-bit PCM samples.

  **Call shape [`drwav_u8_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L3964):**

  ```lm2
  audio\dr_wav\drwav_u8_to_s16(input_pOut input_pIn input_sampleCount)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [dr_wav.h:7184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-7184)

  Source: [dr_wav.h:1143](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1143) · [dr_wav.h:1144](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1144)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_409274b761970e24).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [Repository: dr_wav: drwav_u8_to_s16](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1144)

- [`audio\drwav_u8_to_s32`](../../docs/core_catalog/bindings/audio.lm2#L4045)

  Low-level function for converting unsigned 8-bit PCM samples to signed 32-bit PCM samples.

  **Call shape [`drwav_u8_to_s32`](../../docs/core_catalog/bindings/audio.lm2#L4045):**

  ```lm2
  audio\dr_wav\drwav_u8_to_s32(input_pOut input_pIn input_sampleCount)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [dr_wav.h:8064](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-8064)

  Source: [dr_wav.h:1213](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1213) · [dr_wav.h:1214](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1214)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_678a7efe1fc214b3).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [Repository: dr_wav: drwav_u8_to_s32](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1214)

- [`audio\drwav_uninit`](../../docs/core_catalog/bindings/audio.lm2#L4418)

  Uninitializes the given drwav object.

  **Call shape [`drwav_uninit`](../../docs/core_catalog/bindings/audio.lm2#L4418):**

  ```lm2
  audio\dr_wav\drwav_uninit(input_pWav)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [dr_wav.h:5903](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-5903)

  Source: [dr_wav.h:1049](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1049) · [dr_wav.h:1054](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1054)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_ca3865903a08d756).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [Repository: dr_wav: drwav_uninit](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1054)

- [`audio\drwav_version`](../../docs/core_catalog/bindings/audio.lm2#L4443)

  Flags to pass into drwav_init_ex(), etc.

  **Call shape [`drwav_version`](../../docs/core_catalog/bindings/audio.lm2#L4443):**

  ```lm2
  audio\dr_wav\drwav_version(input_pMajor input_pMinor input_pRevision)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [dr_wav.h:1492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1492)

  Source: [dr_wav.h:290](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L290) · [dr_wav.h:294](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L294)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_4fc665aa28ce59d9).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [Repository: dr_wav: drwav_version](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L294)

- [`audio\drwav_version_string`](../../docs/core_catalog/bindings/audio.lm2#L4332)

  **Call shape [`drwav_version_string`](../../docs/core_catalog/bindings/audio.lm2#L4332):**

  ```lm2
  audio\dr_wav\drwav_version_string()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **Implementation in header:** [dr_wav.h:1507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1507)

  Source: [dr_wav.h:295](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L295)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_79e3a0ca719132df).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [Repository: dr_wav: drwav_version_string](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L295)

<a id="example-capi_019ad58396e9b129"></a>
#### Call template: `audio\drwav_bytes_to_s16`

Convert bytes [52,18] to signed sample 4660 (0x1234).

The caller supplies the initialized DATA described below. This template uses existing native resources and buffers, kept alive for the call.

```lm2
Examples:
    usage:
        @audio\dr_wav\const_drwav_uint8: data
        return: audio\dr_wav\drwav_int16
        run:
            return: audio\drwav_bytes_to_s16(data)
```

Native inputs of this example:

| Argument | Value and meaning |
| --- | --- |
| `data` | Two readable uint8_t bytes [52,18], least significant byte first. |

The check expects the native result: `4660`.

[LMX example](../../docs/core_catalog/bindings/media_dr_wav.help.lm2#L46) · [LMX test](../../docs/core_catalog/bindings/media_dr_wav.help.lm2#L59)

Test execution status: `NOT_RUN`.

<a id="family-audio-file"></a>
### Files and virtual I/O

| Arguments | Meaning and use |
| --- | --- |
| `pVFS`, `file`, `pFile`, `pFilePath`, `openMode` | Virtual I/O interface, open file or handle destination, path and opening mode. |
| `pDst`, `pSrc`, `sizeInBytes`, `pBytesRead`, `pBytesWritten` | Read/write buffer, requested byte count and actual bytes transferred. |
| `offset`, `origin`, `pCursor` | Byte offset, seek origin and destination for the current position. |
| `ppData`, `pSize`, `pInfo` | Whole-file read result and size, or file information. |

- [`audio\ma_default_vfs_init`](../../docs/core_catalog/bindings/audio.lm2#L47780)

  **Call shape [`ma_default_vfs_init`](../../docs/core_catalog/bindings/audio.lm2#L47780):**

  ```lm2
  audio\miniaudio\ma_default_vfs_init(input_pVFS input_pAllocationCallbacks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:61959](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-61959)

  Source: [miniaudio.h:9927](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9927) · [miniaudio.h:4379](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4379)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_78b66bd9d107d0c0).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_vfs_close`](../../docs/core_catalog/bindings/audio.lm2#L52228)

  **Call shape [`ma_vfs_close`](../../docs/core_catalog/bindings/audio.lm2#L52228):**

  ```lm2
  audio\miniaudio\ma_vfs_close(input_pVFS input_file)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:61150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-61150)

  Source: [miniaudio.h:9913](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9913) · [miniaudio.h:61150](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L61150)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_deea74e2c4b8925c).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_vfs_info`](../../docs/core_catalog/bindings/audio.lm2#L52294)

  **Call shape [`ma_vfs_info`](../../docs/core_catalog/bindings/audio.lm2#L52294):**

  ```lm2
  audio\miniaudio\ma_vfs_info(input_pVFS input_file input_pInfo)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:61251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-61251)

  Source: [miniaudio.h:9918](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9918) · [miniaudio.h:61251](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L61251)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_f05222c598e35c8f).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_vfs_open`](../../docs/core_catalog/bindings/audio.lm2#L52087)

  **Call shape [`ma_vfs_open`](../../docs/core_catalog/bindings/audio.lm2#L52087):**

  ```lm2
  audio\miniaudio\ma_vfs_open(input_pVFS input_pFilePath input_openMode input_pFile)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:61108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-61108)

  Source: [miniaudio.h:9911](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9911) · [miniaudio.h:61108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L61108)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_0bd70dd418dcc516).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_vfs_open_and_read_file`](../../docs/core_catalog/bindings/audio.lm2#L52164)

  **Call shape [`ma_vfs_open_and_read_file`](../../docs/core_catalog/bindings/audio.lm2#L52164):**

  ```lm2
  audio\miniaudio\ma_vfs_open_and_read_file(input_pVFS input_pFilePath input_ppData input_pSize input_pAllocationCallbacks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:62116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-62116)

  Source: [miniaudio.h:9919](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9919) · [miniaudio.h:4379](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4379)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_77ce59f72ce1ad2b).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_vfs_open_w`](../../docs/core_catalog/bindings/audio.lm2#L52180)

  **Call shape [`ma_vfs_open_w`](../../docs/core_catalog/bindings/audio.lm2#L52180):**

  ```lm2
  audio\miniaudio\ma_vfs_open_w(input_pVFS input_pFilePath input_openMode input_pFile)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:61129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-61129)

  Source: [miniaudio.h:9912](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9912) · [miniaudio.h:61129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L61129)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_9abf3cec4a6c7ab9).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_vfs_read`](../../docs/core_catalog/bindings/audio.lm2#L52280)

  **Call shape [`ma_vfs_read`](../../docs/core_catalog/bindings/audio.lm2#L52280):**

  ```lm2
  audio\miniaudio\ma_vfs_read(input_pVFS input_file input_pDst input_sizeInBytes input_pBytesRead)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:61165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-61165)

  Source: [miniaudio.h:9914](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9914) · [miniaudio.h:61165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L61165)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_c3bc5073b5bff6e5).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_vfs_seek`](../../docs/core_catalog/bindings/audio.lm2#L52262)

  **Call shape [`ma_vfs_seek`](../../docs/core_catalog/bindings/audio.lm2#L52262):**

  ```lm2
  audio\miniaudio\ma_vfs_seek(input_pVFS input_file input_offset input_origin)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:61215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-61215)

  Source: [miniaudio.h:9916](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9916) · [miniaudio.h:61215](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L61215)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_e35fceaaf42b58c0).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_vfs_tell`](../../docs/core_catalog/bindings/audio.lm2#L52308)

  **Call shape [`ma_vfs_tell`](../../docs/core_catalog/bindings/audio.lm2#L52308):**

  ```lm2
  audio\miniaudio\ma_vfs_tell(input_pVFS input_file input_pCursor)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:61230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-61230)

  Source: [miniaudio.h:9917](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9917) · [miniaudio.h:61230](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L61230)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_98263fe2cefc4ba3).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_vfs_write`](../../docs/core_catalog/bindings/audio.lm2#L52246)

  **Call shape [`ma_vfs_write`](../../docs/core_catalog/bindings/audio.lm2#L52246):**

  ```lm2
  audio\miniaudio\ma_vfs_write(input_pVFS input_file input_pSrc input_sizeInBytes input_pBytesWritten)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:61196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-61196)

  Source: [miniaudio.h:9915](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9915) · [miniaudio.h:61196](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L61196)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_3774d5b3b896801e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

[All operator groups](../operators.en.md) · [Audio](audio.en.md)
