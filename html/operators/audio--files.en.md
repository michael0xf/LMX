# Files, containers and seeking

Files, containers and seeking — the dr_wav and miniaudio libraries.

[All operator groups](../operators.en.md) · [Audio](audio.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `audio`.

The file interface manages a container and read position. Audio lengths and positions are often measured in PCM frames; byte operations address the container itself. Close an open file when reading or writing is complete.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| dr_wav | [Help](../../docs/core_catalog/bindings/media_dr_wav.help.lm2) · [Example](../../docs/core_catalog/bindings/help/media_dr_wav.md#example) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L2938) | Read and write WAV audio and convert packed sample bytes independently of host byte order. |
| miniaudio | [Help](../../docs/core_catalog/bindings/media_miniaudio.help.lm2) · [Example](../../docs/core_catalog/bindings/help/media_miniaudio.md#example) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L40270) | Create audio devices and process PCM with explicit ownership; scalar gain conversion needs no audio device. |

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

- [`audio\drwav_alaw_to_f32`](../../docs/core_catalog/bindings/audio.lm2#L4449)

  Low-level function for converting A-law samples to IEEE 32-bit floating point samples.

  **Call shape [`drwav_alaw_to_f32`](../../docs/core_catalog/bindings/audio.lm2#L4449):**

  ```lm2
  audio\dr_wav\drwav_alaw_to_f32(input_pOut input_pIn input_sampleCount)
  ```

  **Implementation in header:** [dr_wav.h:7689](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-7689) · [LMX adapter: audio.lm2:4440](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4440)

  Source: [dr_wav.h:1193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1193) · [LMX adapter: audio.lm2:4440](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4440) · [dr_wav.h:1194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1194) · [LMX adapter: audio.lm2:4440](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4440)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_50ba181697b2e286).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1194 (dr_wav: drwav_alaw_to_f32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1194) · [LMX adapter: audio.lm2:4440](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4440)

- [`audio\drwav_alaw_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L4060)

  Low-level function for converting A-law samples to signed 16-bit PCM samples.

  **Call shape [`drwav_alaw_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L4060):**

  ```lm2
  audio\dr_wav\drwav_alaw_to_s16(input_pOut input_pIn input_sampleCount)
  ```

  **Implementation in header:** [dr_wav.h:7258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-7258) · [LMX adapter: audio.lm2:4051](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4051)

  Source: [dr_wav.h:1158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1158) · [LMX adapter: audio.lm2:4051](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4051) · [dr_wav.h:1159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1159) · [LMX adapter: audio.lm2:4051](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4051)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_ab16f5d45c205097).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1159 (dr_wav: drwav_alaw_to_s16)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1159) · [LMX adapter: audio.lm2:4051](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4051)

- [`audio\drwav_alaw_to_s32`](../../docs/core_catalog/bindings/audio.lm2#L4141)

  Low-level function for converting A-law samples to signed 32-bit PCM samples.

  **Call shape [`drwav_alaw_to_s32`](../../docs/core_catalog/bindings/audio.lm2#L4141):**

  ```lm2
  audio\dr_wav\drwav_alaw_to_s32(input_pOut input_pIn input_sampleCount)
  ```

  **Implementation in header:** [dr_wav.h:8137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-8137) · [LMX adapter: audio.lm2:4132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4132)

  Source: [dr_wav.h:1228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1228) · [LMX adapter: audio.lm2:4132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4132) · [dr_wav.h:1229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1229) · [LMX adapter: audio.lm2:4132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4132)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_f88f3b8907790d75).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1229 (dr_wav: drwav_alaw_to_s32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1229) · [LMX adapter: audio.lm2:4132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4132)

- [`audio\drwav_bytes_to_f32`](../../docs/core_catalog/bindings/audio.lm2#L4559)

  **Call shape [`drwav_bytes_to_f32`](../../docs/core_catalog/bindings/audio.lm2#L4559):**

  ```lm2
  audio\dr_wav\drwav_bytes_to_f32(input_data)
  ```

  **Implementation in header:** [dr_wav.h:8594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-8594) · [LMX adapter: audio.lm2:4554](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4554)

  Source: [dr_wav.h:1337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1337) · [LMX adapter: audio.lm2:4554](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4554) · [dr_wav.h:1330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1330) · [LMX adapter: audio.lm2:4554](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4554)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_a879fc2356f232b2).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1337 (dr_wav: drwav_bytes_to_f32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1337) · [LMX adapter: audio.lm2:4554](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4554)

- [`audio\drwav_bytes_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L4504)

  **Call shape [`drwav_bytes_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L4504):**

  ```lm2
  audio\dr_wav\drwav_bytes_to_s16(input_data)
  ```

  **Implementation in header:** [dr_wav.h:8584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-8584) · [LMX adapter: audio.lm2:4499](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4499)

  Source: [dr_wav.h:1332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1332) · [LMX adapter: audio.lm2:4499](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4499) · [dr_wav.h:1330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1330) · [LMX adapter: audio.lm2:4499](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4499)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_019ad58396e9b129).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1332 (dr_wav: drwav_bytes_to_s16)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1332) · [LMX adapter: audio.lm2:4499](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4499)

- [`audio\drwav_bytes_to_s32`](../../docs/core_catalog/bindings/audio.lm2#L4513)

  **Call shape [`drwav_bytes_to_s32`](../../docs/core_catalog/bindings/audio.lm2#L4513):**

  ```lm2
  audio\dr_wav\drwav_bytes_to_s32(input_data)
  ```

  **Implementation in header:** [dr_wav.h:8605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-8605) · [LMX adapter: audio.lm2:4508](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4508)

  Source: [dr_wav.h:1334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1334) · [LMX adapter: audio.lm2:4508](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4508) · [dr_wav.h:1330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1330) · [LMX adapter: audio.lm2:4508](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4508)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_d3ac8e0380cf3b81).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1334 (dr_wav: drwav_bytes_to_s32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1334) · [LMX adapter: audio.lm2:4508](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4508)

- [`audio\drwav_bytes_to_s64`](../../docs/core_catalog/bindings/audio.lm2#L4522)

  **Call shape [`drwav_bytes_to_s64`](../../docs/core_catalog/bindings/audio.lm2#L4522):**

  ```lm2
  audio\dr_wav\drwav_bytes_to_s64(input_data)
  ```

  **Implementation in header:** [dr_wav.h:8617](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-8617) · [LMX adapter: audio.lm2:4517](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4517)

  Source: [dr_wav.h:1336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1336) · [LMX adapter: audio.lm2:4517](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4517) · [dr_wav.h:1330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1330) · [LMX adapter: audio.lm2:4517](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4517)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_282be5d5b487e620).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1336 (dr_wav: drwav_bytes_to_s64)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1336) · [LMX adapter: audio.lm2:4517](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4517)

- [`audio\drwav_bytes_to_u16`](../../docs/core_catalog/bindings/audio.lm2#L4532)

  Converts bytes from a wav stream to a sized type of native endian.

  **Call shape [`drwav_bytes_to_u16`](../../docs/core_catalog/bindings/audio.lm2#L4532):**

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

  **Implementation in header:** [dr_wav.h:8579](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-8579) · [LMX adapter: audio.lm2:4526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4526)

  Source: [dr_wav.h:1330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1330) · [LMX adapter: audio.lm2:4526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4526) · [dr_wav.h:1331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1331) · [LMX adapter: audio.lm2:4526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4526)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_2a94760335a88863).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1331 (dr_wav: drwav_bytes_to_u16)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1331) · [LMX adapter: audio.lm2:4526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4526)

- [`audio\drwav_bytes_to_u32`](../../docs/core_catalog/bindings/audio.lm2#L4541)

  **Call shape [`drwav_bytes_to_u32`](../../docs/core_catalog/bindings/audio.lm2#L4541):**

  ```lm2
  audio\dr_wav\drwav_bytes_to_u32(input_data)
  ```

  **Implementation in header:** [dr_wav.h:8589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-8589) · [LMX adapter: audio.lm2:4536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4536)

  Source: [dr_wav.h:1333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1333) · [LMX adapter: audio.lm2:4536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4536) · [dr_wav.h:1330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1330) · [LMX adapter: audio.lm2:4536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4536)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_b21078314434359a).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1333 (dr_wav: drwav_bytes_to_u32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1333) · [LMX adapter: audio.lm2:4536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4536)

- [`audio\drwav_bytes_to_u64`](../../docs/core_catalog/bindings/audio.lm2#L4550)

  **Call shape [`drwav_bytes_to_u64`](../../docs/core_catalog/bindings/audio.lm2#L4550):**

  ```lm2
  audio\dr_wav\drwav_bytes_to_u64(input_data)
  ```

  **Implementation in header:** [dr_wav.h:8610](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-8610) · [LMX adapter: audio.lm2:4545](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4545)

  Source: [dr_wav.h:1335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1335) · [LMX adapter: audio.lm2:4545](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4545) · [dr_wav.h:1330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1330) · [LMX adapter: audio.lm2:4545](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4545)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_a30e011ce2be5874).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1335 (dr_wav: drwav_bytes_to_u64)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1335) · [LMX adapter: audio.lm2:4545](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4545)

- [`audio\drwav_f32_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L4032)

  Low-level function for converting IEEE 32-bit floating point samples to signed 16-bit PCM samples.

  **Call shape [`drwav_f32_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L4032):**

  ```lm2
  audio\dr_wav\drwav_f32_to_s16(input_pOut input_pIn input_sampleCount)
  ```

  **Implementation in header:** [dr_wav.h:7224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-7224) · [LMX adapter: audio.lm2:4023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4023)

  Source: [dr_wav.h:1152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1152) · [LMX adapter: audio.lm2:4023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4023) · [dr_wav.h:1153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1153) · [LMX adapter: audio.lm2:4023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4023)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_5cb3d4533bf79bda).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1153 (dr_wav: drwav_f32_to_s16)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1153) · [LMX adapter: audio.lm2:4023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4023)

- [`audio\drwav_f32_to_s32`](../../docs/core_catalog/bindings/audio.lm2#L4113)

  Low-level function for converting IEEE 32-bit floating point samples to signed 32-bit PCM samples.

  **Call shape [`drwav_f32_to_s32`](../../docs/core_catalog/bindings/audio.lm2#L4113):**

  ```lm2
  audio\dr_wav\drwav_f32_to_s32(input_pOut input_pIn input_sampleCount)
  ```

  **Implementation in header:** [dr_wav.h:8103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-8103) · [LMX adapter: audio.lm2:4104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4104)

  Source: [dr_wav.h:1222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1222) · [LMX adapter: audio.lm2:4104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4104) · [dr_wav.h:1223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1223) · [LMX adapter: audio.lm2:4104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4104)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_57774f7e9170ec67).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1223 (dr_wav: drwav_f32_to_s32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1223) · [LMX adapter: audio.lm2:4104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4104)

- [`audio\drwav_f64_to_f32`](../../docs/core_catalog/bindings/audio.lm2#L4407)

  Low-level function for converting IEEE 64-bit floating point samples to IEEE 32-bit floating point samples.

  **Call shape [`drwav_f64_to_f32`](../../docs/core_catalog/bindings/audio.lm2#L4407):**

  ```lm2
  audio\dr_wav\drwav_f64_to_f32(input_pOut input_pIn input_sampleCount)
  ```

  **Implementation in header:** [dr_wav.h:7676](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-7676) · [LMX adapter: audio.lm2:4398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4398)

  Source: [dr_wav.h:1190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1190) · [LMX adapter: audio.lm2:4398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4398) · [dr_wav.h:1191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1191) · [LMX adapter: audio.lm2:4398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4398)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_489b6061adc0fe7f).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1191 (dr_wav: drwav_f64_to_f32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1191) · [LMX adapter: audio.lm2:4398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4398)

- [`audio\drwav_f64_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L4018)

  Low-level function for converting IEEE 64-bit floating point samples to signed 16-bit PCM samples.

  **Call shape [`drwav_f64_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L4018):**

  ```lm2
  audio\dr_wav\drwav_f64_to_s16(input_pOut input_pIn input_sampleCount)
  ```

  **Implementation in header:** [dr_wav.h:7241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-7241) · [LMX adapter: audio.lm2:4009](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4009)

  Source: [dr_wav.h:1155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1155) · [LMX adapter: audio.lm2:4009](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4009) · [dr_wav.h:1156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1156) · [LMX adapter: audio.lm2:4009](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4009)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_68c40252bc7395a7).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1156 (dr_wav: drwav_f64_to_s16)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1156) · [LMX adapter: audio.lm2:4009](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4009)

- [`audio\drwav_f64_to_s32`](../../docs/core_catalog/bindings/audio.lm2#L4099)

  Low-level function for converting IEEE 64-bit floating point samples to signed 32-bit PCM samples.

  **Call shape [`drwav_f64_to_s32`](../../docs/core_catalog/bindings/audio.lm2#L4099):**

  ```lm2
  audio\dr_wav\drwav_f64_to_s32(input_pOut input_pIn input_sampleCount)
  ```

  **Implementation in header:** [dr_wav.h:8120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-8120) · [LMX adapter: audio.lm2:4090](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4090)

  Source: [dr_wav.h:1225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1225) · [LMX adapter: audio.lm2:4090](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4090) · [dr_wav.h:1226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1226) · [LMX adapter: audio.lm2:4090](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4090)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_d1769036ef2fabe2).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1226 (dr_wav: drwav_f64_to_s32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1226) · [LMX adapter: audio.lm2:4090](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4090)

- [`audio\drwav_fmt_get_format`](../../docs/core_catalog/bindings/audio.lm2#L4494)

  **Call shape [`drwav_fmt_get_format`](../../docs/core_catalog/bindings/audio.lm2#L4494):**

  ```lm2
  audio\dr_wav\drwav_fmt_get_format(input_pFMT)
  ```

  **Implementation in header:** [dr_wav.h:3157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-3157) · [LMX adapter: audio.lm2:4488](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4488)

  Source: [dr_wav.h:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-381) · [LMX adapter: audio.lm2:4488](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4488) · [dr_wav.h:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-381) · [LMX adapter: audio.lm2:4488](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4488)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_889c7ea4839bccac).

  **Further reading:** [DevDocs: Formatted output (related C reference)](https://devdocs.io/c/io/fprintf) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:381 (dr_wav: drwav_fmt_get_format)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-381) · [LMX adapter: audio.lm2:4488](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4488)

- [`audio\drwav_fourcc_equal`](../../docs/core_catalog/bindings/audio.lm2#L3439)

  Compares a four-character-code for the purpose of checking the type of a RIFF chunk.

  **Call shape [`drwav_fourcc_equal`](../../docs/core_catalog/bindings/audio.lm2#L3439):**

  ```lm2
  audio\dr_wav\drwav_fourcc_equal(input_a input_b)
  ```

  **Implementation in header:** [dr_wav.h:8635](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-8635) · [LMX adapter: audio.lm2:3431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3431)

  Source: [dr_wav.h:1342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1342) · [LMX adapter: audio.lm2:3431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3431) · [dr_wav.h:1343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1343) · [LMX adapter: audio.lm2:3431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3431)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_001fdb51ec9c13d9).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1343 (dr_wav: drwav_fourcc_equal)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1343) · [LMX adapter: audio.lm2:3431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3431)

- [`audio\drwav_free`](../../docs/core_catalog/bindings/audio.lm2#L3405)

  Frees data that was allocated internally by dr_wav.

  **Call shape [`drwav_free`](../../docs/core_catalog/bindings/audio.lm2#L3405):**

  ```lm2
  audio\dr_wav\drwav_free(input_p input_pAllocationCallbacks)
  ```

  **Implementation in header:** [dr_wav.h:8570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-8570) · [LMX adapter: audio.lm2:3397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3397)

  Source: [dr_wav.h:1327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1327) · [LMX adapter: audio.lm2:3397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3397) · [dr_wav.h:1328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1328) · [LMX adapter: audio.lm2:3397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3397)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_4a4b1f85831acf7e).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1328 (dr_wav: drwav_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1328) · [LMX adapter: audio.lm2:3397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3397)

- [`audio\drwav_get_cursor_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L4281)

  Retrieves the current read position in pcm frames.

  **Call shape [`drwav_get_cursor_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L4281):**

  ```lm2
  audio\dr_wav\drwav_get_cursor_in_pcm_frames(input_pWav input_pCursor)
  ```

  **Implementation in header:** [dr_wav.h:6252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-6252) · [LMX adapter: audio.lm2:4272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4272)

  Source: [dr_wav.h:1097](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1097) · [LMX adapter: audio.lm2:4272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4272) · [dr_wav.h:1100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1100) · [LMX adapter: audio.lm2:4272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4272)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_68d4c98938a7aa04).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1100 (dr_wav: drwav_get_cursor_in_pcm_frames)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1100) · [LMX adapter: audio.lm2:4272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4272)

- [`audio\drwav_get_length_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L4293)

  Retrieves the length of the file.

  **Call shape [`drwav_get_length_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L4293):**

  ```lm2
  audio\dr_wav\drwav_get_length_in_pcm_frames(input_pWav input_pLength)
  ```

  **Implementation in header:** [dr_wav.h:6269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-6269) · [LMX adapter: audio.lm2:4285](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4285)

  Source: [dr_wav.h:1102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1102) · [LMX adapter: audio.lm2:4285](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4285) · [dr_wav.h:1105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1105) · [LMX adapter: audio.lm2:4285](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4285)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_f215a85078f5a346).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1105 (dr_wav: drwav_get_length_in_pcm_frames)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1105) · [LMX adapter: audio.lm2:4285](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4285)

- [`audio\drwav_guid_equal`](../../docs/core_catalog/bindings/audio.lm2#L2949)

  Compares a GUID for the purpose of checking the type of a Wave64 chunk.

  **Call shape [`drwav_guid_equal`](../../docs/core_catalog/bindings/audio.lm2#L2949):**

  ```lm2
  audio\dr_wav\drwav_guid_equal(input_a input_b)
  ```

  **Implementation in header:** [dr_wav.h:8623](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-8623) · [LMX adapter: audio.lm2:2941](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2941)

  Source: [dr_wav.h:1339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1339) · [LMX adapter: audio.lm2:2941](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2941) · [dr_wav.h:1340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1340) · [LMX adapter: audio.lm2:2941](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2941)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_38e735d69d31ee59).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1340 (dr_wav: drwav_guid_equal)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1340) · [LMX adapter: audio.lm2:2941](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2941)

- [`audio\drwav_init`](../../docs/core_catalog/bindings/audio.lm2#L3815)

  Initializes a pre-allocated drwav object for reading.

  **Call shape [`drwav_init`](../../docs/core_catalog/bindings/audio.lm2#L3815):**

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

  **Implementation in header:** [dr_wav.h:4019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-4019) · [LMX adapter: audio.lm2:3796](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3796)

  Source: [dr_wav.h:967](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-967) · [LMX adapter: audio.lm2:3796](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3796) · [dr_wav.h:996](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-996) · [LMX adapter: audio.lm2:3796](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3796)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_bf92eed806b5b001).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:996 (dr_wav: drwav_init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-996) · [LMX adapter: audio.lm2:3796](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3796)

- [`audio\drwav_init_ex`](../../docs/core_catalog/bindings/audio.lm2#L3765)

  **Call shape [`drwav_init_ex`](../../docs/core_catalog/bindings/audio.lm2#L3765):**

  ```lm2
  audio\dr_wav\drwav_init_ex(input_pWav input_onRead input_onSeek input_onTell input_onChunk input_pReadSeekTellUserData input_pChunkUserData input_flags input_pAllocationCallbacks)
  ```

  **Implementation in header:** [dr_wav.h:4024](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-4024) · [LMX adapter: audio.lm2:3739](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3739)

  Source: [dr_wav.h:997](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-997) · [LMX adapter: audio.lm2:3739](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3739) · [dr_wav.h:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-290) · [LMX adapter: audio.lm2:3739](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3739)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_664a01799b441110).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:997 (dr_wav: drwav_init_ex)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-997) · [LMX adapter: audio.lm2:3739](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3739)

- [`audio\drwav_init_file`](../../docs/core_catalog/bindings/audio.lm2#L3496)

  Helper for initializing a wave file for reading using stdio.

  **Call shape [`drwav_init_file`](../../docs/core_catalog/bindings/audio.lm2#L3496):**

  ```lm2
  audio\dr_wav\drwav_init_file(input_pWav input_filename input_pAllocationCallbacks)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This holds the internal FILE object until drwav_uninit() is called. Keep this in mind if you're caching drwav
  objects because the operating system may restrict the number of file handles an application can have open at
  any given time.

  </details>

  **Implementation in header:** [dr_wav.h:5459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-5459) · [LMX adapter: audio.lm2:3485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3485)

  Source: [dr_wav.h:1240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1240) · [LMX adapter: audio.lm2:3485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3485) · [dr_wav.h:1247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1247) · [LMX adapter: audio.lm2:3485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3485)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_1d78958808f43284).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1247 (dr_wav: drwav_init_file)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1247) · [LMX adapter: audio.lm2:3485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3485)

- [`audio\drwav_init_file_ex`](../../docs/core_catalog/bindings/audio.lm2#L3462)

  **Call shape [`drwav_init_file_ex`](../../docs/core_catalog/bindings/audio.lm2#L3462):**

  ```lm2
  audio\dr_wav\drwav_init_file_ex(input_pWav input_filename input_onChunk input_pChunkUserData input_flags input_pAllocationCallbacks)
  ```

  **Implementation in header:** [dr_wav.h:5484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-5484) · [LMX adapter: audio.lm2:3444](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3444)

  Source: [dr_wav.h:1248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1248) · [LMX adapter: audio.lm2:3444](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3444) · [dr_wav.h:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-290) · [LMX adapter: audio.lm2:3444](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3444)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_bdb4ba251bae1f39).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1248 (dr_wav: drwav_init_file_ex)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1248) · [LMX adapter: audio.lm2:3444](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3444)

- [`audio\drwav_init_file_ex_w`](../../docs/core_catalog/bindings/audio.lm2#L3642)

  **Call shape [`drwav_init_file_ex_w`](../../docs/core_catalog/bindings/audio.lm2#L3642):**

  ```lm2
  audio\dr_wav\drwav_init_file_ex_w(input_pWav input_filename input_onChunk input_pChunkUserData input_flags input_pAllocationCallbacks)
  ```

  **Implementation in header:** [dr_wav.h:5501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-5501) · [LMX adapter: audio.lm2:3624](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3624)

  Source: [dr_wav.h:1250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1250) · [LMX adapter: audio.lm2:3624](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3624) · [dr_wav.h:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-290) · [LMX adapter: audio.lm2:3624](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3624)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_0dbcb2b914e434eb).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1250 (dr_wav: drwav_init_file_ex_w)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1250) · [LMX adapter: audio.lm2:3624](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3624)

- [`audio\drwav_init_file_w`](../../docs/core_catalog/bindings/audio.lm2#L3675)

  **Call shape [`drwav_init_file_w`](../../docs/core_catalog/bindings/audio.lm2#L3675):**

  ```lm2
  audio\dr_wav\drwav_init_file_w(input_pWav input_filename input_pAllocationCallbacks)
  ```

  **Implementation in header:** [dr_wav.h:5496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-5496) · [LMX adapter: audio.lm2:3665](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3665)

  Source: [dr_wav.h:1249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1249) · [LMX adapter: audio.lm2:3665](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3665)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_ae6952e90e5b4c19).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1249 (dr_wav: drwav_init_file_w)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1249) · [LMX adapter: audio.lm2:3665](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3665)

- [`audio\drwav_init_file_with_metadata`](../../docs/core_catalog/bindings/audio.lm2#L3480)

  **Call shape [`drwav_init_file_with_metadata`](../../docs/core_catalog/bindings/audio.lm2#L3480):**

  ```lm2
  audio\dr_wav\drwav_init_file_with_metadata(input_pWav input_filename input_flags input_pAllocationCallbacks)
  ```

  **Implementation in header:** [dr_wav.h:5513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-5513) · [LMX adapter: audio.lm2:3467](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3467)

  Source: [dr_wav.h:1251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1251) · [LMX adapter: audio.lm2:3467](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3467) · [dr_wav.h:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-290) · [LMX adapter: audio.lm2:3467](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3467)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_2f4312725931e61f).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1251 (dr_wav: drwav_init_file_with_metadata)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1251) · [LMX adapter: audio.lm2:3467](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3467)

- [`audio\drwav_init_file_with_metadata_w`](../../docs/core_catalog/bindings/audio.lm2#L3660)

  **Call shape [`drwav_init_file_with_metadata_w`](../../docs/core_catalog/bindings/audio.lm2#L3660):**

  ```lm2
  audio\dr_wav\drwav_init_file_with_metadata_w(input_pWav input_filename input_flags input_pAllocationCallbacks)
  ```

  **Implementation in header:** [dr_wav.h:5525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-5525) · [LMX adapter: audio.lm2:3647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3647)

  Source: [dr_wav.h:1252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1252) · [LMX adapter: audio.lm2:3647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3647) · [dr_wav.h:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-290) · [LMX adapter: audio.lm2:3647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3647)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_bc9efb2203fd2538).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1252 (dr_wav: drwav_init_file_with_metadata_w)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1252) · [LMX adapter: audio.lm2:3647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3647)

- [`audio\drwav_init_memory`](../../docs/core_catalog/bindings/audio.lm2#L3619)

  Helper for initializing a loader from a pre-allocated memory buffer.

  **Call shape [`drwav_init_memory`](../../docs/core_catalog/bindings/audio.lm2#L3619):**

  ```lm2
  audio\dr_wav\drwav_init_memory(input_pWav input_data input_dataSize input_pAllocationCallbacks)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This does not create a copy of the data. It is up to the application to ensure the buffer remains valid for
  the lifetime of the drwav object.

  The buffer should contain the contents of the entire wave file, not just the sample data.

  </details>

  **Implementation in header:** [dr_wav.h:5759](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-5759) · [LMX adapter: audio.lm2:3606](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3606)

  Source: [dr_wav.h:1270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1270) · [LMX adapter: audio.lm2:3606](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3606) · [dr_wav.h:1278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1278) · [LMX adapter: audio.lm2:3606](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3606)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_6ed06742887fccb8).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1278 (dr_wav: drwav_init_memory)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1278) · [LMX adapter: audio.lm2:3606](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3606)

- [`audio\drwav_init_memory_ex`](../../docs/core_catalog/bindings/audio.lm2#L3581)

  **Call shape [`drwav_init_memory_ex`](../../docs/core_catalog/bindings/audio.lm2#L3581):**

  ```lm2
  audio\dr_wav\drwav_init_memory_ex(input_pWav input_data input_dataSize input_onChunk input_pChunkUserData input_flags input_pAllocationCallbacks)
  ```

  **Implementation in header:** [dr_wav.h:5764](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-5764) · [LMX adapter: audio.lm2:3561](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3561)

  Source: [dr_wav.h:1279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1279) · [LMX adapter: audio.lm2:3561](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3561) · [dr_wav.h:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-290) · [LMX adapter: audio.lm2:3561](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3561)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_9bb5d557a237e455).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1279 (dr_wav: drwav_init_memory_ex)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1279) · [LMX adapter: audio.lm2:3561](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3561)

- [`audio\drwav_init_memory_with_metadata`](../../docs/core_catalog/bindings/audio.lm2#L3601)

  **Call shape [`drwav_init_memory_with_metadata`](../../docs/core_catalog/bindings/audio.lm2#L3601):**

  ```lm2
  audio\dr_wav\drwav_init_memory_with_metadata(input_pWav input_data input_dataSize input_flags input_pAllocationCallbacks)
  ```

  **Implementation in header:** [dr_wav.h:5781](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-5781) · [LMX adapter: audio.lm2:3586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3586)

  Source: [dr_wav.h:1280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1280) · [LMX adapter: audio.lm2:3586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3586) · [dr_wav.h:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-290) · [LMX adapter: audio.lm2:3586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3586)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_f3e6635e89d45395).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1280 (dr_wav: drwav_init_memory_with_metadata)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1280) · [LMX adapter: audio.lm2:3586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3586)

- [`audio\drwav_init_with_metadata`](../../docs/core_catalog/bindings/audio.lm2#L3791)

  **Call shape [`drwav_init_with_metadata`](../../docs/core_catalog/bindings/audio.lm2#L3791):**

  ```lm2
  audio\dr_wav\drwav_init_with_metadata(input_pWav input_onRead input_onSeek input_onTell input_pUserData input_flags input_pAllocationCallbacks)
  ```

  **Implementation in header:** [dr_wav.h:4033](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-4033) · [LMX adapter: audio.lm2:3770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3770)

  Source: [dr_wav.h:998](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-998) · [LMX adapter: audio.lm2:3770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3770) · [dr_wav.h:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-290) · [LMX adapter: audio.lm2:3770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3770)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_a4d5473131f1a8f2).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:998 (dr_wav: drwav_init_with_metadata)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-998) · [LMX adapter: audio.lm2:3770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3770)

- [`audio\drwav_mulaw_to_f32`](../../docs/core_catalog/bindings/audio.lm2#L4457)

  Low-level function for converting u-law samples to IEEE 32-bit floating point samples.

  **Call shape [`drwav_mulaw_to_f32`](../../docs/core_catalog/bindings/audio.lm2#L4457):**

  ```lm2
  audio\dr_wav\drwav_mulaw_to_f32(input_pOut input_pIn input_sampleCount)
  ```

  **Implementation in header:** [dr_wav.h:7702](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-7702) · [LMX adapter: audio.lm2:4440](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4440)

  Source: [dr_wav.h:1196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1196) · [LMX adapter: audio.lm2:4440](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4440) · [dr_wav.h:1197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1197) · [LMX adapter: audio.lm2:4440](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4440)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_d109876f7a7ed32f).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1197 (dr_wav: drwav_mulaw_to_f32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1197) · [LMX adapter: audio.lm2:4440](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4440)

- [`audio\drwav_mulaw_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L4068)

  Low-level function for converting u-law samples to signed 16-bit PCM samples.

  **Call shape [`drwav_mulaw_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L4068):**

  ```lm2
  audio\dr_wav\drwav_mulaw_to_s16(input_pOut input_pIn input_sampleCount)
  ```

  **Implementation in header:** [dr_wav.h:7266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-7266) · [LMX adapter: audio.lm2:4051](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4051)

  Source: [dr_wav.h:1161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1161) · [LMX adapter: audio.lm2:4051](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4051) · [dr_wav.h:1162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1162) · [LMX adapter: audio.lm2:4051](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4051)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_76893a747d24d299).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1162 (dr_wav: drwav_mulaw_to_s16)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1162) · [LMX adapter: audio.lm2:4051](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4051)

- [`audio\drwav_mulaw_to_s32`](../../docs/core_catalog/bindings/audio.lm2#L4149)

  Low-level function for converting u-law samples to signed 32-bit PCM samples.

  **Call shape [`drwav_mulaw_to_s32`](../../docs/core_catalog/bindings/audio.lm2#L4149):**

  ```lm2
  audio\dr_wav\drwav_mulaw_to_s32(input_pOut input_pIn input_sampleCount)
  ```

  **Implementation in header:** [dr_wav.h:8150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-8150) · [LMX adapter: audio.lm2:4132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4132)

  Source: [dr_wav.h:1231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1231) · [LMX adapter: audio.lm2:4132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4132) · [dr_wav.h:1232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1232) · [LMX adapter: audio.lm2:4132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4132)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_aa01665184b3d8e7).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1232 (dr_wav: drwav_mulaw_to_s32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1232) · [LMX adapter: audio.lm2:4132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4132)

- [`audio\drwav_s16_to_f32`](../../docs/core_catalog/bindings/audio.lm2#L4421)

  Low-level function for converting signed 16-bit PCM samples to IEEE 32-bit floating point samples.

  **Call shape [`drwav_s16_to_f32`](../../docs/core_catalog/bindings/audio.lm2#L4421):**

  ```lm2
  audio\dr_wav\drwav_s16_to_f32(input_pOut input_pIn input_sampleCount)
  ```

  **Implementation in header:** [dr_wav.h:7638](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-7638) · [LMX adapter: audio.lm2:4412](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4412)

  Source: [dr_wav.h:1181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1181) · [LMX adapter: audio.lm2:4412](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4412) · [dr_wav.h:1182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1182) · [LMX adapter: audio.lm2:4412](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4412)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_ce6ed1c6f5da1a71).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1182 (dr_wav: drwav_s16_to_f32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1182) · [LMX adapter: audio.lm2:4412](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4412)

- [`audio\drwav_s16_to_s32`](../../docs/core_catalog/bindings/audio.lm2#L4127)

  Low-level function for converting signed 16-bit PCM samples to signed 32-bit PCM samples.

  **Call shape [`drwav_s16_to_s32`](../../docs/core_catalog/bindings/audio.lm2#L4127):**

  ```lm2
  audio\dr_wav\drwav_s16_to_s32(input_pOut input_pIn input_sampleCount)
  ```

  **Implementation in header:** [dr_wav.h:8077](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-8077) · [LMX adapter: audio.lm2:4118](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4118)

  Source: [dr_wav.h:1216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1216) · [LMX adapter: audio.lm2:4118](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4118) · [dr_wav.h:1217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1217) · [LMX adapter: audio.lm2:4118](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4118)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_ff26cbd7a1b69c77).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1217 (dr_wav: drwav_s16_to_s32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1217) · [LMX adapter: audio.lm2:4118](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4118)

- [`audio\drwav_s24_to_f32`](../../docs/core_catalog/bindings/audio.lm2#L4466)

  Low-level function for converting packed signed 24-bit PCM samples in native byte order to IEEE 32-bit floating point samples.

  **Call shape [`drwav_s24_to_f32`](../../docs/core_catalog/bindings/audio.lm2#L4466):**

  ```lm2
  audio\dr_wav\drwav_s24_to_f32(input_pOut input_pIn input_sampleCount)
  ```

  **Implementation in header:** [dr_wav.h:7651](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-7651) · [LMX adapter: audio.lm2:4440](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4440)

  Source: [dr_wav.h:1184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1184) · [LMX adapter: audio.lm2:4440](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4440) · [dr_wav.h:1185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1185) · [LMX adapter: audio.lm2:4440](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4440)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_d58252c9ef3ae40e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1185 (dr_wav: drwav_s24_to_f32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1185) · [LMX adapter: audio.lm2:4440](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4440)

- [`audio\drwav_s24_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L4077)

  Low-level function for converting packed signed 24-bit PCM samples in native byte order to signed 16-bit PCM samples.

  **Call shape [`drwav_s24_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L4077):**

  ```lm2
  audio\dr_wav\drwav_s24_to_s16(input_pOut input_pIn input_sampleCount)
  ```

  **Implementation in header:** [dr_wav.h:7205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-7205) · [LMX adapter: audio.lm2:4051](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4051)

  Source: [dr_wav.h:1146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1146) · [LMX adapter: audio.lm2:4051](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4051) · [dr_wav.h:1147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1147) · [LMX adapter: audio.lm2:4051](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4051)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_9ad4e033e44ef42a).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1147 (dr_wav: drwav_s24_to_s16)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1147) · [LMX adapter: audio.lm2:4051](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4051)

- [`audio\drwav_s24_to_s32`](../../docs/core_catalog/bindings/audio.lm2#L4158)

  Low-level function for converting packed signed 24-bit PCM samples in native byte order to signed 32-bit PCM samples.

  **Call shape [`drwav_s24_to_s32`](../../docs/core_catalog/bindings/audio.lm2#L4158):**

  ```lm2
  audio\dr_wav\drwav_s24_to_s32(input_pOut input_pIn input_sampleCount)
  ```

  **Implementation in header:** [dr_wav.h:8090](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-8090) · [LMX adapter: audio.lm2:4132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4132)

  Source: [dr_wav.h:1219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1219) · [LMX adapter: audio.lm2:4132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4132) · [dr_wav.h:1220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1220) · [LMX adapter: audio.lm2:4132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4132)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_bd1512e94bf85461).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1220 (dr_wav: drwav_s24_to_s32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1220) · [LMX adapter: audio.lm2:4132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4132)

- [`audio\drwav_s32_to_f32`](../../docs/core_catalog/bindings/audio.lm2#L4435)

  Low-level function for converting signed 32-bit PCM samples to IEEE 32-bit floating point samples.

  **Call shape [`drwav_s32_to_f32`](../../docs/core_catalog/bindings/audio.lm2#L4435):**

  ```lm2
  audio\dr_wav\drwav_s32_to_f32(input_pOut input_pIn input_sampleCount)
  ```

  **Implementation in header:** [dr_wav.h:7664](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-7664) · [LMX adapter: audio.lm2:4426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4426)

  Source: [dr_wav.h:1187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1187) · [LMX adapter: audio.lm2:4426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4426) · [dr_wav.h:1188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1188) · [LMX adapter: audio.lm2:4426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4426)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_5455c8aeab8280ee).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1188 (dr_wav: drwav_s32_to_f32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1188) · [LMX adapter: audio.lm2:4426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4426)

- [`audio\drwav_s32_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L4046)

  Low-level function for converting signed 32-bit PCM samples to signed 16-bit PCM samples.

  **Call shape [`drwav_s32_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L4046):**

  ```lm2
  audio\dr_wav\drwav_s32_to_s16(input_pOut input_pIn input_sampleCount)
  ```

  **Implementation in header:** [dr_wav.h:7213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-7213) · [LMX adapter: audio.lm2:4037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4037)

  Source: [dr_wav.h:1149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1149) · [LMX adapter: audio.lm2:4037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4037) · [dr_wav.h:1150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1150) · [LMX adapter: audio.lm2:4037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4037)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_10f3c5c600bbb7b1).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1150 (dr_wav: drwav_s32_to_s16)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1150) · [LMX adapter: audio.lm2:4037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4037)

- [`audio\drwav_seek_to_pcm_frame`](../../docs/core_catalog/bindings/audio.lm2#L3829)

  Seeks to the given PCM frame.

  **Call shape [`drwav_seek_to_pcm_frame`](../../docs/core_catalog/bindings/audio.lm2#L3829):**

  ```lm2
  audio\dr_wav\drwav_seek_to_pcm_frame(input_pWav input_targetFrameIndex)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Returns true if successful; false otherwise.

  </details>

  **Implementation in header:** [dr_wav.h:6144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-6144) · [LMX adapter: audio.lm2:3820](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3820)

  Source: [dr_wav.h:1090](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1090) · [LMX adapter: audio.lm2:3820](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3820) · [dr_wav.h:1095](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1095) · [LMX adapter: audio.lm2:3820](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3820)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_820ca0f0465b43c5).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1095 (dr_wav: drwav_seek_to_pcm_frame)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1095) · [LMX adapter: audio.lm2:3820](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3820)

- [`audio\drwav_take_ownership_of_metadata`](../../docs/core_catalog/bindings/audio.lm2#L4581)

  Take ownership of the metadata objects that were allocated via one of the init_with_metadata() function calls. The init_with_metdata functions perform a single heap allocation for this metadata.

  **Call shape [`drwav_take_ownership_of_metadata`](../../docs/core_catalog/bindings/audio.lm2#L4581):**

  ```lm2
  audio\dr_wav\drwav_take_ownership_of_metadata(input_pWav)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Useful if you want the data to persist beyond the lifetime of the drwav object.

  You must free the data returned from this function using drwav_free().

  </details>

  **Implementation in header:** [dr_wav.h:4042](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-4042) · [LMX adapter: audio.lm2:4574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4574)

  Source: [dr_wav.h:1040](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1040) · [LMX adapter: audio.lm2:4574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4574) · [dr_wav.h:1047](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1047) · [LMX adapter: audio.lm2:4574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4574)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_4871cdaee08a9380).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1047 (dr_wav: drwav_take_ownership_of_metadata)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1047) · [LMX adapter: audio.lm2:4574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4574)

- [`audio\drwav_u8_to_f32`](../../docs/core_catalog/bindings/audio.lm2#L4474)

  Low-level function for converting unsigned 8-bit PCM samples to IEEE 32-bit floating point samples.

  **Call shape [`drwav_u8_to_f32`](../../docs/core_catalog/bindings/audio.lm2#L4474):**

  ```lm2
  audio\dr_wav\drwav_u8_to_f32(input_pOut input_pIn input_sampleCount)
  ```

  **Implementation in header:** [dr_wav.h:7625](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-7625) · [LMX adapter: audio.lm2:4440](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4440)

  Source: [dr_wav.h:1178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1178) · [LMX adapter: audio.lm2:4440](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4440) · [dr_wav.h:1179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1179) · [LMX adapter: audio.lm2:4440](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4440)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_f698380d4dca2a05).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1179 (dr_wav: drwav_u8_to_f32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1179) · [LMX adapter: audio.lm2:4440](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4440)

- [`audio\drwav_u8_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L4085)

  Low-level function for converting unsigned 8-bit PCM samples to signed 16-bit PCM samples.

  **Call shape [`drwav_u8_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L4085):**

  ```lm2
  audio\dr_wav\drwav_u8_to_s16(input_pOut input_pIn input_sampleCount)
  ```

  **Implementation in header:** [dr_wav.h:7184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-7184) · [LMX adapter: audio.lm2:4051](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4051)

  Source: [dr_wav.h:1143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1143) · [LMX adapter: audio.lm2:4051](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4051) · [dr_wav.h:1144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1144) · [LMX adapter: audio.lm2:4051](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4051)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_409274b761970e24).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1144 (dr_wav: drwav_u8_to_s16)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1144) · [LMX adapter: audio.lm2:4051](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4051)

- [`audio\drwav_u8_to_s32`](../../docs/core_catalog/bindings/audio.lm2#L4166)

  Low-level function for converting unsigned 8-bit PCM samples to signed 32-bit PCM samples.

  **Call shape [`drwav_u8_to_s32`](../../docs/core_catalog/bindings/audio.lm2#L4166):**

  ```lm2
  audio\dr_wav\drwav_u8_to_s32(input_pOut input_pIn input_sampleCount)
  ```

  **Implementation in header:** [dr_wav.h:8064](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-8064) · [LMX adapter: audio.lm2:4132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4132)

  Source: [dr_wav.h:1213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1213) · [LMX adapter: audio.lm2:4132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4132) · [dr_wav.h:1214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1214) · [LMX adapter: audio.lm2:4132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4132)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_678a7efe1fc214b3).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1214 (dr_wav: drwav_u8_to_s32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1214) · [LMX adapter: audio.lm2:4132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4132)

- [`audio\drwav_uninit`](../../docs/core_catalog/bindings/audio.lm2#L4570)

  Uninitializes the given drwav object.

  **Call shape [`drwav_uninit`](../../docs/core_catalog/bindings/audio.lm2#L4570):**

  ```lm2
  audio\dr_wav\drwav_uninit(input_pWav)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Use this only for objects initialized with drwav_init*() functions (drwav_init(), drwav_init_ex(), drwav_init_write(), drwav_init_write_sequential()).

  </details>

  **Implementation in header:** [dr_wav.h:5903](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-5903) · [LMX adapter: audio.lm2:4564](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4564)

  Source: [dr_wav.h:1049](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1049) · [LMX adapter: audio.lm2:4564](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4564) · [dr_wav.h:1054](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1054) · [LMX adapter: audio.lm2:4564](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4564)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_ca3865903a08d756).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1054 (dr_wav: drwav_uninit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1054) · [LMX adapter: audio.lm2:4564](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4564)

- [`audio\drwav_version`](../../docs/core_catalog/bindings/audio.lm2#L4595)

  Flags to pass into drwav_init_ex(), etc.

  **Call shape [`drwav_version`](../../docs/core_catalog/bindings/audio.lm2#L4595):**

  ```lm2
  audio\dr_wav\drwav_version(input_pMajor input_pMinor input_pRevision)
  ```

  **Implementation in header:** [dr_wav.h:1492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1492) · [LMX adapter: audio.lm2:4586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4586)

  Source: [dr_wav.h:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-290) · [LMX adapter: audio.lm2:4586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4586) · [dr_wav.h:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-294) · [LMX adapter: audio.lm2:4586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4586)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_4fc665aa28ce59d9).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:294 (dr_wav: drwav_version)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-294) · [LMX adapter: audio.lm2:4586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4586)

- [`audio\drwav_version_string`](../../docs/core_catalog/bindings/audio.lm2#L4483)

  **Call shape [`drwav_version_string`](../../docs/core_catalog/bindings/audio.lm2#L4483):**

  ```lm2
  audio\dr_wav\drwav_version_string()
  ```

  **Implementation in header:** [dr_wav.h:1507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1507) · [LMX adapter: audio.lm2:4478](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4478)

  Source: [dr_wav.h:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-295) · [LMX adapter: audio.lm2:4478](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4478)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_79e3a0ca719132df).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:295 (dr_wav: drwav_version_string)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-295) · [LMX adapter: audio.lm2:4478](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4478)

<a id="example-capi_019ad58396e9b129"></a>
#### LMX example · `drwav_bytes_to_s16`

The two bytes of a WAV sample are stored low byte first. Read hexadecimal bytes `34 12`.

```lm2
WaveSample:
    const: @audio\dr_wav\drwav_uint8: bytes
    return: audio\dr_wav\drwav_int16
    run:
        return: audio\dr_wav\drwav_bytes_to_s16(bytes)
```

The result is `0x1234`, or 4660, in a signed 16-bit sample.

[`drwav_bytes_to_s16`](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_019ad58396e9b129) · [Reference inputs](../../docs/core_catalog/bindings/media_dr_wav.help.lm2#L46) · [Call check](../../docs/core_catalog/bindings/media_dr_wav.help.lm2#L59)

**Practical examples**

- [Write and read four WAV samples](../../docs/core_catalog/bindings/help/media_dr_wav.md#scenario-more_systems_wav_memory)

<a id="family-audio-file"></a>
### Files and virtual I/O

| Arguments | Meaning and use |
| --- | --- |
| `pVFS`, `file`, `pFile`, `pFilePath`, `openMode` | Virtual I/O interface, open file or handle destination, path and opening mode. |
| `pDst`, `pSrc`, `sizeInBytes`, `pBytesRead`, `pBytesWritten` | Read/write buffer, requested byte count and actual bytes transferred. |
| `offset`, `origin`, `pCursor` | Byte offset, seek origin and destination for the current position. |
| `ppData`, `pSize`, `pInfo` | Whole-file read result and size, or file information. |

- [`audio\ma_default_vfs_init`](../../docs/core_catalog/bindings/audio.lm2#L47281)

  **Call shape [`ma_default_vfs_init`](../../docs/core_catalog/bindings/audio.lm2#L47281):**

  ```lm2
  audio\miniaudio\ma_default_vfs_init(input_pVFS input_pAllocationCallbacks)
  ```

  **Implementation in header:** [miniaudio.h:61959](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-61959) · [LMX adapter: audio.lm2:47272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47272)

  Source: [miniaudio.h:9927](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-9927) · [LMX adapter: audio.lm2:47272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47272) · [miniaudio.h:4379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4379) · [LMX adapter: audio.lm2:47272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47272)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_78b66bd9d107d0c0).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_vfs_close`](../../docs/core_catalog/bindings/audio.lm2#L52011)

  **Call shape [`ma_vfs_close`](../../docs/core_catalog/bindings/audio.lm2#L52011):**

  ```lm2
  audio\miniaudio\ma_vfs_close(input_pVFS input_file)
  ```

  <a id="worked-capi_deea74e2c4b8925c"></a>
  **LMX example · `ma_vfs_close`**

  The last audio block has been read. Close the file through the same virtual filesystem that opened it.

  ```lm2
  CloseTrack:
      @audio\miniaudio\ma_vfs: filesystem
      audio\miniaudio\ma_vfs_file: file
      return: audio\miniaudio\ma_result
      run:
          return: audio\miniaudio\ma_vfs_close(filesystem file)
  ```

  Status 0 means success. The closed file must no longer be passed to a read operation.

  **Implementation in header:** [miniaudio.h:61150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-61150) · [LMX adapter: audio.lm2:52003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52003)

  Source: [miniaudio.h:9913](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-9913) · [LMX adapter: audio.lm2:52003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52003) · [miniaudio.h:61150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-61150) · [LMX adapter: audio.lm2:52003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52003)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_deea74e2c4b8925c).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_vfs_info`](../../docs/core_catalog/bindings/audio.lm2#L52081)

  **Call shape [`ma_vfs_info`](../../docs/core_catalog/bindings/audio.lm2#L52081):**

  ```lm2
  audio\miniaudio\ma_vfs_info(input_pVFS input_file input_pInfo)
  ```

  **Implementation in header:** [miniaudio.h:61251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-61251) · [LMX adapter: audio.lm2:52071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52071)

  Source: [miniaudio.h:9918](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-9918) · [LMX adapter: audio.lm2:52071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52071) · [miniaudio.h:61251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-61251) · [LMX adapter: audio.lm2:52071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52071)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_f05222c598e35c8f).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_vfs_open`](../../docs/core_catalog/bindings/audio.lm2#L51859)

  **Call shape [`ma_vfs_open`](../../docs/core_catalog/bindings/audio.lm2#L51859):**

  ```lm2
  audio\miniaudio\ma_vfs_open(input_pVFS input_pFilePath input_openMode input_pFile)
  ```

  **Implementation in header:** [miniaudio.h:61108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-61108) · [LMX adapter: audio.lm2:51846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51846)

  Source: [miniaudio.h:9911](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-9911) · [LMX adapter: audio.lm2:51846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51846) · [miniaudio.h:61108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-61108) · [LMX adapter: audio.lm2:51846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51846)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_0bd70dd418dcc516).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_vfs_open_and_read_file`](../../docs/core_catalog/bindings/audio.lm2#L51941)

  **Call shape [`ma_vfs_open_and_read_file`](../../docs/core_catalog/bindings/audio.lm2#L51941):**

  ```lm2
  audio\miniaudio\ma_vfs_open_and_read_file(input_pVFS input_pFilePath input_ppData input_pSize input_pAllocationCallbacks)
  ```

  **Implementation in header:** [miniaudio.h:62116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-62116) · [LMX adapter: audio.lm2:51926](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51926)

  Source: [miniaudio.h:9919](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-9919) · [LMX adapter: audio.lm2:51926](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51926) · [miniaudio.h:4379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4379) · [LMX adapter: audio.lm2:51926](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51926)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_77ce59f72ce1ad2b).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_vfs_open_w`](../../docs/core_catalog/bindings/audio.lm2#L51959)

  **Call shape [`ma_vfs_open_w`](../../docs/core_catalog/bindings/audio.lm2#L51959):**

  ```lm2
  audio\miniaudio\ma_vfs_open_w(input_pVFS input_pFilePath input_openMode input_pFile)
  ```

  **Implementation in header:** [miniaudio.h:61129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-61129) · [LMX adapter: audio.lm2:51946](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51946)

  Source: [miniaudio.h:9912](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-9912) · [LMX adapter: audio.lm2:51946](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51946) · [miniaudio.h:61129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-61129) · [LMX adapter: audio.lm2:51946](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51946)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_9abf3cec4a6c7ab9).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_vfs_read`](../../docs/core_catalog/bindings/audio.lm2#L52066)

  **Call shape [`ma_vfs_read`](../../docs/core_catalog/bindings/audio.lm2#L52066):**

  ```lm2
  audio\miniaudio\ma_vfs_read(input_pVFS input_file input_pDst input_sizeInBytes input_pBytesRead)
  ```

  **Implementation in header:** [miniaudio.h:61165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-61165) · [LMX adapter: audio.lm2:52052](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52052)

  Source: [miniaudio.h:9914](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-9914) · [LMX adapter: audio.lm2:52052](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52052) · [miniaudio.h:61165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-61165) · [LMX adapter: audio.lm2:52052](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52052)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_c3bc5073b5bff6e5).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_vfs_seek`](../../docs/core_catalog/bindings/audio.lm2#L52047)

  **Call shape [`ma_vfs_seek`](../../docs/core_catalog/bindings/audio.lm2#L52047):**

  ```lm2
  audio\miniaudio\ma_vfs_seek(input_pVFS input_file input_offset input_origin)
  ```

  **Implementation in header:** [miniaudio.h:61215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-61215) · [LMX adapter: audio.lm2:52035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52035)

  Source: [miniaudio.h:9916](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-9916) · [LMX adapter: audio.lm2:52035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52035) · [miniaudio.h:61215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-61215) · [LMX adapter: audio.lm2:52035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52035)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_e35fceaaf42b58c0).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_vfs_tell`](../../docs/core_catalog/bindings/audio.lm2#L52096)

  **Call shape [`ma_vfs_tell`](../../docs/core_catalog/bindings/audio.lm2#L52096):**

  ```lm2
  audio\miniaudio\ma_vfs_tell(input_pVFS input_file input_pCursor)
  ```

  **Implementation in header:** [miniaudio.h:61230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-61230) · [LMX adapter: audio.lm2:52086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52086)

  Source: [miniaudio.h:9917](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-9917) · [LMX adapter: audio.lm2:52086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52086) · [miniaudio.h:61230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-61230) · [LMX adapter: audio.lm2:52086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52086)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_98263fe2cefc4ba3).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_vfs_write`](../../docs/core_catalog/bindings/audio.lm2#L52030)

  **Call shape [`ma_vfs_write`](../../docs/core_catalog/bindings/audio.lm2#L52030):**

  ```lm2
  audio\miniaudio\ma_vfs_write(input_pVFS input_file input_pSrc input_sizeInBytes input_pBytesWritten)
  ```

  **Implementation in header:** [miniaudio.h:61196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-61196) · [LMX adapter: audio.lm2:52016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52016)

  Source: [miniaudio.h:9915](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-9915) · [LMX adapter: audio.lm2:52016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52016) · [miniaudio.h:61196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-61196) · [LMX adapter: audio.lm2:52016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52016)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_3774d5b3b896801e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

[All operator groups](../operators.en.md) · [Audio](audio.en.md)
