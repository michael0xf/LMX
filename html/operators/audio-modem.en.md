# Data over audio

Data over audio — the Quiet library.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `audio\modem`.

An audio modem carries byte frames as sound. A profile specifies modulation and coding parameters; the encoder accepts bytes and emits samples, while the decoder accepts samples and emits recovered frames. Both objects retain state between blocks.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| Quiet | [Help](../../docs/core_catalog/bindings/acoustic_quiet.help.lm2) · [Example](../../docs/core_catalog/bindings/help/acoustic_quiet.md#example) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L57286) | Encode and decode data frames as audio samples using configurable modem profiles. |

## Contents

- [Signal generation and transmission](#purpose-transmit)
- [Signal reception and decoding](#purpose-receive)
- [Frames, synchronization and errors](#purpose-framing)
- [Modem contexts and options](#purpose-configuration)

<a id="purpose-transmit"></a>
## Signal generation and transmission

Payload size and profile parameters define the frame. Supply data to the encoder, then retrieve the generated audio samples.

| Arguments | Meaning and use |
| --- | --- |
| `e`, `m`, `r`, `opt` | Encoder, modulator or ring buffer and transmission-profile settings. |
| `src`, `src_len`, `dst`, `dest_len`, `buf`, `len`, `requested_length` | Payload byte buffers and their sizes/capacities; send submits bytes to the encoder. |
| `symbols`, `symbol_len`, `samples`, `sample_len` | Modulation symbols, audio samples and their respective array sizes. |
| `sample_rate` | Audio sample rate in Hz. |
| `sec`, `nano` | Wait timeout: seconds and nanoseconds. |

- [`audio\modem\constrained_write`](../../docs/core_catalog/bindings/audio.lm2#L58024)

  **Call shape [`constrained_write`](../../docs/core_catalog/bindings/audio.lm2#L58024):**

  ```lm2
  audio\modem\quiet\constrained_write(input_src input_src_len input_dst input_dest_len)
  ```

  **C implementation:** [utility.c:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Futility.c&lang=en#line-29)

  Source: [common.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fcommon.h&lang=en#line-39) · [LMX adapter: audio.lm2:58013](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58013)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_9a2d321a9ed965e3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [Repository: quiet](https://github.com/quiet/quiet)

- [`audio\modem\demodulator_create`](../../docs/core_catalog/bindings/audio.lm2#L58199)

  **Call shape [`demodulator_create`](../../docs/core_catalog/bindings/audio.lm2#L58199):**

  ```lm2
  audio\modem\quiet\demodulator_create(input_opt)
  ```

  **C implementation:** [demodulator.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fdemodulator.c&lang=en#line-3)

  Source: [demodulator.h:5](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fdemodulator.h&lang=en#line-5) · [LMX adapter: audio.lm2:58193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58193)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_fd889c1c40dec4e1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [Repository: quiet](https://github.com/quiet/quiet)

- [`audio\modem\demodulator_destroy`](../../docs/core_catalog/bindings/audio.lm2#L58265)

  **Call shape [`demodulator_destroy`](../../docs/core_catalog/bindings/audio.lm2#L58265):**

  ```lm2
  audio\modem\quiet\demodulator_destroy(input_d)
  ```

  **C implementation:** [demodulator.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fdemodulator.c&lang=en#line-83)

  Source: [demodulator.h:9](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fdemodulator.h&lang=en#line-9) · [LMX adapter: audio.lm2:58261](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58261)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_3c31c1e8402d1976).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [Repository: quiet](https://github.com/quiet/quiet)

- [`audio\modem\demodulator_flush`](../../docs/core_catalog/bindings/audio.lm2#L57671)

  **Call shape [`demodulator_flush`](../../docs/core_catalog/bindings/audio.lm2#L57671):**

  ```lm2
  audio\modem\quiet\demodulator_flush(input_d input_symbols)
  ```

  **C implementation:** [demodulator.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fdemodulator.c&lang=en#line-69)

  Source: [demodulator.h:8](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fdemodulator.h&lang=en#line-8) · [LMX adapter: audio.lm2:57664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57664)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_3c19bf963eba24b6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [Repository: quiet](https://github.com/quiet/quiet)

- [`audio\modem\demodulator_flush_symbol_len`](../../docs/core_catalog/bindings/audio.lm2#L58188)

  **Call shape [`demodulator_flush_symbol_len`](../../docs/core_catalog/bindings/audio.lm2#L58188):**

  ```lm2
  audio\modem\quiet\demodulator_flush_symbol_len(input_d)
  ```

  **C implementation:** [demodulator.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fdemodulator.c&lang=en#line-61)

  Source: [demodulator.h:10](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fdemodulator.h&lang=en#line-10) · [LMX adapter: audio.lm2:58182](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58182)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_dacde40c894fc75f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [Repository: quiet](https://github.com/quiet/quiet)

- [`audio\modem\demodulator_recv`](../../docs/core_catalog/bindings/audio.lm2#L57659)

  **Call shape [`demodulator_recv`](../../docs/core_catalog/bindings/audio.lm2#L57659):**

  ```lm2
  audio\modem\quiet\demodulator_recv(input_d input_samples input_sample_len input_symbols)
  ```

  **C implementation:** [demodulator.c:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fdemodulator.c&lang=en#line-28)

  Source: [demodulator.h:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fdemodulator.h&lang=en#line-6) · [LMX adapter: audio.lm2:57648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57648)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_9eef1bfd920a1ec3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [Repository: quiet](https://github.com/quiet/quiet)

- [`audio\modem\encoder_fillsymbols`](../../docs/core_catalog/bindings/audio.lm2#L57685)

  **Call shape [`encoder_fillsymbols`](../../docs/core_catalog/bindings/audio.lm2#L57685):**

  ```lm2
  audio\modem\quiet\encoder_fillsymbols(input_e input_requested_length)
  ```

  **C implementation:** [encoder.c:323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fencoder.c&lang=en#line-323)

  Source: [encoder.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fencoder.h&lang=en#line-56) · [LMX adapter: audio.lm2:57676](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57676)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_315b95c4a19a7db9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [Repository: quiet](https://github.com/quiet/quiet)

- [`audio\modem\encoder_is_assembled`](../../docs/core_catalog/bindings/audio.lm2#L58276)

  **Call shape [`encoder_is_assembled`](../../docs/core_catalog/bindings/audio.lm2#L58276):**

  ```lm2
  audio\modem\quiet\encoder_is_assembled(input_e)
  ```

  **C implementation:** [encoder.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fencoder.c&lang=en#line-199)

  Source: [encoder.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fencoder.h&lang=en#line-55) · [LMX adapter: audio.lm2:58270](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58270)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_c67cceae77bb1d7a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [Repository: quiet](https://github.com/quiet/quiet)

- [`audio\modem\encoder_modem_create`](../../docs/core_catalog/bindings/audio.lm2#L57549)

  **Call shape [`encoder_modem_create`](../../docs/core_catalog/bindings/audio.lm2#L57549):**

  ```lm2
  audio\modem\quiet\encoder_modem_create(input_opt input_e)
  ```

  **C implementation:** [encoder.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fencoder.c&lang=en#line-39)

  Source: [encoder.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fencoder.h&lang=en#line-54) · [LMX adapter: audio.lm2:57541](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57541)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_4e27ed8befbe9208).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Signal modulation](https://en.wikipedia.org/wiki/Signal_modulation) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [Repository: quiet](https://github.com/quiet/quiet)

- [`audio\modem\encoder_ofdm_create`](../../docs/core_catalog/bindings/audio.lm2#L57557)

  **Call shape [`encoder_ofdm_create`](../../docs/core_catalog/bindings/audio.lm2#L57557):**

  ```lm2
  audio\modem\quiet\encoder_ofdm_create(input_opt input_e)
  ```

  **C implementation:** [encoder.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fencoder.c&lang=en#line-3)

  Source: [encoder.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fencoder.h&lang=en#line-53) · [LMX adapter: audio.lm2:57541](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57541)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_d1ba5239c587908a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [Repository: quiet](https://github.com/quiet/quiet)

- [`audio\modem\modulator_create`](../../docs/core_catalog/bindings/audio.lm2#L58210)

  **Call shape [`modulator_create`](../../docs/core_catalog/bindings/audio.lm2#L58210):**

  ```lm2
  audio\modem\quiet\modulator_create(input_opt)
  ```

  **C implementation:** [modulator.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fmodulator.c&lang=en#line-3)

  Source: [modulator.h:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fmodulator.h&lang=en#line-3) · [LMX adapter: audio.lm2:58204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58204)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_7048fe1bb98890e1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [C source: modulator.h:3 (quiet: modulator_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fmodulator.h&lang=en#line-3) · [LMX adapter: audio.lm2:58204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58204)

- [`audio\modem\modulator_destroy`](../../docs/core_catalog/bindings/audio.lm2#L58296)

  **Call shape [`modulator_destroy`](../../docs/core_catalog/bindings/audio.lm2#L58296):**

  ```lm2
  audio\modem\quiet\modulator_destroy(input_m)
  ```

  **C implementation:** [modulator.c:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fmodulator.c&lang=en#line-114)

  Source: [modulator.h:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fmodulator.h&lang=en#line-14) · [LMX adapter: audio.lm2:58291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58291)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_1ff71332100634c9).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [C source: modulator.h:14 (quiet: modulator_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fmodulator.h&lang=en#line-14) · [LMX adapter: audio.lm2:58291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58291)

- [`audio\modem\modulator_emit`](../../docs/core_catalog/bindings/audio.lm2#L57704)

  modulator_emit assumes that samples is large enough to store symbol_len * samples_per_symbol samples returns number of samples written to *samples

  **Call shape [`modulator_emit`](../../docs/core_catalog/bindings/audio.lm2#L57704):**

  ```lm2
  audio\modem\quiet\modulator_emit(input_m input_symbols input_symbol_len input_samples)
  ```

  **C implementation:** [modulator.c:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fmodulator.c&lang=en#line-50)

  Source: [modulator.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fmodulator.c&lang=en#line-47) · [modulator.h:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fmodulator.h&lang=en#line-6) · [LMX adapter: audio.lm2:57690](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57690)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_45da342ff200580f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [C source: modulator.h:9 (quiet: modulator_emit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fmodulator.h&lang=en#line-9) · [LMX adapter: audio.lm2:57690](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57690)

- [`audio\modem\modulator_flush`](../../docs/core_catalog/bindings/audio.lm2#L57717)

  **Call shape [`modulator_flush`](../../docs/core_catalog/bindings/audio.lm2#L57717):**

  ```lm2
  audio\modem\quiet\modulator_flush(input_m input_samples)
  ```

  **C implementation:** [modulator.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fmodulator.c&lang=en#line-87)

  Source: [modulator.h:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fmodulator.h&lang=en#line-12) · [LMX adapter: audio.lm2:57709](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57709)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_18ca618c9d3453c1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [C source: modulator.h:12 (quiet: modulator_flush)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fmodulator.h&lang=en#line-12) · [LMX adapter: audio.lm2:57709](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57709)

- [`audio\modem\modulator_flush_sample_len`](../../docs/core_catalog/bindings/audio.lm2#L58287)

  **Call shape [`modulator_flush_sample_len`](../../docs/core_catalog/bindings/audio.lm2#L58287):**

  ```lm2
  audio\modem\quiet\modulator_flush_sample_len(input_m)
  ```

  **C implementation:** [modulator.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fmodulator.c&lang=en#line-79)

  Source: [modulator.h:11](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fmodulator.h&lang=en#line-11) · [LMX adapter: audio.lm2:58281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58281)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_9c69919fed5f4ddd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [C source: modulator.h:11 (quiet: modulator_flush_sample_len)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fmodulator.h&lang=en#line-11) · [LMX adapter: audio.lm2:58281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58281)

- [`audio\modem\modulator_reset`](../../docs/core_catalog/bindings/audio.lm2#L58302)

  **Call shape [`modulator_reset`](../../docs/core_catalog/bindings/audio.lm2#L58302):**

  ```lm2
  audio\modem\quiet\modulator_reset(input_m)
  ```

  **C implementation:** [modulator.c:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fmodulator.c&lang=en#line-105)

  Source: [modulator.h:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fmodulator.h&lang=en#line-13) · [LMX adapter: audio.lm2:58291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58291)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_0785965b2c132645).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [C source: modulator.h:13 (quiet: modulator_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fmodulator.h&lang=en#line-13) · [LMX adapter: audio.lm2:58291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58291)

- [`audio\modem\modulator_sample_len`](../../docs/core_catalog/bindings/audio.lm2#L57582)

  **Call shape [`modulator_sample_len`](../../docs/core_catalog/bindings/audio.lm2#L57582):**

  ```lm2
  audio\modem\quiet\modulator_sample_len(input_m input_symbol_len)
  ```

  **C implementation:** [modulator.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fmodulator.c&lang=en#line-31)

  Source: [modulator.h:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fmodulator.h&lang=en#line-4) · [LMX adapter: audio.lm2:57574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57574)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_c31771ff710cb99b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [C source: modulator.h:4 (quiet: modulator_sample_len)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fmodulator.h&lang=en#line-4) · [LMX adapter: audio.lm2:57574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57574)

- [`audio\modem\modulator_symbol_len`](../../docs/core_catalog/bindings/audio.lm2#L57570)

  **Call shape [`modulator_symbol_len`](../../docs/core_catalog/bindings/audio.lm2#L57570):**

  ```lm2
  audio\modem\quiet\modulator_symbol_len(input_m input_sample_len)
  ```

  **C implementation:** [modulator.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fmodulator.c&lang=en#line-39)

  Source: [modulator.h:5](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fmodulator.h&lang=en#line-5) · [LMX adapter: audio.lm2:57562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57562)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_22afed423bac5b92).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [C source: modulator.h:5 (quiet: modulator_symbol_len)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fmodulator.h&lang=en#line-5) · [LMX adapter: audio.lm2:57562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57562)

- [`audio\modem\quiet_encoder_clamp_frame_len`](../../docs/core_catalog/bindings/audio.lm2#L57898)

  Clamp frame length to largest possible for sample length

  **Result:** the new frame length

  **Call shape [`quiet_encoder_clamp_frame_len`](../../docs/core_catalog/bindings/audio.lm2#L57898):**

  ```lm2
  audio\modem\quiet\quiet_encoder_clamp_frame_len(input_e input_sample_len)
  ```

  **C implementation:** [encoder.c:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fencoder.c&lang=en#line-143)

  Source: [quiet.h:822](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-822) · [LMX adapter: audio.lm2:57882](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57882) · [quiet.h:842](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-842) · [LMX adapter: audio.lm2:57882](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57882)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_bf1513a5b19bd7f6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [C source: quiet.h:842 (quiet: quiet_encoder_clamp_frame_len)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-842) · [LMX adapter: audio.lm2:57882](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57882)

- [`audio\modem\quiet_encoder_close`](../../docs/core_catalog/bindings/audio.lm2#L58401)

  Close encoder

  **Call shape [`quiet_encoder_close`](../../docs/core_catalog/bindings/audio.lm2#L58401):**

  ```lm2
  audio\modem\quiet\quiet_encoder_close(input_e)
  ```

  **C implementation:** [encoder.c:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fencoder.c&lang=en#line-243)

  Source: [quiet.h:895](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-895) · [LMX adapter: audio.lm2:58394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58394) · [quiet.h:905](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-905) · [LMX adapter: audio.lm2:58394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58394)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_04c6aa9866c0aebf).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [C source: quiet.h:905 (quiet: quiet_encoder_close)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-905) · [LMX adapter: audio.lm2:58394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58394)

- [`audio\modem\quiet_encoder_create`](../../docs/core_catalog/bindings/audio.lm2#L57614)

  Create encoder

  **Result:** pointer to a new encoder object, or NULL if creation failed

  **Call shape [`quiet_encoder_create`](../../docs/core_catalog/bindings/audio.lm2#L57614):**

  ```lm2
  audio\modem\quiet\quiet_encoder_create(input_opt input_sample_rate)
  ```

  **C implementation:** [encoder.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fencoder.c&lang=en#line-83)

  Source: [quiet.h:708](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-708) · [LMX adapter: audio.lm2:57603](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57603) · [quiet.h:720](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-720) · [LMX adapter: audio.lm2:57603](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57603)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_0cf4aaedea334428).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [C source: quiet.h:720 (quiet: quiet_encoder_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-720) · [LMX adapter: audio.lm2:57603](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57603)

- [`audio\modem\quiet_encoder_destroy`](../../docs/core_catalog/bindings/audio.lm2#L58409)

  Destroy encoder

  **Call shape [`quiet_encoder_destroy`](../../docs/core_catalog/bindings/audio.lm2#L58409):**

  ```lm2
  audio\modem\quiet\quiet_encoder_destroy(input_e)
  ```

  **C implementation:** [encoder.c:489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fencoder.c&lang=en#line-489)

  Source: [quiet.h:907](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-907) · [LMX adapter: audio.lm2:58394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58394) · [quiet.h:915](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-915) · [LMX adapter: audio.lm2:58394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58394)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_fd0caecb7e4273ca).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [C source: quiet.h:915 (quiet: quiet_encoder_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-915) · [LMX adapter: audio.lm2:58394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58394)

- [`audio\modem\quiet_encoder_emit`](../../docs/core_catalog/bindings/audio.lm2#L57865)

  Emit samples foo bar baz qux quuux

  **Result:** the number of samples written to samplebuf, which shall never
  exceed samplebuf_len. If the returned number of samples written is less
  than samplebuf_len, then the encoder has finished encoding the payload
  (its transmit queue is empty and all state has been flushed out). The user
  should 0-fill any remaining length if the block is to be transmitted.

  If quiet_encoder_emit returns a negative length, then it will set the
  quiet error. Most commonly, this will happen when the transmit queue
  is empty and there are no frames ready to send, but the queue is still
  open. If and only if the queue is *closed* and has been completely read,
  quiet_encoder_emit will return 0 to signal EOF.

  **Call shape [`quiet_encoder_emit`](../../docs/core_catalog/bindings/audio.lm2#L57865):**

  ```lm2
  audio\modem\quiet\quiet_encoder_emit(input_e input_samplebuf input_samplebuf_len)
  ```

  **C implementation:** [encoder.c:374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fencoder.c&lang=en#line-374)

  Source: [quiet.h:853](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-853) · [LMX adapter: audio.lm2:57839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57839) · [quiet.h:893](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-893) · [LMX adapter: audio.lm2:57839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57839)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_9cccdb2085f8c4f3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [C source: quiet.h:893 (quiet: quiet_encoder_emit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-893) · [LMX adapter: audio.lm2:57839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57839)

- [`audio\modem\quiet_encoder_get_frame_len`](../../docs/core_catalog/bindings/audio.lm2#L58245)

  Retrieve encoder frame length

  **Result:** encoder's maximum frame length, e.g. the largest length that can
  be passed to quiet_encoder_send

  **Call shape [`quiet_encoder_get_frame_len`](../../docs/core_catalog/bindings/audio.lm2#L58245):**

  ```lm2
  audio\modem\quiet\quiet_encoder_get_frame_len(input_e)
  ```

  **C implementation:** [encoder.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fencoder.c&lang=en#line-139)

  Source: [quiet.h:844](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-844) · [LMX adapter: audio.lm2:58238](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58238) · [quiet.h:851](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-851) · [LMX adapter: audio.lm2:58238](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58238)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_c3ffab0581b752ae).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [C source: quiet.h:851 (quiet: quiet_encoder_get_frame_len)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-851) · [LMX adapter: audio.lm2:58238](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58238)

- [`audio\modem\quiet_encoder_profile_file`](../../docs/core_catalog/bindings/audio.lm2#L57498)

  Get encoder profile from file

  **Result:** a pointer to an initialized quiet_encoder_options or NULL if
  decoding failed. must be freed by caller (with free()).

  **Call shape [`quiet_encoder_profile_file`](../../docs/core_catalog/bindings/audio.lm2#L57498):**

  ```lm2
  audio\modem\quiet\quiet_encoder_profile_file(input_f input_profilename)
  ```

  **C implementation:** [profile.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fprofile.c&lang=en#line-150)

  Source: [quiet.h:611](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-611) · [LMX adapter: audio.lm2:57487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57487) · [quiet.h:622](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-622) · [LMX adapter: audio.lm2:57487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57487)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_96c829dc57bc8c24).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [C source: quiet.h:622 (quiet: quiet_encoder_profile_file)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-622) · [LMX adapter: audio.lm2:57487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57487)

- [`audio\modem\quiet_encoder_profile_filename`](../../docs/core_catalog/bindings/audio.lm2#L57317)

  Get encoder profile from filename

  **Result:** a pointer to an initialized quiet_encoder_options or NULL if
  decoding failed. must be freed by caller (with free()).

  **Call shape [`quiet_encoder_profile_filename`](../../docs/core_catalog/bindings/audio.lm2#L57317):**

  ```lm2
  audio\modem\quiet\quiet_encoder_profile_filename(input_fname input_profilename)
  ```

  <a id="worked-capi_7b5d017764978fc6"></a>
  **LMX example · `quiet_encoder_profile_filename`**

  Save the address returned by `quiet_encoder_profile_filename` and check it before accessing the data.

  ```lm2
  @audio\modem\quiet\quiet_encoder_options: address := audio\modem\quiet\quiet_encoder_profile_filename(fname profilename)
  int: hasAddress := address != 0
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  **C implementation:** [profile.c:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fprofile.c&lang=en#line-164)

  Source: [quiet.h:625](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-625) · [LMX adapter: audio.lm2:57305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57305) · [quiet.h:638](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-638) · [LMX adapter: audio.lm2:57305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57305)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_7b5d017764978fc6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [C source: quiet.h:638 (quiet: quiet_encoder_profile_filename)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-638) · [LMX adapter: audio.lm2:57305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57305)

- [`audio\modem\quiet_encoder_profile_str`](../../docs/core_catalog/bindings/audio.lm2#L57345)

  Get encoder profile from string

  **Result:** a pointer to an initialized quiet_encoder_options or NULL if
  decoding failed. must be freed by caller (with free()).

  **Call shape [`quiet_encoder_profile_str`](../../docs/core_catalog/bindings/audio.lm2#L57345):**

  ```lm2
  audio\modem\quiet\quiet_encoder_profile_str(input_input input_profilename)
  ```

  **C implementation:** [profile.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fprofile.c&lang=en#line-179)

  Source: [quiet.h:641](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-641) · [LMX adapter: audio.lm2:57335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57335) · [quiet.h:652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-652) · [LMX adapter: audio.lm2:57335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57335)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_024e421095b591bb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [C source: quiet.h:652 (quiet: quiet_encoder_profile_str)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-652) · [LMX adapter: audio.lm2:57335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57335)

- [`audio\modem\quiet_encoder_sample_len`](../../docs/core_catalog/bindings/audio.lm2#L57878)

  **Call shape [`quiet_encoder_sample_len`](../../docs/core_catalog/bindings/audio.lm2#L57878):**

  ```lm2
  audio\modem\quiet\quiet_encoder_sample_len(input_e input_data_len)
  ```

  **C implementation:** [encoder.c:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fencoder.c&lang=en#line-293)

  Source: [encoder.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fencoder.h&lang=en#line-57) · [LMX adapter: audio.lm2:57870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57870)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_0e21f3df7db26238).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [Repository: quiet](https://github.com/quiet/quiet)

- [`audio\modem\quiet_encoder_send`](../../docs/core_catalog/bindings/audio.lm2#L57834)

  Send a single frame

  **Result:** the number of bytes copied from the buffer, 0 if the queue
  is closed, or -1 if sending failed

  **Call shape [`quiet_encoder_send`](../../docs/core_catalog/bindings/audio.lm2#L57834):**

  ```lm2
  audio\modem\quiet\quiet_encoder_send(input_e input_buf input_len)
  ```

  **C implementation:** [encoder.c:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fencoder.c&lang=en#line-210)

  Source: [quiet.h:722](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-722) · [LMX adapter: audio.lm2:57814](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57814) · [quiet.h:754](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-754) · [LMX adapter: audio.lm2:57814](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57814)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_f89c64e4ade5c11f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [C source: quiet.h:754 (quiet: quiet_encoder_send)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-754) · [LMX adapter: audio.lm2:57814](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57814)

  <a id="scenario-more_science_pcm_message_roundtrip"></a>
  **Sending a message through audio samples**

  The audible profile modulates the three bytes LMX into audio samples at 44100 Hz. Pass those blocks directly to the decoder; this experiment needs no audio device.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/audio.lm2"
  include: "fixtures/more_science_quiet_profile.lm3"

  PcmMessageRoundtrip:
      return: int
      run:
          const: @char: profile := QuietProfiles\audible
          @audio\modem\quiet\quiet_encoder_options: eo := audio\modem\quiet_encoder_profile_str(profile "audible")
          @audio\modem\quiet\quiet_decoder_options: decoder_options := audio\modem\quiet_decoder_profile_str(profile "audible")
          Standard\assert(eo != 0 && decoder_options != 0)
          @audio\modem\quiet\quiet_encoder: encoder := audio\modem\quiet_encoder_create(eo 44100)
          @audio\modem\quiet\quiet_decoder: decoder := audio\modem\quiet_decoder_create(decoder_options 44100)
          Standard\assert(encoder != 0 && decoder != 0)
          audio\modem\quiet_decoder_set_nonblocking(decoder)
          Standard\assert(audio\modem\quiet_encoder_send(encoder "LMX" 3) = 3)
          audio\modem\quiet_encoder_close(encoder)
          [1024]float: samples
          int:
              blocks := 0
              emitting := 1
          while: emitting
              ssize_t: count := audio\modem\quiet_encoder_emit(encoder @samples[0] 1024)
              blocks := blocks + 1
              Standard\assert(count >= 0 && blocks < 1000)
              if: count = 0
                  emitting := 0
              else:
                  Standard\assert(audio\modem\quiet_decoder_consume(decoder @samples[0] count) = count)
          size_t: sample := 0
          while: sample < length(@samples)
              samples[sample] := 0
              sample := sample + 1
          int: i := 0
          while: i < 4
              Standard\assert(audio\modem\quiet_decoder_consume(decoder @samples[0] 1024) = 1024)
              i := i + 1
          audio\modem\quiet_decoder_flush(decoder)
          [16]uint8_t: message
          Standard\assert(audio\modem\quiet_decoder_recv(decoder @message[0] 16) = 3)
          Standard\assert(Standard\memcmp(@message[0] "LMX" 3) = 0)
          audio\modem\quiet_decoder_destroy(decoder)
          audio\modem\quiet_encoder_destroy(encoder)
          Standard\free(decoder_options)
          Standard\free(eo)
          Standard\puts("PCM modem round trip = LMX (3 bytes)")
          return: 0
  ```

  Once the frame is complete, the decoder returns the same three bytes. The profile includes CRC32 and error correction; release both codecs and their options after checking.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_pcm_message_roundtrip.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_pcm_message_roundtrip.lm3&lang=en&ref=main#line-1)

- [`audio\modem\quiet_encoder_set_blocking`](../../docs/core_catalog/bindings/audio.lm2#L57916)

  Set blocking mode of quiet_encoder_send

  **Call shape [`quiet_encoder_set_blocking`](../../docs/core_catalog/bindings/audio.lm2#L57916):**

  ```lm2
  audio\modem\quiet\quiet_encoder_set_blocking(input_e input_sec input_nano)
  ```

  **C implementation:** [encoder.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fencoder.c&lang=en#line-187)

  Source: [quiet.h:756](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-756) · [LMX adapter: audio.lm2:57903](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57903) · [quiet.h:774](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-774) · [LMX adapter: audio.lm2:57903](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57903)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_d0957d499448584d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [C source: quiet.h:774 (quiet: quiet_encoder_set_blocking)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-774) · [LMX adapter: audio.lm2:57903](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57903)

- [`audio\modem\quiet_encoder_set_emit_blocking`](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_92bd1a36c7925ba7)

  Set blocking mode of quiet_encoder_emit

  **Call form `quiet_encoder_set_emit_blocking`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

  Source: [quiet.h:788](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-788) · [LMX description: acoustic_quiet.lmx:101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_quiet.lmx&lang=en#line-101) · [quiet.h:809](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-809) · [LMX description: acoustic_quiet.lmx:101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_quiet.lmx&lang=en#line-101)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_92bd1a36c7925ba7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [C source: quiet.h:809 (quiet: quiet_encoder_set_emit_blocking)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-809) · [LMX description: acoustic_quiet.lmx:101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_quiet.lmx&lang=en#line-101)

- [`audio\modem\quiet_encoder_set_emit_nonblocking`](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_f012e4e3e11e5ee1)

  Set nonblocking mode of quiet_encoder_emit

  **Call form `quiet_encoder_set_emit_nonblocking`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

  Source: [quiet.h:811](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-811) · [LMX description: acoustic_quiet.lmx:102](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_quiet.lmx&lang=en#line-102) · [quiet.h:820](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-820) · [LMX description: acoustic_quiet.lmx:102](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_quiet.lmx&lang=en#line-102)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_f012e4e3e11e5ee1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [C source: quiet.h:820 (quiet: quiet_encoder_set_emit_nonblocking)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-820) · [LMX description: acoustic_quiet.lmx:102](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_quiet.lmx&lang=en#line-102)

- [`audio\modem\quiet_encoder_set_nonblocking`](../../docs/core_catalog/bindings/audio.lm2#L58417)

  Set nonblocking mode of quiet_encoder_send

  **Call shape [`quiet_encoder_set_nonblocking`](../../docs/core_catalog/bindings/audio.lm2#L58417):**

  ```lm2
  audio\modem\quiet\quiet_encoder_set_nonblocking(input_e)
  ```

  **C implementation:** [encoder.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fencoder.c&lang=en#line-193)

  Source: [quiet.h:776](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-776) · [LMX adapter: audio.lm2:58394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58394) · [quiet.h:786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-786) · [LMX adapter: audio.lm2:58394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58394)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_8810d6f56293753f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [C source: quiet.h:786 (quiet: quiet_encoder_set_nonblocking)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-786) · [LMX adapter: audio.lm2:58394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58394)

- [`audio\modem\ring_set_writer_blocking`](../../docs/core_catalog/bindings/audio.lm2#L58008)

  must be called with lock held

  **Call shape [`ring_set_writer_blocking`](../../docs/core_catalog/bindings/audio.lm2#L58008):**

  ```lm2
  audio\modem\quiet\ring_set_writer_blocking(input_r input_sec input_nano)
  ```

  **C implementation:** [ring_blocking.c:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_blocking.c&lang=en#line-117)

  Source: [ring_blocking.c:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_blocking.c&lang=en#line-116) · [ring_blocking.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring_blocking.h&lang=en#line-62) · [LMX adapter: audio.lm2:57987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57987)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_bbfd7803707643d4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [C source: ring.h:31 (quiet: ring_set_writer_blocking)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring.h&lang=en#line-31) · [LMX adapter: audio.lm2:57987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57987)

- [`audio\modem\ring_set_writer_nonblocking`](../../docs/core_catalog/bindings/audio.lm2#L58483)

  must be called with lock held

  **Call shape [`ring_set_writer_nonblocking`](../../docs/core_catalog/bindings/audio.lm2#L58483):**

  ```lm2
  audio\modem\quiet\ring_set_writer_nonblocking(input_r)
  ```

  **C implementation:** [ring_blocking.c:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_blocking.c&lang=en#line-122)

  Source: [ring_blocking.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_blocking.c&lang=en#line-121) · [ring_blocking.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring_blocking.h&lang=en#line-64) · [LMX adapter: audio.lm2:58443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58443)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_9723e856999ee46c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [C source: ring.h:32 (quiet: ring_set_writer_nonblocking)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring.h&lang=en#line-32) · [LMX adapter: audio.lm2:58443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58443)

- [`audio\modem\ring_write`](../../docs/core_catalog/bindings/audio.lm2#L57932)

  must be called with lock held

  **Call shape [`ring_write`](../../docs/core_catalog/bindings/audio.lm2#L57932):**

  ```lm2
  audio\modem\quiet\ring_write(input_r input_buf input_len)
  ```

  **C implementation — source variants:** [ring.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring.c&lang=en#line-37) · [ring_atomic.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_atomic.c&lang=en#line-40) · [ring_blocking.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_blocking.c&lang=en#line-127)

  Source: [ring_blocking.c:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_blocking.c&lang=en#line-126) · [ring_blocking.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring_blocking.h&lang=en#line-43) · [LMX adapter: audio.lm2:57921](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57921)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_ce916305adad7817).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [C source: ring.h:18 (quiet: ring_write)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring.h&lang=en#line-18) · [LMX adapter: audio.lm2:57921](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57921)

- [`audio\modem\ring_write_partial`](../../docs/core_catalog/bindings/audio.lm2#L57940)

  **Call shape [`ring_write_partial`](../../docs/core_catalog/bindings/audio.lm2#L57940):**

  ```lm2
  audio\modem\quiet\ring_write_partial(input_r input_buf input_len)
  ```

  **C implementation — source variants:** [ring.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring.c&lang=en#line-148) · [ring_atomic.c:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_atomic.c&lang=en#line-176) · [ring_blocking.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_blocking.c&lang=en#line-247)

  Source: [ring.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring.h&lang=en#line-25) · [LMX adapter: audio.lm2:57921](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57921)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_4d3da08581ea7e5a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [C source: ring.h:25 (quiet: ring_write_partial)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring.h&lang=en#line-25) · [LMX adapter: audio.lm2:57921](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57921)

- [`audio\modem\ring_write_partial_commit`](../../docs/core_catalog/bindings/audio.lm2#L58439)

  **Call shape [`ring_write_partial_commit`](../../docs/core_catalog/bindings/audio.lm2#L58439):**

  ```lm2
  audio\modem\quiet\ring_write_partial_commit(input_r)
  ```

  **C implementation — source variants:** [ring.c:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring.c&lang=en#line-173) · [ring_atomic.c:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_atomic.c&lang=en#line-201) · [ring_blocking.c:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_blocking.c&lang=en#line-272)

  Source: [ring.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring.h&lang=en#line-26) · [LMX adapter: audio.lm2:58433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58433)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_399beb87027a9a63).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [C source: ring.h:26 (quiet: ring_write_partial_commit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring.h&lang=en#line-26) · [LMX adapter: audio.lm2:58433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58433)

- [`audio\modem\ring_write_partial_init`](../../docs/core_catalog/bindings/audio.lm2#L57970)

  must be called with lock held

  **Call shape [`ring_write_partial_init`](../../docs/core_catalog/bindings/audio.lm2#L57970):**

  ```lm2
  audio\modem\quiet\ring_write_partial_init(input_r input_len)
  ```

  **C implementation — source variants:** [ring.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring.c&lang=en#line-115) · [ring_atomic.c:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_atomic.c&lang=en#line-140) · [ring_blocking.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_blocking.c&lang=en#line-193)

  Source: [ring_blocking.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_blocking.c&lang=en#line-192) · [ring.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring.h&lang=en#line-24) · [LMX adapter: audio.lm2:57961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57961)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_3389c9d9dc929d62).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [C source: ring.h:24 (quiet: ring_write_partial_init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring.h&lang=en#line-24) · [LMX adapter: audio.lm2:57961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57961)

- [`audio\modem\ring_writer_lock`](../../docs/core_catalog/bindings/audio.lm2#L58492)

  lock functions ring_atomic supports one reader and one writer simultaneously without any locking if there will be more than 1 simultaneous writers, then every writer must use ring_writer_lock/ring_writer_unlock if there will be more than 1 simultaneous readers, then every reader must use ring_reader_lock/ring_reader_unlock

  **Call shape [`ring_writer_lock`](../../docs/core_catalog/bindings/audio.lm2#L58492):**

  ```lm2
  audio\modem\quiet\ring_writer_lock(input_r)
  ```

  **C implementation — source variants:** [ring.c:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring.c&lang=en#line-216) · [ring_atomic.c:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_atomic.c&lang=en#line-238) · [ring_blocking.c:371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_blocking.c&lang=en#line-371)

  Source: [ring_atomic.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring_atomic.h&lang=en#line-46) · [LMX adapter: audio.lm2:58443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58443) · [ring.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring.h&lang=en#line-35) · [LMX adapter: audio.lm2:58443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58443)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_ac1e1fa6bd4b09d2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [C source: ring.h:35 (quiet: ring_writer_lock)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring.h&lang=en#line-35) · [LMX adapter: audio.lm2:58443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58443)

- [`audio\modem\ring_writer_unlock`](../../docs/core_catalog/bindings/audio.lm2#L58498)

  **Call shape [`ring_writer_unlock`](../../docs/core_catalog/bindings/audio.lm2#L58498):**

  ```lm2
  audio\modem\quiet\ring_writer_unlock(input_r)
  ```

  **C implementation — source variants:** [ring.c:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring.c&lang=en#line-220) · [ring_atomic.c:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_atomic.c&lang=en#line-242) · [ring_blocking.c:375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_blocking.c&lang=en#line-375)

  Source: [ring.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring.h&lang=en#line-36) · [LMX adapter: audio.lm2:58443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58443)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_24c942741dff2696).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [C source: ring.h:36 (quiet: ring_writer_unlock)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring.h&lang=en#line-36) · [LMX adapter: audio.lm2:58443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58443)

<a id="example-capi_c3ffab0581b752ae"></a>
### LMX example · `quiet_encoder_get_frame_len`

A message contains 60 bytes. Ask the configured Quiet encoder how many payload bytes fit in one audio frame.

```lm2
FitsOneFrame:
    const: @audio\modem\quiet\quiet_encoder: encoder
    return: int
    run:
        size_t: capacity := audio\modem\quiet\quiet_encoder_get_frame_len(encoder)
        return: capacity >= 60
```

A limit of 64 bytes leaves room for the entire message. Longer messages can be split into chunks that fit.

[`quiet_encoder_get_frame_len`](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_c3ffab0581b752ae) · [Reference inputs](../../docs/core_catalog/bindings/acoustic_quiet.help.lm2#L53) · [Call check](../../docs/core_catalog/bindings/acoustic_quiet.help.lm2#L67)

**Practical examples**

- [Sending a message through audio samples](../../docs/core_catalog/bindings/help/acoustic_quiet.md#scenario-more_science_pcm_message_roundtrip)

<a id="purpose-receive"></a>
## Signal reception and decoding

Feed successive portions of input audio to the same decoder. Read completed frames after enough samples have been processed.

| Arguments | Meaning and use |
| --- | --- |
| `d`, `r`, `opt` | Decoder/ring buffer and reception-profile settings. |
| `samplebuf`, `sample_len`, `sample_rate` | Input audio samples, their count and sample rate in Hz. |
| `len`, `payload`, `payload_len` | Received-byte buffer, capacity or payload length. |
| `header`, `header_valid`, `payload_valid`, `stats` | Header, validation flags and received-frame statistics. |
| `sec`, `nano` | Wait timeout in seconds and nanoseconds. |

- [`audio\modem\decoder_max_len`](../../docs/core_catalog/bindings/audio.lm2#L58256)

  **Call shape [`decoder_max_len`](../../docs/core_catalog/bindings/audio.lm2#L58256):**

  ```lm2
  audio\modem\quiet\decoder_max_len(input_d)
  ```

  **C implementation:** [decoder.c:492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fdecoder.c&lang=en#line-492)

  Source: [decoder.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fdecoder.h&lang=en#line-62) · [LMX adapter: audio.lm2:58250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58250)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_ad517e877569b058).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [Repository: quiet](https://github.com/quiet/quiet)

- [`audio\modem\decoder_modem_create`](../../docs/core_catalog/bindings/audio.lm2#L57528)

  **Call shape [`decoder_modem_create`](../../docs/core_catalog/bindings/audio.lm2#L57528):**

  ```lm2
  audio\modem\quiet\decoder_modem_create(input_opt input_d)
  ```

  **C implementation:** [decoder.c:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fdecoder.c&lang=en#line-185)

  Source: [decoder.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fdecoder.h&lang=en#line-61) · [LMX adapter: audio.lm2:57520](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57520)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_52fa8c626a83b4a8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Signal modulation](https://en.wikipedia.org/wiki/Signal_modulation) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [Repository: quiet](https://github.com/quiet/quiet)

- [`audio\modem\decoder_ofdm_create`](../../docs/core_catalog/bindings/audio.lm2#L57536)

  **Call shape [`decoder_ofdm_create`](../../docs/core_catalog/bindings/audio.lm2#L57536):**

  ```lm2
  audio\modem\quiet\decoder_ofdm_create(input_opt input_d)
  ```

  **C implementation:** [decoder.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fdecoder.c&lang=en#line-151)

  Source: [decoder.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fdecoder.h&lang=en#line-60) · [LMX adapter: audio.lm2:57520](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57520)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_b20186b8f100856a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [Repository: quiet](https://github.com/quiet/quiet)

- [`audio\modem\decoder_on_decode`](../../docs/core_catalog/bindings/audio.lm2#L58048)

  **Call shape [`decoder_on_decode`](../../docs/core_catalog/bindings/audio.lm2#L58048):**

  ```lm2
  audio\modem\quiet\decoder_on_decode(input_header input_header_valid input_payload input_payload_len input_payload_valid input_stats input_dvoid)
  ```

  **C implementation:** [decoder.c:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fdecoder.c&lang=en#line-111)

  Source: [decoder.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fdecoder.h&lang=en#line-57) · [LMX adapter: audio.lm2:58029](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58029)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_8389ebb082ab214c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [Repository: quiet](https://github.com/quiet/quiet)

- [`audio\modem\quiet_decoder_checksum_fails`](../../docs/core_catalog/bindings/audio.lm2#L58233)

  Return number of failed frames

  **Result:** Total number of frames received with failed checksums

  **Call shape [`quiet_decoder_checksum_fails`](../../docs/core_catalog/bindings/audio.lm2#L58233):**

  ```lm2
  audio\modem\quiet\quiet_decoder_checksum_fails(input_d)
  ```

  **C implementation:** [decoder.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fdecoder.c&lang=en#line-3)

  Source: [quiet.h:1074](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-1074) · [LMX adapter: audio.lm2:58225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58225) · [quiet.h:1083](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-1083) · [LMX adapter: audio.lm2:58225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58225)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_bdecd1db82e8fb92).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [C source: quiet.h:1083 (quiet: quiet_decoder_checksum_fails)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-1083) · [LMX adapter: audio.lm2:58225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58225)

- [`audio\modem\quiet_decoder_close`](../../docs/core_catalog/bindings/audio.lm2#L58342)

  Close decoder

  **Call shape [`quiet_decoder_close`](../../docs/core_catalog/bindings/audio.lm2#L58342):**

  ```lm2
  audio\modem\quiet\quiet_decoder_close(input_d)
  ```

  **C implementation:** [decoder.c:686](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fdecoder.c&lang=en#line-686)

  Source: [quiet.h:1060](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-1060) · [LMX adapter: audio.lm2:58333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58333) · [quiet.h:1072](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-1072) · [LMX adapter: audio.lm2:58333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58333)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_fe5577b0148ecc62).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [C source: quiet.h:1072 (quiet: quiet_decoder_close)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-1072) · [LMX adapter: audio.lm2:58333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58333)

- [`audio\modem\quiet_decoder_consume`](../../docs/core_catalog/bindings/audio.lm2#L57737)

  Feed received sound samples to decoder

  **Result:** number of samples consumed, or 0 if the decoder is closed

  **Call shape [`quiet_decoder_consume`](../../docs/core_catalog/bindings/audio.lm2#L57737):**

  ```lm2
  audio\modem\quiet\quiet_decoder_consume(input_d input_samplebuf input_sample_len)
  ```

  **C implementation:** [decoder.c:500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fdecoder.c&lang=en#line-500)

  Source: [quiet.h:1008](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-1008) · [LMX adapter: audio.lm2:57722](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57722) · [quiet.h:1025](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-1025) · [LMX adapter: audio.lm2:57722](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57722)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_c6f5cf553f50c19e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [C source: quiet.h:1025 (quiet: quiet_decoder_consume)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-1025) · [LMX adapter: audio.lm2:57722](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57722)

- [`audio\modem\quiet_decoder_consume_stats`](../../docs/core_catalog/bindings/audio.lm2#L57756)

  Fetch stats from last call to quiet_decoder_consume

  **Result:** quiet_decoder_frame_stats which is an array of structs containing
  stats info, num_frames long

  **Call shape [`quiet_decoder_consume_stats`](../../docs/core_catalog/bindings/audio.lm2#L57756):**

  ```lm2
  audio\modem\quiet\quiet_decoder_consume_stats(input_d input_num_frames)
  ```

  **C implementation:** [decoder.c:360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fdecoder.c&lang=en#line-360)

  Source: [quiet.h:1085](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-1085) · [LMX adapter: audio.lm2:57742](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57742) · [quiet.h:1106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-1106) · [LMX adapter: audio.lm2:57742](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57742)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_db2a165a7edcd4a0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [C source: quiet.h:1106 (quiet: quiet_decoder_consume_stats)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-1106) · [LMX adapter: audio.lm2:57742](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57742)

- [`audio\modem\quiet_decoder_create`](../../docs/core_catalog/bindings/audio.lm2#L57598)

  Create decoder

  **Result:** pointer to new decoder object, or NULL if creation failed.

  **Call shape [`quiet_decoder_create`](../../docs/core_catalog/bindings/audio.lm2#L57598):**

  ```lm2
  audio\modem\quiet\quiet_decoder_create(input_opt input_sample_rate)
  ```

  **C implementation:** [decoder.c:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fdecoder.c&lang=en#line-229)

  Source: [quiet.h:924](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-924) · [LMX adapter: audio.lm2:57587](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57587) · [quiet.h:937](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-937) · [LMX adapter: audio.lm2:57587](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57587)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_ba4d7f20467a9a84).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [C source: quiet.h:937 (quiet: quiet_decoder_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-937) · [LMX adapter: audio.lm2:57587](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57587)

- [`audio\modem\quiet_decoder_destroy`](../../docs/core_catalog/bindings/audio.lm2#L58350)

  Destroy decoder

  **Call shape [`quiet_decoder_destroy`](../../docs/core_catalog/bindings/audio.lm2#L58350):**

  ```lm2
  audio\modem\quiet\quiet_decoder_destroy(input_d)
  ```

  **C implementation:** [decoder.c:698](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fdecoder.c&lang=en#line-698)

  Source: [quiet.h:1137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-1137) · [LMX adapter: audio.lm2:58333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58333) · [quiet.h:1145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-1145) · [LMX adapter: audio.lm2:58333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58333)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_f1c752e91ae89f36).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [C source: quiet.h:1145 (quiet: quiet_decoder_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-1145) · [LMX adapter: audio.lm2:58333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58333)

- [`audio\modem\quiet_decoder_disable_stats`](../../docs/core_catalog/bindings/audio.lm2#L58357)

  Disable stats collection

  **Call shape [`quiet_decoder_disable_stats`](../../docs/core_catalog/bindings/audio.lm2#L58357):**

  ```lm2
  audio\modem\quiet\quiet_decoder_disable_stats(input_d)
  ```

  **C implementation:** [decoder.c:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fdecoder.c&lang=en#line-327)

  Source: [quiet.h:1124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-1124) · [LMX adapter: audio.lm2:58333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58333) · [quiet.h:1131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-1131) · [LMX adapter: audio.lm2:58333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58333)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_c980e43f2e54ca8b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [C source: quiet.h:1131 (quiet: quiet_decoder_disable_stats)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-1131) · [LMX adapter: audio.lm2:58333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58333)

- [`audio\modem\quiet_decoder_enable_stats`](../../docs/core_catalog/bindings/audio.lm2#L58366)

  Enable stats collection

  **Call shape [`quiet_decoder_enable_stats`](../../docs/core_catalog/bindings/audio.lm2#L58366):**

  ```lm2
  audio\modem\quiet\quiet_decoder_enable_stats(input_d)
  ```

  **C implementation:** [decoder.c:310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fdecoder.c&lang=en#line-310)

  Source: [quiet.h:1110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-1110) · [LMX adapter: audio.lm2:58333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58333) · [quiet.h:1122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-1122) · [LMX adapter: audio.lm2:58333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58333)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_6fab40cb7b8d23ca).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [C source: quiet.h:1122 (quiet: quiet_decoder_enable_stats)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-1122) · [LMX adapter: audio.lm2:58333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58333)

- [`audio\modem\quiet_decoder_flush`](../../docs/core_catalog/bindings/audio.lm2#L58375)

  Flush existing state through decoder

  **Call shape [`quiet_decoder_flush`](../../docs/core_catalog/bindings/audio.lm2#L58375):**

  ```lm2
  audio\modem\quiet\quiet_decoder_flush(input_d)
  ```

  **C implementation:** [decoder.c:615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fdecoder.c&lang=en#line-615)

  Source: [quiet.h:1047](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-1047) · [LMX adapter: audio.lm2:58333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58333) · [quiet.h:1058](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-1058) · [LMX adapter: audio.lm2:58333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58333)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_cc7c34e4bb9b11a3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [C source: quiet.h:1058 (quiet: quiet_decoder_flush)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-1058) · [LMX adapter: audio.lm2:58333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58333)

- [`audio\modem\quiet_decoder_frame_in_progress`](../../docs/core_catalog/bindings/audio.lm2#L58319)

  Check if a frame is likely being received

  **Result:** true if a frame is likely being received

  **Call shape [`quiet_decoder_frame_in_progress`](../../docs/core_catalog/bindings/audio.lm2#L58319):**

  ```lm2
  audio\modem\quiet\quiet_decoder_frame_in_progress(input_d)
  ```

  <a id="worked-capi_e38f27c7853fe360"></a>
  **LMX example · `quiet_decoder_frame_in_progress`**

  Record the answer from `quiet_decoder_frame_in_progress` and count true results.

  ```lm2
  int: matches := 0
  native_bool: flag := audio\modem\quiet\quiet_decoder_frame_in_progress(d)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  **C implementation:** [decoder.c:601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fdecoder.c&lang=en#line-601)

  Source: [quiet.h:1027](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-1027) · [LMX adapter: audio.lm2:58307](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58307) · [quiet.h:1045](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-1045) · [LMX adapter: audio.lm2:58307](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58307)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_e38f27c7853fe360).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [C source: quiet.h:1045 (quiet: quiet_decoder_frame_in_progress)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-1045) · [LMX adapter: audio.lm2:58307](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58307)

- [`audio\modem\quiet_decoder_profile_file`](../../docs/core_catalog/bindings/audio.lm2#L57483)

  Get decoder profile from file

  **Result:** a pointer to an initialized quiet_decoder_options or NULL if
  decoding failed. must be freed by caller (with free()).

  **Call shape [`quiet_decoder_profile_file`](../../docs/core_catalog/bindings/audio.lm2#L57483):**

  ```lm2
  audio\modem\quiet\quiet_decoder_profile_file(input_f input_profilename)
  ```

  **C implementation:** [profile.c:310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fprofile.c&lang=en#line-310)

  Source: [quiet.h:557](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-557) · [LMX adapter: audio.lm2:57467](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57467) · [quiet.h:578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-578) · [LMX adapter: audio.lm2:57467](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57467)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_116906d8215329f8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [C source: quiet.h:578 (quiet: quiet_decoder_profile_file)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-578) · [LMX adapter: audio.lm2:57467](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57467)

- [`audio\modem\quiet_decoder_profile_filename`](../../docs/core_catalog/bindings/audio.lm2#L57301)

  Get decoder profile from filename

  **Result:** a pointer to an initialized quiet_decoder_options or NULL if
  decoding failed. must be freed by caller (with free()).

  **Call shape [`quiet_decoder_profile_filename`](../../docs/core_catalog/bindings/audio.lm2#L57301):**

  ```lm2
  audio\modem\quiet\quiet_decoder_profile_filename(input_fname input_profilename)
  ```

  **C implementation:** [profile.c:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fprofile.c&lang=en#line-324)

  Source: [quiet.h:581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-581) · [LMX adapter: audio.lm2:57289](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57289) · [quiet.h:594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-594) · [LMX adapter: audio.lm2:57289](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57289)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_fce922f326d371fb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [C source: quiet.h:594 (quiet: quiet_decoder_profile_filename)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-594) · [LMX adapter: audio.lm2:57289](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57289)

- [`audio\modem\quiet_decoder_profile_str`](../../docs/core_catalog/bindings/audio.lm2#L57331)

  Get decoder profile from string

  **Result:** a pointer to an initialized quiet_decoder_options or NULL if
  decoding failed. must be freed by caller (with free()).

  **Call shape [`quiet_decoder_profile_str`](../../docs/core_catalog/bindings/audio.lm2#L57331):**

  ```lm2
  audio\modem\quiet\quiet_decoder_profile_str(input_input input_profilename)
  ```

  **C implementation:** [profile.c:339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fprofile.c&lang=en#line-339)

  Source: [quiet.h:597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-597) · [LMX adapter: audio.lm2:57321](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57321) · [quiet.h:608](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-608) · [LMX adapter: audio.lm2:57321](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57321)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_cb9d5f4e8999fd09).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [C source: quiet.h:608 (quiet: quiet_decoder_profile_str)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-608) · [LMX adapter: audio.lm2:57321](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57321)

- [`audio\modem\quiet_decoder_recv`](../../docs/core_catalog/bindings/audio.lm2#L57782)

  Try to receive a single frame

  **Result:** number of bytes written to buffer, 0 at EOF, or -1 if no frames
  available

  **Call shape [`quiet_decoder_recv`](../../docs/core_catalog/bindings/audio.lm2#L57782):**

  ```lm2
  audio\modem\quiet\quiet_decoder_recv(input_d input_data input_len)
  ```

  **C implementation:** [decoder.c:447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fdecoder.c&lang=en#line-447)

  Source: [quiet.h:939](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-939) · [LMX adapter: audio.lm2:57761](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57761) · [quiet.h:974](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-974) · [LMX adapter: audio.lm2:57761](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57761)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_25304eb5bd013e0e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [C source: quiet.h:974 (quiet: quiet_decoder_recv)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-974) · [LMX adapter: audio.lm2:57761](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57761)

- [`audio\modem\quiet_decoder_recv_stats`](../../docs/core_catalog/bindings/audio.lm2#L58329)

  **Call shape [`quiet_decoder_recv_stats`](../../docs/core_catalog/bindings/audio.lm2#L58329):**

  ```lm2
  audio\modem\quiet\quiet_decoder_recv_stats(input_d)
  ```

  **C implementation:** [decoder.c:366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fdecoder.c&lang=en#line-366)

  Source: [quiet.h:1108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-1108) · [LMX adapter: audio.lm2:58323](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58323)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_209876bbc360b3d2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [C source: quiet.h:1108 (quiet: quiet_decoder_recv_stats)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-1108) · [LMX adapter: audio.lm2:58323](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58323)

- [`audio\modem\quiet_decoder_set_blocking`](../../docs/core_catalog/bindings/audio.lm2#L57800)

  Set blocking mode of quiet_decoder_recv

  **Call shape [`quiet_decoder_set_blocking`](../../docs/core_catalog/bindings/audio.lm2#L57800):**

  ```lm2
  audio\modem\quiet\quiet_decoder_set_blocking(input_d input_sec input_nano)
  ```

  **C implementation:** [decoder.c:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fdecoder.c&lang=en#line-282)

  Source: [quiet.h:976](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-976) · [LMX adapter: audio.lm2:57787](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57787) · [quiet.h:994](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-994) · [LMX adapter: audio.lm2:57787](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57787)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_a069770c8eb9942b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [C source: quiet.h:994 (quiet: quiet_decoder_set_blocking)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-994) · [LMX adapter: audio.lm2:57787](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57787)

- [`audio\modem\quiet_decoder_set_nonblocking`](../../docs/core_catalog/bindings/audio.lm2#L58383)

  Set nonblocking mode of quiet_decoder_recv

  **Call shape [`quiet_decoder_set_nonblocking`](../../docs/core_catalog/bindings/audio.lm2#L58383):**

  ```lm2
  audio\modem\quiet\quiet_decoder_set_nonblocking(input_d)
  ```

  **C implementation:** [decoder.c:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fdecoder.c&lang=en#line-288)

  Source: [quiet.h:996](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-996) · [LMX adapter: audio.lm2:58333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58333) · [quiet.h:1006](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-1006) · [LMX adapter: audio.lm2:58333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58333)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_cc0dd1c4e0d9d505).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [C source: quiet.h:1006 (quiet: quiet_decoder_set_nonblocking)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-1006) · [LMX adapter: audio.lm2:58333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58333)

- [`audio\modem\quiet_decoder_set_stats_blocking`](../../docs/core_catalog/bindings/audio.lm2#L57809)

  **Call shape [`quiet_decoder_set_stats_blocking`](../../docs/core_catalog/bindings/audio.lm2#L57809):**

  ```lm2
  audio\modem\quiet\quiet_decoder_set_stats_blocking(input_d input_sec input_nano)
  ```

  **C implementation:** [decoder.c:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fdecoder.c&lang=en#line-294)

  Source: [quiet.h:1133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-1133) · [LMX adapter: audio.lm2:57787](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57787)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_0ba3cb5deca45c8a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [C source: quiet.h:1133 (quiet: quiet_decoder_set_stats_blocking)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-1133) · [LMX adapter: audio.lm2:57787](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57787)

- [`audio\modem\quiet_decoder_set_stats_nonblocking`](../../docs/core_catalog/bindings/audio.lm2#L58389)

  **Call shape [`quiet_decoder_set_stats_nonblocking`](../../docs/core_catalog/bindings/audio.lm2#L58389):**

  ```lm2
  audio\modem\quiet\quiet_decoder_set_stats_nonblocking(input_d)
  ```

  **C implementation:** [decoder.c:302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fdecoder.c&lang=en#line-302)

  Source: [quiet.h:1135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-1135) · [LMX adapter: audio.lm2:58333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58333)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_c7b5de3b0577df43).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [C source: quiet.h:1135 (quiet: quiet_decoder_set_stats_nonblocking)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-1135) · [LMX adapter: audio.lm2:58333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58333)

- [`audio\modem\ring_advance_reader`](../../docs/core_catalog/bindings/audio.lm2#L57982)

  must be called with lock held

  **Call shape [`ring_advance_reader`](../../docs/core_catalog/bindings/audio.lm2#L57982):**

  ```lm2
  audio\modem\quiet\ring_advance_reader(input_r input_len)
  ```

  **C implementation — source variants:** [ring.c:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring.c&lang=en#line-111) · [ring_atomic.c:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_atomic.c&lang=en#line-134) · [ring_blocking.c:354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_blocking.c&lang=en#line-354)

  Source: [ring_blocking.c:353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_blocking.c&lang=en#line-353) · [ring_blocking.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring_blocking.h&lang=en#line-51) · [LMX adapter: audio.lm2:57974](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57974)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_6a1831984dcd9879).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [C source: ring.h:22 (quiet: ring_advance_reader)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring.h&lang=en#line-22) · [LMX adapter: audio.lm2:57974](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57974)

- [`audio\modem\ring_read`](../../docs/core_catalog/bindings/audio.lm2#L57956)

  must be called with lock held

  **Call shape [`ring_read`](../../docs/core_catalog/bindings/audio.lm2#L57956):**

  ```lm2
  audio\modem\quiet\ring_read(input_r input_dst input_len)
  ```

  **C implementation — source variants:** [ring.c:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring.c&lang=en#line-78) · [ring_atomic.c:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_atomic.c&lang=en#line-95) · [ring_blocking.c:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_blocking.c&lang=en#line-293)

  Source: [ring_blocking.c:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_blocking.c&lang=en#line-292) · [ring_blocking.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring_blocking.h&lang=en#line-45) · [LMX adapter: audio.lm2:57945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57945)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_5ad96b39223401c1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [C source: ring.h:19 (quiet: ring_read)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring.h&lang=en#line-19) · [LMX adapter: audio.lm2:57945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57945)

- [`audio\modem\ring_reader_lock`](../../docs/core_catalog/bindings/audio.lm2#L58463)

  there's only one mutex here, but this api allows us to mimic atomic ring

  **Call shape [`ring_reader_lock`](../../docs/core_catalog/bindings/audio.lm2#L58463):**

  ```lm2
  audio\modem\quiet\ring_reader_lock(input_r)
  ```

  **C implementation — source variants:** [ring.c:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring.c&lang=en#line-208) · [ring_atomic.c:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_atomic.c&lang=en#line-246) · [ring_blocking.c:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_blocking.c&lang=en#line-363)

  Source: [ring_blocking.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring_blocking.h&lang=en#line-67) · [LMX adapter: audio.lm2:58443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58443) · [ring.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring.h&lang=en#line-37) · [LMX adapter: audio.lm2:58443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58443)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_8ba6a8b3130faf4f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [C source: ring.h:37 (quiet: ring_reader_lock)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring.h&lang=en#line-37) · [LMX adapter: audio.lm2:58443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58443)

- [`audio\modem\ring_reader_unlock`](../../docs/core_catalog/bindings/audio.lm2#L58469)

  **Call shape [`ring_reader_unlock`](../../docs/core_catalog/bindings/audio.lm2#L58469):**

  ```lm2
  audio\modem\quiet\ring_reader_unlock(input_r)
  ```

  **C implementation — source variants:** [ring.c:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring.c&lang=en#line-212) · [ring_atomic.c:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_atomic.c&lang=en#line-250) · [ring_blocking.c:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_blocking.c&lang=en#line-367)

  Source: [ring.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring.h&lang=en#line-38) · [LMX adapter: audio.lm2:58443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58443)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_e2d472afd3dc9949).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [C source: ring.h:38 (quiet: ring_reader_unlock)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring.h&lang=en#line-38) · [LMX adapter: audio.lm2:58443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58443)

- [`audio\modem\ring_set_reader_blocking`](../../docs/core_catalog/bindings/audio.lm2#L57998)

  must be called with lock held

  **Call shape [`ring_set_reader_blocking`](../../docs/core_catalog/bindings/audio.lm2#L57998):**

  ```lm2
  audio\modem\quiet\ring_set_reader_blocking(input_r input_sec input_nano)
  ```

  **C implementation:** [ring_blocking.c:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_blocking.c&lang=en#line-107)

  Source: [ring_blocking.c:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_blocking.c&lang=en#line-106) · [ring_blocking.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring_blocking.h&lang=en#line-58) · [LMX adapter: audio.lm2:57987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57987)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_c834c70651edaae6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [C source: ring.h:29 (quiet: ring_set_reader_blocking)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring.h&lang=en#line-29) · [LMX adapter: audio.lm2:57987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57987)

- [`audio\modem\ring_set_reader_nonblocking`](../../docs/core_catalog/bindings/audio.lm2#L58476)

  must be called with lock held

  **Call shape [`ring_set_reader_nonblocking`](../../docs/core_catalog/bindings/audio.lm2#L58476):**

  ```lm2
  audio\modem\quiet\ring_set_reader_nonblocking(input_r)
  ```

  **C implementation:** [ring_blocking.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_blocking.c&lang=en#line-112)

  Source: [ring_blocking.c:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_blocking.c&lang=en#line-111) · [ring_blocking.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring_blocking.h&lang=en#line-60) · [LMX adapter: audio.lm2:58443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58443)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_aed6be02968ea959).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [C source: ring.h:30 (quiet: ring_set_reader_nonblocking)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring.h&lang=en#line-30) · [LMX adapter: audio.lm2:58443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58443)

<a id="purpose-framing"></a>
## Frames, synchronization and errors

**Arguments:** `err` — Error code to store; the no-argument getter returns the last error.

- [`audio\modem\quiet_get_last_error`](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_f56657d99d0acccc)

  Get last error set by libquiet

  **Call form `quiet_get_last_error`:** C99 f() does not establish the argument contract

  <details>
  <summary>Details from the library documentation</summary>

  quiet_get_last_error retrieves the last error set. If
  libquiet was compiled with pthread, then this error will be specific
  to the thread where this is called.

  </details>

  **C implementation:** [error.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Ferror.c&lang=en#line-47)

  Source: [quiet.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-32) · [LMX description: acoustic_quiet.lmx:104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_quiet.lmx&lang=en#line-104) · [quiet.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-39) · [LMX description: acoustic_quiet.lmx:104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_quiet.lmx&lang=en#line-104)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_f56657d99d0acccc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [C source: quiet.h:39 (quiet: quiet_get_last_error)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-39) · [LMX description: acoustic_quiet.lmx:104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_quiet.lmx&lang=en#line-104)

- [`audio\modem\quiet_set_last_error`](../../docs/core_catalog/bindings/audio.lm2#L58165)

  **Call shape [`quiet_set_last_error`](../../docs/core_catalog/bindings/audio.lm2#L58165):**

  ```lm2
  audio\modem\quiet\quiet_set_last_error(input_err)
  ```

  <a id="worked-capi_d204261396b003a6"></a>
  **LMX example · `quiet_set_last_error`**

  Call `quiet_set_last_error` only after a settings change.

  ```lm2
  if: settingsChanged
      audio\modem\quiet\quiet_set_last_error(err)
      settingsChanged := 0
  ```

  The next pass skips the call. Set the flag again when the settings change.

  **C implementation:** [error.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Ferror.c&lang=en#line-55)

  Source: [error.h:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Ferror.h&lang=en#line-7) · [LMX adapter: audio.lm2:58161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58161)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_d204261396b003a6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [Repository: quiet](https://github.com/quiet/quiet)

<a id="purpose-configuration"></a>
## Modem contexts and options

| Arguments | Meaning and use |
| --- | --- |
| `r`, `p`, `adv` | Ring buffer, available region and byte count for advancing a position. |
| `src`, `dst`, `length` | Source/destination buffers and copy length in bytes. |
| `f`, `fname`, `input`, `numkeys`, `opt` | Profile source, number of discovered keys and modem options. |

- [`audio\modem\ofdm_subcarriers_create`](../../docs/core_catalog/bindings/audio.lm2#L58220)

  **Call shape [`ofdm_subcarriers_create`](../../docs/core_catalog/bindings/audio.lm2#L58220):**

  ```lm2
  audio\modem\quiet\ofdm_subcarriers_create(input_opt)
  ```

  **C implementation:** [utility.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Futility.c&lang=en#line-3)

  Source: [common.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fcommon.h&lang=en#line-38) · [LMX adapter: audio.lm2:58215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58215)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_f4085ccd11cfc023).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [Repository: quiet](https://github.com/quiet/quiet)

- [`audio\modem\quiet_profile_keys_file`](../../docs/core_catalog/bindings/audio.lm2#L57515)

  Get list of profile keys from file

  **Result:** an array of strings with key names or NULL if JSON parsing failed.
  must be freed by caller (with free()). the length of this array will be
  written to numkeys.

  **Call shape [`quiet_profile_keys_file`](../../docs/core_catalog/bindings/audio.lm2#L57515):**

  ```lm2
  audio\modem\quiet\quiet_profile_keys_file(input_f input_numkeys)
  ```

  **C implementation:** [profile.c:374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fprofile.c&lang=en#line-374)

  Source: [quiet.h:655](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-655) · [LMX adapter: audio.lm2:57503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57503) · [quiet.h:668](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-668) · [LMX adapter: audio.lm2:57503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57503)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_46a44a880fe38e18).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [C source: quiet.h:668 (quiet: quiet_profile_keys_file)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-668) · [LMX adapter: audio.lm2:57503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57503)

- [`audio\modem\quiet_profile_keys_filename`](../../docs/core_catalog/bindings/audio.lm2#L57446)

  Get list of profile keys from filename

  **Result:** an array of strings with key names or NULL if JSON parsing failed.
  must be freed by caller (with free()). the length of this array will be
  written to numkeys.

  **Call shape [`quiet_profile_keys_filename`](../../docs/core_catalog/bindings/audio.lm2#L57446):**

  ```lm2
  audio\modem\quiet\quiet_profile_keys_filename(input_fname input_numkeys)
  ```

  <a id="worked-capi_8a4f9dcad6189c63"></a>
  **LMX example · `quiet_profile_keys_filename`**

  Save the address returned by `quiet_profile_keys_filename` and check it before accessing the data.

  ```lm2
  @@char: address := audio\modem\quiet\quiet_profile_keys_filename(fname numkeys)
  int: hasAddress := address != 0
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  **C implementation:** [profile.c:388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fprofile.c&lang=en#line-388)

  Source: [quiet.h:670](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-670) · [LMX adapter: audio.lm2:57434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57434) · [quiet.h:684](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-684) · [LMX adapter: audio.lm2:57434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57434)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_8a4f9dcad6189c63).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [C source: quiet.h:684 (quiet: quiet_profile_keys_filename)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-684) · [LMX adapter: audio.lm2:57434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57434)

- [`audio\modem\quiet_profile_keys_str`](../../docs/core_catalog/bindings/audio.lm2#L57462)

  Get list of profile keys from string

  **Result:** an array of strings with key names or NULL if JSON parsing failed.
  must be freed by caller (with free()). the length of this array will be
  written to numkeys.

  **Call shape [`quiet_profile_keys_str`](../../docs/core_catalog/bindings/audio.lm2#L57462):**

  ```lm2
  audio\modem\quiet\quiet_profile_keys_str(input_input input_numkeys)
  ```

  **C implementation:** [profile.c:402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fprofile.c&lang=en#line-402)

  Source: [quiet.h:686](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-686) · [LMX adapter: audio.lm2:57450](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57450) · [quiet.h:699](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-699) · [LMX adapter: audio.lm2:57450](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57450)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_69f4f83cb92fc607).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [C source: quiet.h:699 (quiet: quiet_profile_keys_str)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet.h&lang=en#line-699) · [LMX adapter: audio.lm2:57450](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57450)

- [`audio\modem\ring_calculate_advance`](../../docs/core_catalog/bindings/audio.lm2#L57643)

  **Call shape [`ring_calculate_advance`](../../docs/core_catalog/bindings/audio.lm2#L57643):**

  ```lm2
  audio\modem\quiet\ring_calculate_advance(input_r input_p input_adv)
  ```

  **C implementation — source variants:** [ring.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring.c&lang=en#line-32) · [ring_atomic.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_atomic.c&lang=en#line-35) · [ring_blocking.c:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_blocking.c&lang=en#line-101)

  Source: [ring.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring.h&lang=en#line-17) · [LMX adapter: audio.lm2:57633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57633)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_3fc302e92b57ec10).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [C source: ring.h:17 (quiet: ring_calculate_advance)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring.h&lang=en#line-17) · [LMX adapter: audio.lm2:57633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57633)

- [`audio\modem\ring_calculate_distance`](../../docs/core_catalog/bindings/audio.lm2#L57628)

  **Call shape [`ring_calculate_distance`](../../docs/core_catalog/bindings/audio.lm2#L57628):**

  ```lm2
  audio\modem\quiet\ring_calculate_distance(input_r input_src input_dst)
  ```

  **C implementation — source variants:** [ring.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring.c&lang=en#line-27) · [ring_atomic.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_atomic.c&lang=en#line-30) · [ring_blocking.c:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_blocking.c&lang=en#line-96)

  Source: [ring.h:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring.h&lang=en#line-16) · [LMX adapter: audio.lm2:57619](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57619)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_d19f3a99be573f06).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [C source: ring.h:16 (quiet: ring_calculate_distance)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring.h&lang=en#line-16) · [LMX adapter: audio.lm2:57619](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-57619)

- [`audio\modem\ring_close`](../../docs/core_catalog/bindings/audio.lm2#L58449)

  must be called with lock held

  **Call shape [`ring_close`](../../docs/core_catalog/bindings/audio.lm2#L58449):**

  ```lm2
  audio\modem\quiet\ring_close(input_r)
  ```

  **C implementation — source variants:** [ring.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring.c&lang=en#line-103) · [ring.c:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring.c&lang=en#line-107) · [ring_atomic.c:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_atomic.c&lang=en#line-126) · [ring_blocking.c:347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_blocking.c&lang=en#line-347)

  Source: [ring_blocking.c:346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_blocking.c&lang=en#line-346) · [ring_blocking.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring_blocking.h&lang=en#line-47) · [LMX adapter: audio.lm2:58443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58443)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_82672a658ef653fe).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [C source: ring.h:20 (quiet: ring_close)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring.h&lang=en#line-20) · [LMX adapter: audio.lm2:58443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58443)

- [`audio\modem\ring_create`](../../docs/core_catalog/bindings/audio.lm2#L58532)

  **Call shape [`ring_create`](../../docs/core_catalog/bindings/audio.lm2#L58532):**

  ```lm2
  audio\modem\quiet\ring_create(input_length)
  ```

  **C implementation — source variants:** [ring.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring.c&lang=en#line-3) · [ring_atomic.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_atomic.c&lang=en#line-3) · [ring_blocking.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_blocking.c&lang=en#line-68)

  Source: [ring.h:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring.h&lang=en#line-14) · [LMX adapter: audio.lm2:58527](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58527)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_4b09f9d6e2f37df2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [C source: ring.h:14 (quiet: ring_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring.h&lang=en#line-14) · [LMX adapter: audio.lm2:58527](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58527)

- [`audio\modem\ring_destroy`](../../docs/core_catalog/bindings/audio.lm2#L58456)

  pointers equal -- can write all, read none write == read - 1 -- can read all, write none

  **Call shape [`ring_destroy`](../../docs/core_catalog/bindings/audio.lm2#L58456):**

  ```lm2
  audio\modem\quiet\ring_destroy(input_r)
  ```

  **C implementation — source variants:** [ring.c:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring.c&lang=en#line-22) · [ring_atomic.c:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_atomic.c&lang=en#line-23) · [ring_blocking.c:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_blocking.c&lang=en#line-88)

  Source: [ring.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring.c&lang=en#line-19) · [ring.h:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring.h&lang=en#line-15) · [LMX adapter: audio.lm2:58443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58443)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_7b4316fe0baabaf9).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [C source: ring.h:15 (quiet: ring_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring.h&lang=en#line-15) · [LMX adapter: audio.lm2:58443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58443)

- [`audio\modem\ring_is_closed`](../../docs/core_catalog/bindings/audio.lm2#L58429)

  must be called with lock held

  **Call shape [`ring_is_closed`](../../docs/core_catalog/bindings/audio.lm2#L58429):**

  ```lm2
  audio\modem\quiet\ring_is_closed(input_r)
  ```

  **C implementation — source variants:** [ring_atomic.c:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_atomic.c&lang=en#line-130) · [ring_blocking.c:359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_blocking.c&lang=en#line-359)

  Source: [ring_blocking.c:358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Fsrc%2Fring_blocking.c&lang=en#line-358) · [ring_blocking.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring_blocking.h&lang=en#line-49) · [LMX adapter: audio.lm2:58422](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58422)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_3cd48b2be2d8226b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Modem](https://en.wikipedia.org/wiki/Modem) · [C source: ring.h:21 (quiet: ring_is_closed)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquiet%2Finclude%2Fquiet%2Fring.h&lang=en#line-21) · [LMX adapter: audio.lm2:58422](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58422)

[All operator groups](../operators.en.md)
