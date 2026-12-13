# Files, containers and seeking

Files, containers and seeking — the dr_wav and miniaudio libraries.

[All operator groups](../operators.en.md) · [Audio](audio.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `audio`.

The file interface manages a container and read position. Audio lengths and positions are often measured in PCM frames; byte operations address the container itself. Close an open file when reading or writing is complete.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| dr_wav | [Help](../../docs/core_catalog/bindings/media_dr_wav.help.lm2) · [Example](../../docs/core_catalog/bindings/help/media_dr_wav.md#example) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L3016) | Read and write WAV audio and convert packed sample bytes independently of host byte order. |
| miniaudio | [Help](../../docs/core_catalog/bindings/media_miniaudio.help.lm2) · [Example](../../docs/core_catalog/bindings/help/media_miniaudio.md#example) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L40562) | Create audio devices and process PCM with explicit ownership; scalar gain conversion needs no audio device. |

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

- [`audio\drwav_alaw_to_f32`](../../docs/core_catalog/bindings/audio.lm2#L4551)

  Low-level function for converting A-law samples to IEEE 32-bit floating point samples.

  **Call shape [`drwav_alaw_to_f32`](../../docs/core_catalog/bindings/audio.lm2#L4551):**

  ```lm2
  audio\dr_wav\drwav_alaw_to_f32(input_pOut input_pIn input_sampleCount)
  ```

  **Implementation in header:** [dr_wav.h:7689](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-7689) · [LMX adapter: audio.lm2:4542](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4542)

  Source: [dr_wav.h:1193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1193) · [LMX adapter: audio.lm2:4542](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4542) · [dr_wav.h:1194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1194) · [LMX adapter: audio.lm2:4542](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4542)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_50ba181697b2e286).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1194 (dr_wav: drwav_alaw_to_f32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1194) · [LMX adapter: audio.lm2:4542](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4542)

- [`audio\drwav_alaw_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L4162)

  Low-level function for converting A-law samples to signed 16-bit PCM samples.

  **Call shape [`drwav_alaw_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L4162):**

  ```lm2
  audio\dr_wav\drwav_alaw_to_s16(input_pOut input_pIn input_sampleCount)
  ```

  **Implementation in header:** [dr_wav.h:7258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-7258) · [LMX adapter: audio.lm2:4153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4153)

  Source: [dr_wav.h:1158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1158) · [LMX adapter: audio.lm2:4153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4153) · [dr_wav.h:1159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1159) · [LMX adapter: audio.lm2:4153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4153)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_ab16f5d45c205097).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1159 (dr_wav: drwav_alaw_to_s16)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1159) · [LMX adapter: audio.lm2:4153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4153)

- [`audio\drwav_alaw_to_s32`](../../docs/core_catalog/bindings/audio.lm2#L4243)

  Low-level function for converting A-law samples to signed 32-bit PCM samples.

  **Call shape [`drwav_alaw_to_s32`](../../docs/core_catalog/bindings/audio.lm2#L4243):**

  ```lm2
  audio\dr_wav\drwav_alaw_to_s32(input_pOut input_pIn input_sampleCount)
  ```

  **Implementation in header:** [dr_wav.h:8137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-8137) · [LMX adapter: audio.lm2:4234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4234)

  Source: [dr_wav.h:1228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1228) · [LMX adapter: audio.lm2:4234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4234) · [dr_wav.h:1229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1229) · [LMX adapter: audio.lm2:4234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4234)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_f88f3b8907790d75).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1229 (dr_wav: drwav_alaw_to_s32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1229) · [LMX adapter: audio.lm2:4234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4234)

- [`audio\drwav_bytes_to_f32`](../../docs/core_catalog/bindings/audio.lm2#L4661)

  **Call shape [`drwav_bytes_to_f32`](../../docs/core_catalog/bindings/audio.lm2#L4661):**

  ```lm2
  audio\dr_wav\drwav_bytes_to_f32(input_data)
  ```

  **Implementation in header:** [dr_wav.h:8594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-8594) · [LMX adapter: audio.lm2:4656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4656)

  Source: [dr_wav.h:1337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1337) · [LMX adapter: audio.lm2:4656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4656) · [dr_wav.h:1330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1330) · [LMX adapter: audio.lm2:4656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4656)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_a879fc2356f232b2).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1337 (dr_wav: drwav_bytes_to_f32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1337) · [LMX adapter: audio.lm2:4656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4656)

- [`audio\drwav_bytes_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L4606)

  **Call shape [`drwav_bytes_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L4606):**

  ```lm2
  audio\dr_wav\drwav_bytes_to_s16(input_data)
  ```

  **Implementation in header:** [dr_wav.h:8584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-8584) · [LMX adapter: audio.lm2:4601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4601)

  Source: [dr_wav.h:1332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1332) · [LMX adapter: audio.lm2:4601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4601) · [dr_wav.h:1330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1330) · [LMX adapter: audio.lm2:4601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4601)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_019ad58396e9b129).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1332 (dr_wav: drwav_bytes_to_s16)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1332) · [LMX adapter: audio.lm2:4601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4601)

- [`audio\drwav_bytes_to_s32`](../../docs/core_catalog/bindings/audio.lm2#L4615)

  **Call shape [`drwav_bytes_to_s32`](../../docs/core_catalog/bindings/audio.lm2#L4615):**

  ```lm2
  audio\dr_wav\drwav_bytes_to_s32(input_data)
  ```

  **Implementation in header:** [dr_wav.h:8605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-8605) · [LMX adapter: audio.lm2:4610](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4610)

  Source: [dr_wav.h:1334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1334) · [LMX adapter: audio.lm2:4610](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4610) · [dr_wav.h:1330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1330) · [LMX adapter: audio.lm2:4610](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4610)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_d3ac8e0380cf3b81).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1334 (dr_wav: drwav_bytes_to_s32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1334) · [LMX adapter: audio.lm2:4610](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4610)

- [`audio\drwav_bytes_to_s64`](../../docs/core_catalog/bindings/audio.lm2#L4624)

  **Call shape [`drwav_bytes_to_s64`](../../docs/core_catalog/bindings/audio.lm2#L4624):**

  ```lm2
  audio\dr_wav\drwav_bytes_to_s64(input_data)
  ```

  **Implementation in header:** [dr_wav.h:8617](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-8617) · [LMX adapter: audio.lm2:4619](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4619)

  Source: [dr_wav.h:1336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1336) · [LMX adapter: audio.lm2:4619](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4619) · [dr_wav.h:1330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1330) · [LMX adapter: audio.lm2:4619](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4619)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_282be5d5b487e620).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1336 (dr_wav: drwav_bytes_to_s64)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1336) · [LMX adapter: audio.lm2:4619](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4619)

- [`audio\drwav_bytes_to_u16`](../../docs/core_catalog/bindings/audio.lm2#L4634)

  Converts bytes from a wav stream to a sized type of native endian.

  **Call shape [`drwav_bytes_to_u16`](../../docs/core_catalog/bindings/audio.lm2#L4634):**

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

  **Implementation in header:** [dr_wav.h:8579](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-8579) · [LMX adapter: audio.lm2:4628](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4628)

  Source: [dr_wav.h:1330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1330) · [LMX adapter: audio.lm2:4628](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4628) · [dr_wav.h:1331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1331) · [LMX adapter: audio.lm2:4628](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4628)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_2a94760335a88863).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1331 (dr_wav: drwav_bytes_to_u16)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1331) · [LMX adapter: audio.lm2:4628](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4628)

- [`audio\drwav_bytes_to_u32`](../../docs/core_catalog/bindings/audio.lm2#L4643)

  **Call shape [`drwav_bytes_to_u32`](../../docs/core_catalog/bindings/audio.lm2#L4643):**

  ```lm2
  audio\dr_wav\drwav_bytes_to_u32(input_data)
  ```

  **Implementation in header:** [dr_wav.h:8589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-8589) · [LMX adapter: audio.lm2:4638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4638)

  Source: [dr_wav.h:1333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1333) · [LMX adapter: audio.lm2:4638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4638) · [dr_wav.h:1330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1330) · [LMX adapter: audio.lm2:4638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4638)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_b21078314434359a).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1333 (dr_wav: drwav_bytes_to_u32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1333) · [LMX adapter: audio.lm2:4638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4638)

- [`audio\drwav_bytes_to_u64`](../../docs/core_catalog/bindings/audio.lm2#L4652)

  **Call shape [`drwav_bytes_to_u64`](../../docs/core_catalog/bindings/audio.lm2#L4652):**

  ```lm2
  audio\dr_wav\drwav_bytes_to_u64(input_data)
  ```

  **Implementation in header:** [dr_wav.h:8610](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-8610) · [LMX adapter: audio.lm2:4647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4647)

  Source: [dr_wav.h:1335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1335) · [LMX adapter: audio.lm2:4647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4647) · [dr_wav.h:1330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1330) · [LMX adapter: audio.lm2:4647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4647)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_a30e011ce2be5874).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1335 (dr_wav: drwav_bytes_to_u64)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1335) · [LMX adapter: audio.lm2:4647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4647)

- [`audio\drwav_f32_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L4134)

  Low-level function for converting IEEE 32-bit floating point samples to signed 16-bit PCM samples.

  **Call shape [`drwav_f32_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L4134):**

  ```lm2
  audio\dr_wav\drwav_f32_to_s16(input_pOut input_pIn input_sampleCount)
  ```

  **Implementation in header:** [dr_wav.h:7224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-7224) · [LMX adapter: audio.lm2:4125](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4125)

  Source: [dr_wav.h:1152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1152) · [LMX adapter: audio.lm2:4125](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4125) · [dr_wav.h:1153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1153) · [LMX adapter: audio.lm2:4125](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4125)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_5cb3d4533bf79bda).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1153 (dr_wav: drwav_f32_to_s16)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1153) · [LMX adapter: audio.lm2:4125](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4125)

- [`audio\drwav_f32_to_s32`](../../docs/core_catalog/bindings/audio.lm2#L4215)

  Low-level function for converting IEEE 32-bit floating point samples to signed 32-bit PCM samples.

  **Call shape [`drwav_f32_to_s32`](../../docs/core_catalog/bindings/audio.lm2#L4215):**

  ```lm2
  audio\dr_wav\drwav_f32_to_s32(input_pOut input_pIn input_sampleCount)
  ```

  **Implementation in header:** [dr_wav.h:8103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-8103) · [LMX adapter: audio.lm2:4206](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4206)

  Source: [dr_wav.h:1222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1222) · [LMX adapter: audio.lm2:4206](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4206) · [dr_wav.h:1223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1223) · [LMX adapter: audio.lm2:4206](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4206)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_57774f7e9170ec67).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1223 (dr_wav: drwav_f32_to_s32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1223) · [LMX adapter: audio.lm2:4206](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4206)

- [`audio\drwav_f64_to_f32`](../../docs/core_catalog/bindings/audio.lm2#L4509)

  Low-level function for converting IEEE 64-bit floating point samples to IEEE 32-bit floating point samples.

  **Call shape [`drwav_f64_to_f32`](../../docs/core_catalog/bindings/audio.lm2#L4509):**

  ```lm2
  audio\dr_wav\drwav_f64_to_f32(input_pOut input_pIn input_sampleCount)
  ```

  **Implementation in header:** [dr_wav.h:7676](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-7676) · [LMX adapter: audio.lm2:4500](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4500)

  Source: [dr_wav.h:1190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1190) · [LMX adapter: audio.lm2:4500](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4500) · [dr_wav.h:1191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1191) · [LMX adapter: audio.lm2:4500](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4500)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_489b6061adc0fe7f).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1191 (dr_wav: drwav_f64_to_f32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1191) · [LMX adapter: audio.lm2:4500](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4500)

- [`audio\drwav_f64_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L4120)

  Low-level function for converting IEEE 64-bit floating point samples to signed 16-bit PCM samples.

  **Call shape [`drwav_f64_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L4120):**

  ```lm2
  audio\dr_wav\drwav_f64_to_s16(input_pOut input_pIn input_sampleCount)
  ```

  **Implementation in header:** [dr_wav.h:7241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-7241) · [LMX adapter: audio.lm2:4111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4111)

  Source: [dr_wav.h:1155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1155) · [LMX adapter: audio.lm2:4111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4111) · [dr_wav.h:1156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1156) · [LMX adapter: audio.lm2:4111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4111)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_68c40252bc7395a7).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1156 (dr_wav: drwav_f64_to_s16)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1156) · [LMX adapter: audio.lm2:4111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4111)

- [`audio\drwav_f64_to_s32`](../../docs/core_catalog/bindings/audio.lm2#L4201)

  Low-level function for converting IEEE 64-bit floating point samples to signed 32-bit PCM samples.

  **Call shape [`drwav_f64_to_s32`](../../docs/core_catalog/bindings/audio.lm2#L4201):**

  ```lm2
  audio\dr_wav\drwav_f64_to_s32(input_pOut input_pIn input_sampleCount)
  ```

  **Implementation in header:** [dr_wav.h:8120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-8120) · [LMX adapter: audio.lm2:4192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4192)

  Source: [dr_wav.h:1225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1225) · [LMX adapter: audio.lm2:4192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4192) · [dr_wav.h:1226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1226) · [LMX adapter: audio.lm2:4192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4192)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_d1769036ef2fabe2).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1226 (dr_wav: drwav_f64_to_s32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1226) · [LMX adapter: audio.lm2:4192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4192)

- [`audio\drwav_fmt_get_format`](../../docs/core_catalog/bindings/audio.lm2#L4596)

  **Call shape [`drwav_fmt_get_format`](../../docs/core_catalog/bindings/audio.lm2#L4596):**

  ```lm2
  audio\dr_wav\drwav_fmt_get_format(input_pFMT)
  ```

  **Implementation in header:** [dr_wav.h:3157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-3157) · [LMX adapter: audio.lm2:4590](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4590)

  Source: [dr_wav.h:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-381) · [LMX adapter: audio.lm2:4590](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4590) · [dr_wav.h:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-381) · [LMX adapter: audio.lm2:4590](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4590)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_889c7ea4839bccac).

  **Further reading:** [DevDocs: Formatted output (related C reference)](https://devdocs.io/c/io/fprintf) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:381 (dr_wav: drwav_fmt_get_format)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-381) · [LMX adapter: audio.lm2:4590](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4590)

- [`audio\drwav_fourcc_equal`](../../docs/core_catalog/bindings/audio.lm2#L3542)

  Compares a four-character-code for the purpose of checking the type of a RIFF chunk.

  **Call shape [`drwav_fourcc_equal`](../../docs/core_catalog/bindings/audio.lm2#L3542):**

  ```lm2
  audio\dr_wav\drwav_fourcc_equal(input_a input_b)
  ```

  **Implementation in header:** [dr_wav.h:8635](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-8635) · [LMX adapter: audio.lm2:3534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3534)

  Source: [dr_wav.h:1342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1342) · [LMX adapter: audio.lm2:3534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3534) · [dr_wav.h:1343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1343) · [LMX adapter: audio.lm2:3534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3534)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_001fdb51ec9c13d9).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1343 (dr_wav: drwav_fourcc_equal)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1343) · [LMX adapter: audio.lm2:3534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3534)

- [`audio\drwav_free`](../../docs/core_catalog/bindings/audio.lm2#L3508)

  Frees data that was allocated internally by dr_wav.

  **Call shape [`drwav_free`](../../docs/core_catalog/bindings/audio.lm2#L3508):**

  ```lm2
  audio\dr_wav\drwav_free(input_p input_pAllocationCallbacks)
  ```

  **Implementation in header:** [dr_wav.h:8570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-8570) · [LMX adapter: audio.lm2:3500](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3500)

  Source: [dr_wav.h:1327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1327) · [LMX adapter: audio.lm2:3500](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3500) · [dr_wav.h:1328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1328) · [LMX adapter: audio.lm2:3500](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3500)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_4a4b1f85831acf7e).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1328 (dr_wav: drwav_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1328) · [LMX adapter: audio.lm2:3500](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3500)

- [`audio\drwav_get_cursor_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L4383)

  Retrieves the current read position in pcm frames.

  **Call shape [`drwav_get_cursor_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L4383):**

  ```lm2
  audio\dr_wav\drwav_get_cursor_in_pcm_frames(input_pWav input_pCursor)
  ```

  **Implementation in header:** [dr_wav.h:6252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-6252) · [LMX adapter: audio.lm2:4374](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4374)

  Source: [dr_wav.h:1097](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1097) · [LMX adapter: audio.lm2:4374](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4374) · [dr_wav.h:1100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1100) · [LMX adapter: audio.lm2:4374](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4374)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_68d4c98938a7aa04).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1100 (dr_wav: drwav_get_cursor_in_pcm_frames)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1100) · [LMX adapter: audio.lm2:4374](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4374)

- [`audio\drwav_get_length_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L4395)

  Retrieves the length of the file.

  **Call shape [`drwav_get_length_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L4395):**

  ```lm2
  audio\dr_wav\drwav_get_length_in_pcm_frames(input_pWav input_pLength)
  ```

  **Implementation in header:** [dr_wav.h:6269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-6269) · [LMX adapter: audio.lm2:4387](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4387)

  Source: [dr_wav.h:1102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1102) · [LMX adapter: audio.lm2:4387](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4387) · [dr_wav.h:1105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1105) · [LMX adapter: audio.lm2:4387](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4387)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_f215a85078f5a346).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1105 (dr_wav: drwav_get_length_in_pcm_frames)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1105) · [LMX adapter: audio.lm2:4387](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4387)

- [`audio\drwav_guid_equal`](../../docs/core_catalog/bindings/audio.lm2#L3026)

  Compares a GUID for the purpose of checking the type of a Wave64 chunk.

  **Call shape [`drwav_guid_equal`](../../docs/core_catalog/bindings/audio.lm2#L3026):**

  ```lm2
  audio\dr_wav\drwav_guid_equal(input_a input_b)
  ```

  **Implementation in header:** [dr_wav.h:8623](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-8623) · [LMX adapter: audio.lm2:3019](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3019)

  Source: [dr_wav.h:1339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1339) · [LMX adapter: audio.lm2:3019](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3019) · [dr_wav.h:1340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1340) · [LMX adapter: audio.lm2:3019](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3019)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_38e735d69d31ee59).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1340 (dr_wav: drwav_guid_equal)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1340) · [LMX adapter: audio.lm2:3019](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3019)

- [`audio\drwav_init`](../../docs/core_catalog/bindings/audio.lm2#L3917)

  Initializes a pre-allocated drwav object for reading.

  **Call shape [`drwav_init`](../../docs/core_catalog/bindings/audio.lm2#L3917):**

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

  **Implementation in header:** [dr_wav.h:4019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-4019) · [LMX adapter: audio.lm2:3898](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3898)

  Source: [dr_wav.h:967](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-967) · [LMX adapter: audio.lm2:3898](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3898) · [dr_wav.h:996](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-996) · [LMX adapter: audio.lm2:3898](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3898)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_bf92eed806b5b001).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:996 (dr_wav: drwav_init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-996) · [LMX adapter: audio.lm2:3898](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3898)

- [`audio\drwav_init_ex`](../../docs/core_catalog/bindings/audio.lm2#L3867)

  **Call shape [`drwav_init_ex`](../../docs/core_catalog/bindings/audio.lm2#L3867):**

  ```lm2
  audio\dr_wav\drwav_init_ex(input_pWav input_onRead input_onSeek input_onTell input_onChunk input_pReadSeekTellUserData input_pChunkUserData input_flags input_pAllocationCallbacks)
  ```

  **Implementation in header:** [dr_wav.h:4024](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-4024) · [LMX adapter: audio.lm2:3842](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3842)

  Source: [dr_wav.h:997](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-997) · [LMX adapter: audio.lm2:3842](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3842) · [dr_wav.h:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-290) · [LMX adapter: audio.lm2:3842](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3842)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_664a01799b441110).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:997 (dr_wav: drwav_init_ex)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-997) · [LMX adapter: audio.lm2:3842](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3842)

- [`audio\drwav_init_file`](../../docs/core_catalog/bindings/audio.lm2#L3599)

  Helper for initializing a wave file for reading using stdio.

  **Call shape [`drwav_init_file`](../../docs/core_catalog/bindings/audio.lm2#L3599):**

  ```lm2
  audio\dr_wav\drwav_init_file(input_pWav input_filename input_pAllocationCallbacks)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This holds the internal FILE object until drwav_uninit() is called. Keep this in mind if you're caching drwav
  objects because the operating system may restrict the number of file handles an application can have open at
  any given time.

  </details>

  **Implementation in header:** [dr_wav.h:5459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-5459) · [LMX adapter: audio.lm2:3588](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3588)

  Source: [dr_wav.h:1240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1240) · [LMX adapter: audio.lm2:3588](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3588) · [dr_wav.h:1247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1247) · [LMX adapter: audio.lm2:3588](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3588)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_1d78958808f43284).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1247 (dr_wav: drwav_init_file)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1247) · [LMX adapter: audio.lm2:3588](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3588)

- [`audio\drwav_init_file_ex`](../../docs/core_catalog/bindings/audio.lm2#L3565)

  **Call shape [`drwav_init_file_ex`](../../docs/core_catalog/bindings/audio.lm2#L3565):**

  ```lm2
  audio\dr_wav\drwav_init_file_ex(input_pWav input_filename input_onChunk input_pChunkUserData input_flags input_pAllocationCallbacks)
  ```

  **Implementation in header:** [dr_wav.h:5484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-5484) · [LMX adapter: audio.lm2:3547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3547)

  Source: [dr_wav.h:1248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1248) · [LMX adapter: audio.lm2:3547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3547) · [dr_wav.h:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-290) · [LMX adapter: audio.lm2:3547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3547)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_bdb4ba251bae1f39).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1248 (dr_wav: drwav_init_file_ex)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1248) · [LMX adapter: audio.lm2:3547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3547)

- [`audio\drwav_init_file_ex_w`](../../docs/core_catalog/bindings/audio.lm2#L3745)

  **Call shape [`drwav_init_file_ex_w`](../../docs/core_catalog/bindings/audio.lm2#L3745):**

  ```lm2
  audio\dr_wav\drwav_init_file_ex_w(input_pWav input_filename input_onChunk input_pChunkUserData input_flags input_pAllocationCallbacks)
  ```

  **Implementation in header:** [dr_wav.h:5501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-5501) · [LMX adapter: audio.lm2:3727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3727)

  Source: [dr_wav.h:1250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1250) · [LMX adapter: audio.lm2:3727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3727) · [dr_wav.h:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-290) · [LMX adapter: audio.lm2:3727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3727)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_0dbcb2b914e434eb).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1250 (dr_wav: drwav_init_file_ex_w)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1250) · [LMX adapter: audio.lm2:3727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3727)

- [`audio\drwav_init_file_w`](../../docs/core_catalog/bindings/audio.lm2#L3778)

  **Call shape [`drwav_init_file_w`](../../docs/core_catalog/bindings/audio.lm2#L3778):**

  ```lm2
  audio\dr_wav\drwav_init_file_w(input_pWav input_filename input_pAllocationCallbacks)
  ```

  **Implementation in header:** [dr_wav.h:5496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-5496) · [LMX adapter: audio.lm2:3768](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3768)

  Source: [dr_wav.h:1249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1249) · [LMX adapter: audio.lm2:3768](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3768)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_ae6952e90e5b4c19).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1249 (dr_wav: drwav_init_file_w)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1249) · [LMX adapter: audio.lm2:3768](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3768)

- [`audio\drwav_init_file_with_metadata`](../../docs/core_catalog/bindings/audio.lm2#L3583)

  **Call shape [`drwav_init_file_with_metadata`](../../docs/core_catalog/bindings/audio.lm2#L3583):**

  ```lm2
  audio\dr_wav\drwav_init_file_with_metadata(input_pWav input_filename input_flags input_pAllocationCallbacks)
  ```

  **Implementation in header:** [dr_wav.h:5513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-5513) · [LMX adapter: audio.lm2:3570](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3570)

  Source: [dr_wav.h:1251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1251) · [LMX adapter: audio.lm2:3570](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3570) · [dr_wav.h:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-290) · [LMX adapter: audio.lm2:3570](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3570)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_2f4312725931e61f).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1251 (dr_wav: drwav_init_file_with_metadata)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1251) · [LMX adapter: audio.lm2:3570](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3570)

- [`audio\drwav_init_file_with_metadata_w`](../../docs/core_catalog/bindings/audio.lm2#L3763)

  **Call shape [`drwav_init_file_with_metadata_w`](../../docs/core_catalog/bindings/audio.lm2#L3763):**

  ```lm2
  audio\dr_wav\drwav_init_file_with_metadata_w(input_pWav input_filename input_flags input_pAllocationCallbacks)
  ```

  **Implementation in header:** [dr_wav.h:5525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-5525) · [LMX adapter: audio.lm2:3750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3750)

  Source: [dr_wav.h:1252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1252) · [LMX adapter: audio.lm2:3750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3750) · [dr_wav.h:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-290) · [LMX adapter: audio.lm2:3750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3750)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_bc9efb2203fd2538).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1252 (dr_wav: drwav_init_file_with_metadata_w)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1252) · [LMX adapter: audio.lm2:3750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3750)

- [`audio\drwav_init_memory`](../../docs/core_catalog/bindings/audio.lm2#L3722)

  Helper for initializing a loader from a pre-allocated memory buffer.

  **Call shape [`drwav_init_memory`](../../docs/core_catalog/bindings/audio.lm2#L3722):**

  ```lm2
  audio\dr_wav\drwav_init_memory(input_pWav input_data input_dataSize input_pAllocationCallbacks)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This does not create a copy of the data. It is up to the application to ensure the buffer remains valid for
  the lifetime of the drwav object.

  The buffer should contain the contents of the entire wave file, not just the sample data.

  </details>

  **Implementation in header:** [dr_wav.h:5759](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-5759) · [LMX adapter: audio.lm2:3709](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3709)

  Source: [dr_wav.h:1270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1270) · [LMX adapter: audio.lm2:3709](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3709) · [dr_wav.h:1278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1278) · [LMX adapter: audio.lm2:3709](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3709)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_6ed06742887fccb8).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1278 (dr_wav: drwav_init_memory)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1278) · [LMX adapter: audio.lm2:3709](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3709)

- [`audio\drwav_init_memory_ex`](../../docs/core_catalog/bindings/audio.lm2#L3684)

  **Call shape [`drwav_init_memory_ex`](../../docs/core_catalog/bindings/audio.lm2#L3684):**

  ```lm2
  audio\dr_wav\drwav_init_memory_ex(input_pWav input_data input_dataSize input_onChunk input_pChunkUserData input_flags input_pAllocationCallbacks)
  ```

  **Implementation in header:** [dr_wav.h:5764](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-5764) · [LMX adapter: audio.lm2:3664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3664)

  Source: [dr_wav.h:1279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1279) · [LMX adapter: audio.lm2:3664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3664) · [dr_wav.h:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-290) · [LMX adapter: audio.lm2:3664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3664)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_9bb5d557a237e455).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1279 (dr_wav: drwav_init_memory_ex)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1279) · [LMX adapter: audio.lm2:3664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3664)

- [`audio\drwav_init_memory_with_metadata`](../../docs/core_catalog/bindings/audio.lm2#L3704)

  **Call shape [`drwav_init_memory_with_metadata`](../../docs/core_catalog/bindings/audio.lm2#L3704):**

  ```lm2
  audio\dr_wav\drwav_init_memory_with_metadata(input_pWav input_data input_dataSize input_flags input_pAllocationCallbacks)
  ```

  **Implementation in header:** [dr_wav.h:5781](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-5781) · [LMX adapter: audio.lm2:3689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3689)

  Source: [dr_wav.h:1280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1280) · [LMX adapter: audio.lm2:3689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3689) · [dr_wav.h:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-290) · [LMX adapter: audio.lm2:3689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3689)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_f3e6635e89d45395).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1280 (dr_wav: drwav_init_memory_with_metadata)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1280) · [LMX adapter: audio.lm2:3689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3689)

- [`audio\drwav_init_with_metadata`](../../docs/core_catalog/bindings/audio.lm2#L3893)

  **Call shape [`drwav_init_with_metadata`](../../docs/core_catalog/bindings/audio.lm2#L3893):**

  ```lm2
  audio\dr_wav\drwav_init_with_metadata(input_pWav input_onRead input_onSeek input_onTell input_pUserData input_flags input_pAllocationCallbacks)
  ```

  **Implementation in header:** [dr_wav.h:4033](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-4033) · [LMX adapter: audio.lm2:3872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3872)

  Source: [dr_wav.h:998](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-998) · [LMX adapter: audio.lm2:3872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3872) · [dr_wav.h:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-290) · [LMX adapter: audio.lm2:3872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3872)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_a4d5473131f1a8f2).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:998 (dr_wav: drwav_init_with_metadata)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-998) · [LMX adapter: audio.lm2:3872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3872)

- [`audio\drwav_mulaw_to_f32`](../../docs/core_catalog/bindings/audio.lm2#L4559)

  Low-level function for converting u-law samples to IEEE 32-bit floating point samples.

  **Call shape [`drwav_mulaw_to_f32`](../../docs/core_catalog/bindings/audio.lm2#L4559):**

  ```lm2
  audio\dr_wav\drwav_mulaw_to_f32(input_pOut input_pIn input_sampleCount)
  ```

  **Implementation in header:** [dr_wav.h:7702](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-7702) · [LMX adapter: audio.lm2:4542](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4542)

  Source: [dr_wav.h:1196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1196) · [LMX adapter: audio.lm2:4542](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4542) · [dr_wav.h:1197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1197) · [LMX adapter: audio.lm2:4542](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4542)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_d109876f7a7ed32f).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1197 (dr_wav: drwav_mulaw_to_f32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1197) · [LMX adapter: audio.lm2:4542](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4542)

- [`audio\drwav_mulaw_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L4170)

  Low-level function for converting u-law samples to signed 16-bit PCM samples.

  **Call shape [`drwav_mulaw_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L4170):**

  ```lm2
  audio\dr_wav\drwav_mulaw_to_s16(input_pOut input_pIn input_sampleCount)
  ```

  **Implementation in header:** [dr_wav.h:7266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-7266) · [LMX adapter: audio.lm2:4153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4153)

  Source: [dr_wav.h:1161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1161) · [LMX adapter: audio.lm2:4153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4153) · [dr_wav.h:1162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1162) · [LMX adapter: audio.lm2:4153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4153)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_76893a747d24d299).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1162 (dr_wav: drwav_mulaw_to_s16)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1162) · [LMX adapter: audio.lm2:4153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4153)

- [`audio\drwav_mulaw_to_s32`](../../docs/core_catalog/bindings/audio.lm2#L4251)

  Low-level function for converting u-law samples to signed 32-bit PCM samples.

  **Call shape [`drwav_mulaw_to_s32`](../../docs/core_catalog/bindings/audio.lm2#L4251):**

  ```lm2
  audio\dr_wav\drwav_mulaw_to_s32(input_pOut input_pIn input_sampleCount)
  ```

  **Implementation in header:** [dr_wav.h:8150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-8150) · [LMX adapter: audio.lm2:4234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4234)

  Source: [dr_wav.h:1231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1231) · [LMX adapter: audio.lm2:4234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4234) · [dr_wav.h:1232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1232) · [LMX adapter: audio.lm2:4234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4234)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_aa01665184b3d8e7).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1232 (dr_wav: drwav_mulaw_to_s32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1232) · [LMX adapter: audio.lm2:4234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4234)

- [`audio\drwav_s16_to_f32`](../../docs/core_catalog/bindings/audio.lm2#L4523)

  Low-level function for converting signed 16-bit PCM samples to IEEE 32-bit floating point samples.

  **Call shape [`drwav_s16_to_f32`](../../docs/core_catalog/bindings/audio.lm2#L4523):**

  ```lm2
  audio\dr_wav\drwav_s16_to_f32(input_pOut input_pIn input_sampleCount)
  ```

  **Implementation in header:** [dr_wav.h:7638](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-7638) · [LMX adapter: audio.lm2:4514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4514)

  Source: [dr_wav.h:1181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1181) · [LMX adapter: audio.lm2:4514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4514) · [dr_wav.h:1182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1182) · [LMX adapter: audio.lm2:4514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4514)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_ce6ed1c6f5da1a71).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1182 (dr_wav: drwav_s16_to_f32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1182) · [LMX adapter: audio.lm2:4514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4514)

- [`audio\drwav_s16_to_s32`](../../docs/core_catalog/bindings/audio.lm2#L4229)

  Low-level function for converting signed 16-bit PCM samples to signed 32-bit PCM samples.

  **Call shape [`drwav_s16_to_s32`](../../docs/core_catalog/bindings/audio.lm2#L4229):**

  ```lm2
  audio\dr_wav\drwav_s16_to_s32(input_pOut input_pIn input_sampleCount)
  ```

  **Implementation in header:** [dr_wav.h:8077](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-8077) · [LMX adapter: audio.lm2:4220](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4220)

  Source: [dr_wav.h:1216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1216) · [LMX adapter: audio.lm2:4220](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4220) · [dr_wav.h:1217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1217) · [LMX adapter: audio.lm2:4220](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4220)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_ff26cbd7a1b69c77).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1217 (dr_wav: drwav_s16_to_s32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1217) · [LMX adapter: audio.lm2:4220](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4220)

- [`audio\drwav_s24_to_f32`](../../docs/core_catalog/bindings/audio.lm2#L4568)

  Low-level function for converting packed signed 24-bit PCM samples in native byte order to IEEE 32-bit floating point samples.

  **Call shape [`drwav_s24_to_f32`](../../docs/core_catalog/bindings/audio.lm2#L4568):**

  ```lm2
  audio\dr_wav\drwav_s24_to_f32(input_pOut input_pIn input_sampleCount)
  ```

  **Implementation in header:** [dr_wav.h:7651](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-7651) · [LMX adapter: audio.lm2:4542](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4542)

  Source: [dr_wav.h:1184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1184) · [LMX adapter: audio.lm2:4542](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4542) · [dr_wav.h:1185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1185) · [LMX adapter: audio.lm2:4542](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4542)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_d58252c9ef3ae40e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1185 (dr_wav: drwav_s24_to_f32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1185) · [LMX adapter: audio.lm2:4542](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4542)

- [`audio\drwav_s24_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L4179)

  Low-level function for converting packed signed 24-bit PCM samples in native byte order to signed 16-bit PCM samples.

  **Call shape [`drwav_s24_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L4179):**

  ```lm2
  audio\dr_wav\drwav_s24_to_s16(input_pOut input_pIn input_sampleCount)
  ```

  **Implementation in header:** [dr_wav.h:7205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-7205) · [LMX adapter: audio.lm2:4153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4153)

  Source: [dr_wav.h:1146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1146) · [LMX adapter: audio.lm2:4153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4153) · [dr_wav.h:1147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1147) · [LMX adapter: audio.lm2:4153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4153)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_9ad4e033e44ef42a).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1147 (dr_wav: drwav_s24_to_s16)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1147) · [LMX adapter: audio.lm2:4153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4153)

- [`audio\drwav_s24_to_s32`](../../docs/core_catalog/bindings/audio.lm2#L4260)

  Low-level function for converting packed signed 24-bit PCM samples in native byte order to signed 32-bit PCM samples.

  **Call shape [`drwav_s24_to_s32`](../../docs/core_catalog/bindings/audio.lm2#L4260):**

  ```lm2
  audio\dr_wav\drwav_s24_to_s32(input_pOut input_pIn input_sampleCount)
  ```

  **Implementation in header:** [dr_wav.h:8090](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-8090) · [LMX adapter: audio.lm2:4234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4234)

  Source: [dr_wav.h:1219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1219) · [LMX adapter: audio.lm2:4234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4234) · [dr_wav.h:1220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1220) · [LMX adapter: audio.lm2:4234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4234)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_bd1512e94bf85461).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1220 (dr_wav: drwav_s24_to_s32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1220) · [LMX adapter: audio.lm2:4234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4234)

- [`audio\drwav_s32_to_f32`](../../docs/core_catalog/bindings/audio.lm2#L4537)

  Low-level function for converting signed 32-bit PCM samples to IEEE 32-bit floating point samples.

  **Call shape [`drwav_s32_to_f32`](../../docs/core_catalog/bindings/audio.lm2#L4537):**

  ```lm2
  audio\dr_wav\drwav_s32_to_f32(input_pOut input_pIn input_sampleCount)
  ```

  **Implementation in header:** [dr_wav.h:7664](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-7664) · [LMX adapter: audio.lm2:4528](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4528)

  Source: [dr_wav.h:1187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1187) · [LMX adapter: audio.lm2:4528](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4528) · [dr_wav.h:1188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1188) · [LMX adapter: audio.lm2:4528](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4528)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_5455c8aeab8280ee).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1188 (dr_wav: drwav_s32_to_f32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1188) · [LMX adapter: audio.lm2:4528](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4528)

- [`audio\drwav_s32_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L4148)

  Low-level function for converting signed 32-bit PCM samples to signed 16-bit PCM samples.

  **Call shape [`drwav_s32_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L4148):**

  ```lm2
  audio\dr_wav\drwav_s32_to_s16(input_pOut input_pIn input_sampleCount)
  ```

  **Implementation in header:** [dr_wav.h:7213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-7213) · [LMX adapter: audio.lm2:4139](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4139)

  Source: [dr_wav.h:1149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1149) · [LMX adapter: audio.lm2:4139](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4139) · [dr_wav.h:1150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1150) · [LMX adapter: audio.lm2:4139](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4139)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_10f3c5c600bbb7b1).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1150 (dr_wav: drwav_s32_to_s16)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1150) · [LMX adapter: audio.lm2:4139](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4139)

- [`audio\drwav_seek_to_pcm_frame`](../../docs/core_catalog/bindings/audio.lm2#L3931)

  Seeks to the given PCM frame.

  **Call shape [`drwav_seek_to_pcm_frame`](../../docs/core_catalog/bindings/audio.lm2#L3931):**

  ```lm2
  audio\dr_wav\drwav_seek_to_pcm_frame(input_pWav input_targetFrameIndex)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Returns true if successful; false otherwise.

  </details>

  **Implementation in header:** [dr_wav.h:6144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-6144) · [LMX adapter: audio.lm2:3922](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3922)

  Source: [dr_wav.h:1090](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1090) · [LMX adapter: audio.lm2:3922](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3922) · [dr_wav.h:1095](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1095) · [LMX adapter: audio.lm2:3922](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3922)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_820ca0f0465b43c5).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1095 (dr_wav: drwav_seek_to_pcm_frame)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1095) · [LMX adapter: audio.lm2:3922](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-3922)

- [`audio\drwav_take_ownership_of_metadata`](../../docs/core_catalog/bindings/audio.lm2#L4683)

  Take ownership of the metadata objects that were allocated via one of the init_with_metadata() function calls. The init_with_metdata functions perform a single heap allocation for this metadata.

  **Call shape [`drwav_take_ownership_of_metadata`](../../docs/core_catalog/bindings/audio.lm2#L4683):**

  ```lm2
  audio\dr_wav\drwav_take_ownership_of_metadata(input_pWav)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Useful if you want the data to persist beyond the lifetime of the drwav object.

  You must free the data returned from this function using drwav_free().

  </details>

  **Implementation in header:** [dr_wav.h:4042](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-4042) · [LMX adapter: audio.lm2:4676](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4676)

  Source: [dr_wav.h:1040](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1040) · [LMX adapter: audio.lm2:4676](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4676) · [dr_wav.h:1047](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1047) · [LMX adapter: audio.lm2:4676](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4676)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_4871cdaee08a9380).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1047 (dr_wav: drwav_take_ownership_of_metadata)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1047) · [LMX adapter: audio.lm2:4676](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4676)

- [`audio\drwav_u8_to_f32`](../../docs/core_catalog/bindings/audio.lm2#L4576)

  Low-level function for converting unsigned 8-bit PCM samples to IEEE 32-bit floating point samples.

  **Call shape [`drwav_u8_to_f32`](../../docs/core_catalog/bindings/audio.lm2#L4576):**

  ```lm2
  audio\dr_wav\drwav_u8_to_f32(input_pOut input_pIn input_sampleCount)
  ```

  **Implementation in header:** [dr_wav.h:7625](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-7625) · [LMX adapter: audio.lm2:4542](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4542)

  Source: [dr_wav.h:1178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1178) · [LMX adapter: audio.lm2:4542](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4542) · [dr_wav.h:1179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1179) · [LMX adapter: audio.lm2:4542](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4542)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_f698380d4dca2a05).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1179 (dr_wav: drwav_u8_to_f32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1179) · [LMX adapter: audio.lm2:4542](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4542)

- [`audio\drwav_u8_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L4187)

  Low-level function for converting unsigned 8-bit PCM samples to signed 16-bit PCM samples.

  **Call shape [`drwav_u8_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L4187):**

  ```lm2
  audio\dr_wav\drwav_u8_to_s16(input_pOut input_pIn input_sampleCount)
  ```

  **Implementation in header:** [dr_wav.h:7184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-7184) · [LMX adapter: audio.lm2:4153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4153)

  Source: [dr_wav.h:1143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1143) · [LMX adapter: audio.lm2:4153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4153) · [dr_wav.h:1144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1144) · [LMX adapter: audio.lm2:4153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4153)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_409274b761970e24).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1144 (dr_wav: drwav_u8_to_s16)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1144) · [LMX adapter: audio.lm2:4153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4153)

- [`audio\drwav_u8_to_s32`](../../docs/core_catalog/bindings/audio.lm2#L4268)

  Low-level function for converting unsigned 8-bit PCM samples to signed 32-bit PCM samples.

  **Call shape [`drwav_u8_to_s32`](../../docs/core_catalog/bindings/audio.lm2#L4268):**

  ```lm2
  audio\dr_wav\drwav_u8_to_s32(input_pOut input_pIn input_sampleCount)
  ```

  **Implementation in header:** [dr_wav.h:8064](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-8064) · [LMX adapter: audio.lm2:4234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4234)

  Source: [dr_wav.h:1213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1213) · [LMX adapter: audio.lm2:4234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4234) · [dr_wav.h:1214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1214) · [LMX adapter: audio.lm2:4234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4234)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_678a7efe1fc214b3).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1214 (dr_wav: drwav_u8_to_s32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1214) · [LMX adapter: audio.lm2:4234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4234)

- [`audio\drwav_uninit`](../../docs/core_catalog/bindings/audio.lm2#L4672)

  Uninitializes the given drwav object.

  **Call shape [`drwav_uninit`](../../docs/core_catalog/bindings/audio.lm2#L4672):**

  ```lm2
  audio\dr_wav\drwav_uninit(input_pWav)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Use this only for objects initialized with drwav_init*() functions (drwav_init(), drwav_init_ex(), drwav_init_write(), drwav_init_write_sequential()).

  </details>

  **Implementation in header:** [dr_wav.h:5903](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-5903) · [LMX adapter: audio.lm2:4666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4666)

  Source: [dr_wav.h:1049](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1049) · [LMX adapter: audio.lm2:4666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4666) · [dr_wav.h:1054](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1054) · [LMX adapter: audio.lm2:4666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4666)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_ca3865903a08d756).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:1054 (dr_wav: drwav_uninit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1054) · [LMX adapter: audio.lm2:4666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4666)

- [`audio\drwav_version`](../../docs/core_catalog/bindings/audio.lm2#L4695)

  Flags to pass into drwav_init_ex(), etc.

  **Call shape [`drwav_version`](../../docs/core_catalog/bindings/audio.lm2#L4695):**

  ```lm2
  audio\dr_wav\drwav_version(input_pMajor input_pMinor input_pRevision)
  ```

  **Implementation in header:** [dr_wav.h:1492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1492) · [LMX adapter: audio.lm2:4688](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4688)

  Source: [dr_wav.h:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-290) · [LMX adapter: audio.lm2:4688](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4688) · [dr_wav.h:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-294) · [LMX adapter: audio.lm2:4688](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4688)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_4fc665aa28ce59d9).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:294 (dr_wav: drwav_version)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-294) · [LMX adapter: audio.lm2:4688](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4688)

- [`audio\drwav_version_string`](../../docs/core_catalog/bindings/audio.lm2#L4585)

  **Call shape [`drwav_version_string`](../../docs/core_catalog/bindings/audio.lm2#L4585):**

  ```lm2
  audio\dr_wav\drwav_version_string()
  ```

  **Implementation in header:** [dr_wav.h:1507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-1507) · [LMX adapter: audio.lm2:4580](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4580)

  Source: [dr_wav.h:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-295) · [LMX adapter: audio.lm2:4580](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4580)

  [Full method reference](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_79e3a0ca719132df).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: WAV](https://en.wikipedia.org/wiki/WAV) · [C source: dr_wav.h:295 (dr_wav: drwav_version_string)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=en#line-295) · [LMX adapter: audio.lm2:4580](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4580)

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

[`drwav_bytes_to_s16`](../../docs/core_catalog/bindings/help/media_dr_wav.md#method-capi_019ad58396e9b129) · [Reference inputs](../../docs/core_catalog/bindings/media_dr_wav.help.lm2#L52) · [Call check](../../docs/core_catalog/bindings/media_dr_wav.help.lm2#L66)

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

- [`audio\ma_default_vfs_init`](../../docs/core_catalog/bindings/audio.lm2#L47824)

  **Call shape [`ma_default_vfs_init`](../../docs/core_catalog/bindings/audio.lm2#L47824):**

  ```lm2
  audio\miniaudio\ma_default_vfs_init(input_pVFS input_pAllocationCallbacks)
  ```

  **Implementation in header:** [miniaudio.h:61959](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-61959) · [LMX adapter: audio.lm2:47815](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47815)

  Source: [miniaudio.h:9927](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-9927) · [LMX adapter: audio.lm2:47815](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47815) · [miniaudio.h:4379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4379) · [LMX adapter: audio.lm2:47815](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47815)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_78b66bd9d107d0c0).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_vfs_close`](../../docs/core_catalog/bindings/audio.lm2#L52513)

  **Call shape [`ma_vfs_close`](../../docs/core_catalog/bindings/audio.lm2#L52513):**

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

  **Implementation in header:** [miniaudio.h:61150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-61150) · [LMX adapter: audio.lm2:52505](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52505)

  Source: [miniaudio.h:9913](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-9913) · [LMX adapter: audio.lm2:52505](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52505) · [miniaudio.h:61150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-61150) · [LMX adapter: audio.lm2:52505](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52505)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_deea74e2c4b8925c).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_vfs_info`](../../docs/core_catalog/bindings/audio.lm2#L52583)

  **Call shape [`ma_vfs_info`](../../docs/core_catalog/bindings/audio.lm2#L52583):**

  ```lm2
  audio\miniaudio\ma_vfs_info(input_pVFS input_file input_pInfo)
  ```

  **Implementation in header:** [miniaudio.h:61251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-61251) · [LMX adapter: audio.lm2:52573](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52573)

  Source: [miniaudio.h:9918](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-9918) · [LMX adapter: audio.lm2:52573](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52573) · [miniaudio.h:61251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-61251) · [LMX adapter: audio.lm2:52573](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52573)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_f05222c598e35c8f).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_vfs_open`](../../docs/core_catalog/bindings/audio.lm2#L52361)

  **Call shape [`ma_vfs_open`](../../docs/core_catalog/bindings/audio.lm2#L52361):**

  ```lm2
  audio\miniaudio\ma_vfs_open(input_pVFS input_pFilePath input_openMode input_pFile)
  ```

  **Implementation in header:** [miniaudio.h:61108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-61108) · [LMX adapter: audio.lm2:52348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52348)

  Source: [miniaudio.h:9911](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-9911) · [LMX adapter: audio.lm2:52348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52348) · [miniaudio.h:61108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-61108) · [LMX adapter: audio.lm2:52348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52348)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_0bd70dd418dcc516).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_vfs_open_and_read_file`](../../docs/core_catalog/bindings/audio.lm2#L52443)

  **Call shape [`ma_vfs_open_and_read_file`](../../docs/core_catalog/bindings/audio.lm2#L52443):**

  ```lm2
  audio\miniaudio\ma_vfs_open_and_read_file(input_pVFS input_pFilePath input_ppData input_pSize input_pAllocationCallbacks)
  ```

  **Implementation in header:** [miniaudio.h:62116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-62116) · [LMX adapter: audio.lm2:52428](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52428)

  Source: [miniaudio.h:9919](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-9919) · [LMX adapter: audio.lm2:52428](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52428) · [miniaudio.h:4379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4379) · [LMX adapter: audio.lm2:52428](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52428)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_77ce59f72ce1ad2b).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_vfs_open_w`](../../docs/core_catalog/bindings/audio.lm2#L52461)

  **Call shape [`ma_vfs_open_w`](../../docs/core_catalog/bindings/audio.lm2#L52461):**

  ```lm2
  audio\miniaudio\ma_vfs_open_w(input_pVFS input_pFilePath input_openMode input_pFile)
  ```

  **Implementation in header:** [miniaudio.h:61129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-61129) · [LMX adapter: audio.lm2:52448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52448)

  Source: [miniaudio.h:9912](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-9912) · [LMX adapter: audio.lm2:52448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52448) · [miniaudio.h:61129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-61129) · [LMX adapter: audio.lm2:52448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52448)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_9abf3cec4a6c7ab9).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_vfs_read`](../../docs/core_catalog/bindings/audio.lm2#L52568)

  **Call shape [`ma_vfs_read`](../../docs/core_catalog/bindings/audio.lm2#L52568):**

  ```lm2
  audio\miniaudio\ma_vfs_read(input_pVFS input_file input_pDst input_sizeInBytes input_pBytesRead)
  ```

  **Implementation in header:** [miniaudio.h:61165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-61165) · [LMX adapter: audio.lm2:52554](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52554)

  Source: [miniaudio.h:9914](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-9914) · [LMX adapter: audio.lm2:52554](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52554) · [miniaudio.h:61165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-61165) · [LMX adapter: audio.lm2:52554](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52554)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_c3bc5073b5bff6e5).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_vfs_seek`](../../docs/core_catalog/bindings/audio.lm2#L52549)

  **Call shape [`ma_vfs_seek`](../../docs/core_catalog/bindings/audio.lm2#L52549):**

  ```lm2
  audio\miniaudio\ma_vfs_seek(input_pVFS input_file input_offset input_origin)
  ```

  **Implementation in header:** [miniaudio.h:61215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-61215) · [LMX adapter: audio.lm2:52537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52537)

  Source: [miniaudio.h:9916](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-9916) · [LMX adapter: audio.lm2:52537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52537) · [miniaudio.h:61215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-61215) · [LMX adapter: audio.lm2:52537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52537)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_e35fceaaf42b58c0).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_vfs_tell`](../../docs/core_catalog/bindings/audio.lm2#L52598)

  **Call shape [`ma_vfs_tell`](../../docs/core_catalog/bindings/audio.lm2#L52598):**

  ```lm2
  audio\miniaudio\ma_vfs_tell(input_pVFS input_file input_pCursor)
  ```

  **Implementation in header:** [miniaudio.h:61230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-61230) · [LMX adapter: audio.lm2:52588](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52588)

  Source: [miniaudio.h:9917](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-9917) · [LMX adapter: audio.lm2:52588](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52588) · [miniaudio.h:61230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-61230) · [LMX adapter: audio.lm2:52588](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52588)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_98263fe2cefc4ba3).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_vfs_write`](../../docs/core_catalog/bindings/audio.lm2#L52532)

  **Call shape [`ma_vfs_write`](../../docs/core_catalog/bindings/audio.lm2#L52532):**

  ```lm2
  audio\miniaudio\ma_vfs_write(input_pVFS input_file input_pSrc input_sizeInBytes input_pBytesWritten)
  ```

  **Implementation in header:** [miniaudio.h:61196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-61196) · [LMX adapter: audio.lm2:52518](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52518)

  Source: [miniaudio.h:9915](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-9915) · [LMX adapter: audio.lm2:52518](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52518) · [miniaudio.h:61196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-61196) · [LMX adapter: audio.lm2:52518](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52518)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_3774d5b3b896801e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

[All operator groups](../operators.en.md) · [Audio](audio.en.md)
