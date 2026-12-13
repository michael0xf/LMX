# Signal processing

Signal processing — the liquid-dsp library.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `audio\dsp`.

Streaming processing operates on a sequence of samples. A filter, synchronizer or generator retains state between calls; preparation, block processing, reset and release form its usual lifecycle.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| liquid-dsp | [Help](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lm2) · [Example](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#example) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L4873) | Streaming filters, modulation, resampling and signal-processing primitives. |

## Operations by purpose

| Section | Operations |
| --- | ---: |
| [Oscillators and signal generation](audio-dsp--oscillators.en.md) | 145 |
| [Gain and automatic gain control](audio-dsp--gain.en.md) | 81 |
| [Filters — 1](audio-dsp--filters-01.en.md) | 300 |
| [Filters — 2](audio-dsp--filters-02.en.md) | 215 |
| [Resampling](audio-dsp--resampling.en.md) | 217 |
| [Spectral transforms](audio-dsp--transforms.en.md) | 154 |
| [Vector and matrix calculations](audio-dsp--vector-math.en.md) | 260 |
| [Numeric and special functions](audio-dsp--numeric.en.md) | 56 |
| [Modulation and demodulation](audio-dsp--modulation.en.md) | 178 |
| [Frames and packet transmission](audio-dsp--framing.en.md) | 194 |
| [Coding and error detection](audio-dsp--coding.en.md) | 62 |
| [Synchronization and channel estimation](audio-dsp--synchronization.en.md) | 255 |
| [Buffers and delays](audio-dsp--buffers.en.md) | 82 |
| [Optimization and genetic algorithms](audio-dsp--optimization.en.md) | 54 |

## Contents

- [Sequences and correlation](#purpose-sequences)
- [Window functions](#purpose-windows)
- [Quantization and sample conversion](#purpose-quantization)
- [Options, memory and diagnostics](#purpose-utilities)

<a id="purpose-sequences"></a>
## Sequences and correlation

Known sequences serve as test signals or reference patterns. Correlation measures similarity and relative displacement between sequences.

| Arguments | Meaning and use |
| --- | --- |
| `_q`, `q_orig` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_bs`, `_bs1`, `_bs2`, `_bs3`, `_ms` | Bit sequences and m-sequence generator; comparison operations read both sequences. |
| `_m`, `_g`, `_a` | Register bit width, generator polynomial and initial state. |
| `_x`, `_n`, `_window_size`, `_delay` | Input samples/count, correlation-window size and sample delay. |
| `_rxx` | Destination for the computed autocorrelation value. |
| `_i`, `_v`, `_bit`, `num_bits` | Bit index, value to write or number of bits generated per step. |

- [`audio\dsp\autocorr_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L33390)

  Create auto-correlator object with a particular window length and delay

  **Call shape [`autocorr_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L33390):**

  ```lm2
  audio\dsp\liquid_dsp\autocorr_cccf_create(input__window_size input__delay)
  ```

  **C implementation:** [autocorr.proto.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fautocorr.proto.c&lang=en#line-56)

  Source: [liquid.h:3226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3226) · [LMX adapter: audio.lm2:33383](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-33383) · [liquid.h:3276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3276) · [LMX adapter: audio.lm2:33383](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-33383)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d55af417e4557818).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3276 (liquid_dsp: autocorr_cccf_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3276) · [LMX adapter: audio.lm2:33383](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-33383)

- [`audio\dsp\autocorr_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5391)

  Destroy auto-correlator object, freeing internal memory

  **Call shape [`autocorr_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5391):**

  ```lm2
  audio\dsp\liquid_dsp\autocorr_cccf_destroy(input__q)
  ```

  **C implementation:** [autocorr.proto.c:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fautocorr.proto.c&lang=en#line-81)

  Source: [liquid.h:3233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3233) · [LMX adapter: audio.lm2:5385](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5385) · [liquid.h:3276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3276) · [LMX adapter: audio.lm2:5385](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5385)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b120c337118e6120).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3276 (liquid_dsp: autocorr_cccf_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3276) · [LMX adapter: audio.lm2:5385](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5385)

- [`audio\dsp\autocorr_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L11645)

  Compute single auto-correlation output

  **Call shape [`autocorr_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L11645):**

  ```lm2
  audio\dsp\liquid_dsp\autocorr_cccf_execute(input__q input__rxx)
  ```

  **C implementation:** [autocorr.proto.c:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fautocorr.proto.c&lang=en#line-149)

  Source: [liquid.h:3256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3256) · [LMX adapter: audio.lm2:11637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11637) · [liquid.h:3276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3276) · [LMX adapter: audio.lm2:11637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11637)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6524f7186e3b7eef).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3276 (liquid_dsp: autocorr_cccf_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3276) · [LMX adapter: audio.lm2:11637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11637)

- [`audio\dsp\autocorr_cccf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L11677)

  Compute auto-correlation on block of samples; the input and output arrays may have the same pointer

  **Call shape [`autocorr_cccf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L11677):**

  ```lm2
  audio\dsp\liquid_dsp\autocorr_cccf_execute_block(input__q input__x input__n input__rxx)
  ```

  **C implementation:** [autocorr.proto.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fautocorr.proto.c&lang=en#line-170)

  Source: [liquid.h:3262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3262) · [LMX adapter: audio.lm2:11665](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11665) · [liquid.h:3276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3276) · [LMX adapter: audio.lm2:11665](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11665)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_234b03e7d24bdb49).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3276 (liquid_dsp: autocorr_cccf_execute_block)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3276) · [LMX adapter: audio.lm2:11665](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11665)

- [`audio\dsp\autocorr_cccf_get_energy`](../../docs/core_catalog/bindings/audio.lm2#L5381)

  return sum of squares of buffered samples

  **Call shape [`autocorr_cccf_get_energy`](../../docs/core_catalog/bindings/audio.lm2#L5381):**

  ```lm2
  audio\dsp\liquid_dsp\autocorr_cccf_get_energy(input__q)
  ```

  **C implementation:** [autocorr.proto.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fautocorr.proto.c&lang=en#line-187)

  Source: [liquid.h:3273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3273) · [LMX adapter: audio.lm2:5375](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5375) · [liquid.h:3276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3276) · [LMX adapter: audio.lm2:5375](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5375)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_7067d3fce0a8a074).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3276 (liquid_dsp: autocorr_cccf_get_energy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3276) · [LMX adapter: audio.lm2:5375](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5375)

- [`audio\dsp\autocorr_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L5397)

  Print auto-correlator parameters to stdout

  **Call shape [`autocorr_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L5397):**

  ```lm2
  audio\dsp\liquid_dsp\autocorr_cccf_print(input__q)
  ```

  **C implementation:** [autocorr.proto.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fautocorr.proto.c&lang=en#line-112)

  Source: [liquid.h:3239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3239) · [LMX adapter: audio.lm2:5385](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5385) · [liquid.h:3276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3276) · [LMX adapter: audio.lm2:5385](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5385)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c23cf02aca7f329d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3276 (liquid_dsp: autocorr_cccf_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3276) · [LMX adapter: audio.lm2:5385](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5385)

- [`audio\dsp\autocorr_cccf_push`](../../docs/core_catalog/bindings/audio.lm2#L11632)

  Push sample into auto-correlator object

  **Call shape [`autocorr_cccf_push`](../../docs/core_catalog/bindings/audio.lm2#L11632):**

  ```lm2
  audio\dsp\liquid_dsp\autocorr_cccf_push(input__q input__x)
  ```

  **C implementation:** [autocorr.proto.c:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fautocorr.proto.c&lang=en#line-119)

  Source: [liquid.h:3242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3242) · [LMX adapter: audio.lm2:11624](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11624) · [liquid.h:3276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3276) · [LMX adapter: audio.lm2:11624](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11624)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_eed4bfcc20f5648b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3276 (liquid_dsp: autocorr_cccf_push)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3276) · [LMX adapter: audio.lm2:11624](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11624)

- [`audio\dsp\autocorr_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L5403)

  Reset auto-correlator object's internals

  **Call shape [`autocorr_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L5403):**

  ```lm2
  audio\dsp\liquid_dsp\autocorr_cccf_reset(input__q)
  ```

  **C implementation:** [autocorr.proto.c:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fautocorr.proto.c&lang=en#line-96)

  Source: [liquid.h:3236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3236) · [LMX adapter: audio.lm2:5385](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5385) · [liquid.h:3276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3276) · [LMX adapter: audio.lm2:5385](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5385)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4e5c39def9669700).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3276 (liquid_dsp: autocorr_cccf_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3276) · [LMX adapter: audio.lm2:5385](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5385)

- [`audio\dsp\autocorr_cccf_write`](../../docs/core_catalog/bindings/audio.lm2#L11660)

  Write block of samples to auto-correlator object

  **Call shape [`autocorr_cccf_write`](../../docs/core_catalog/bindings/audio.lm2#L11660):**

  ```lm2
  audio\dsp\liquid_dsp\autocorr_cccf_write(input__q input__x input__n)
  ```

  **C implementation:** [autocorr.proto.c:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fautocorr.proto.c&lang=en#line-138)

  Source: [liquid.h:3248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3248) · [LMX adapter: audio.lm2:11650](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11650) · [liquid.h:3276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3276) · [LMX adapter: audio.lm2:11650](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11650)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_27b8b85d9de0d87c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3276 (liquid_dsp: autocorr_cccf_write)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3276) · [LMX adapter: audio.lm2:11650](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11650)

- [`audio\dsp\autocorr_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L33401)

  Create auto-correlator object with a particular window length and delay

  **Call shape [`autocorr_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L33401):**

  ```lm2
  audio\dsp\liquid_dsp\autocorr_rrrf_create(input__window_size input__delay)
  ```

  **C implementation:** [autocorr.proto.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fautocorr.proto.c&lang=en#line-56)

  Source: [liquid.h:3226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3226) · [LMX adapter: audio.lm2:33394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-33394) · [liquid.h:3281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3281) · [LMX adapter: audio.lm2:33394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-33394)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_00b0cd878bb9aab1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3281 (liquid_dsp: autocorr_rrrf_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3281) · [LMX adapter: audio.lm2:33394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-33394)

- [`audio\dsp\autocorr_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5436)

  Destroy auto-correlator object, freeing internal memory

  **Call shape [`autocorr_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5436):**

  ```lm2
  audio\dsp\liquid_dsp\autocorr_rrrf_destroy(input__q)
  ```

  **C implementation:** [autocorr.proto.c:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fautocorr.proto.c&lang=en#line-81)

  Source: [liquid.h:3233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3233) · [LMX adapter: audio.lm2:5430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5430) · [liquid.h:3281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3281) · [LMX adapter: audio.lm2:5430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5430)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_eed3c43798e7a742).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3281 (liquid_dsp: autocorr_rrrf_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3281) · [LMX adapter: audio.lm2:5430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5430)

- [`audio\dsp\autocorr_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L11703)

  Compute single auto-correlation output

  **Call shape [`autocorr_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L11703):**

  ```lm2
  audio\dsp\liquid_dsp\autocorr_rrrf_execute(input__q input__rxx)
  ```

  **C implementation:** [autocorr.proto.c:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fautocorr.proto.c&lang=en#line-149)

  Source: [liquid.h:3256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3256) · [LMX adapter: audio.lm2:11695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11695) · [liquid.h:3281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3281) · [LMX adapter: audio.lm2:11695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11695)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_33eaee734354cb88).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3281 (liquid_dsp: autocorr_rrrf_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3281) · [LMX adapter: audio.lm2:11695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11695)

- [`audio\dsp\autocorr_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L11735)

  Compute auto-correlation on block of samples; the input and output arrays may have the same pointer

  **Call shape [`autocorr_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L11735):**

  ```lm2
  audio\dsp\liquid_dsp\autocorr_rrrf_execute_block(input__q input__x input__n input__rxx)
  ```

  **C implementation:** [autocorr.proto.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fautocorr.proto.c&lang=en#line-170)

  Source: [liquid.h:3262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3262) · [LMX adapter: audio.lm2:11723](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11723) · [liquid.h:3281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3281) · [LMX adapter: audio.lm2:11723](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11723)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0b72bf5697079140).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3281 (liquid_dsp: autocorr_rrrf_execute_block)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3281) · [LMX adapter: audio.lm2:11723](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11723)

- [`audio\dsp\autocorr_rrrf_get_energy`](../../docs/core_catalog/bindings/audio.lm2#L5426)

  return sum of squares of buffered samples

  **Call shape [`autocorr_rrrf_get_energy`](../../docs/core_catalog/bindings/audio.lm2#L5426):**

  ```lm2
  audio\dsp\liquid_dsp\autocorr_rrrf_get_energy(input__q)
  ```

  **C implementation:** [autocorr.proto.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fautocorr.proto.c&lang=en#line-187)

  Source: [liquid.h:3273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3273) · [LMX adapter: audio.lm2:5420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5420) · [liquid.h:3281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3281) · [LMX adapter: audio.lm2:5420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5420)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3bc5fc55847bba6e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3281 (liquid_dsp: autocorr_rrrf_get_energy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3281) · [LMX adapter: audio.lm2:5420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5420)

- [`audio\dsp\autocorr_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L5442)

  Print auto-correlator parameters to stdout

  **Call shape [`autocorr_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L5442):**

  ```lm2
  audio\dsp\liquid_dsp\autocorr_rrrf_print(input__q)
  ```

  **C implementation:** [autocorr.proto.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fautocorr.proto.c&lang=en#line-112)

  Source: [liquid.h:3239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3239) · [LMX adapter: audio.lm2:5430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5430) · [liquid.h:3281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3281) · [LMX adapter: audio.lm2:5430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5430)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6e44e108269145a5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3281 (liquid_dsp: autocorr_rrrf_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3281) · [LMX adapter: audio.lm2:5430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5430)

- [`audio\dsp\autocorr_rrrf_push`](../../docs/core_catalog/bindings/audio.lm2#L11690)

  Push sample into auto-correlator object

  **Call shape [`autocorr_rrrf_push`](../../docs/core_catalog/bindings/audio.lm2#L11690):**

  ```lm2
  audio\dsp\liquid_dsp\autocorr_rrrf_push(input__q input__x)
  ```

  **C implementation:** [autocorr.proto.c:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fautocorr.proto.c&lang=en#line-119)

  Source: [liquid.h:3242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3242) · [LMX adapter: audio.lm2:11682](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11682) · [liquid.h:3281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3281) · [LMX adapter: audio.lm2:11682](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11682)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3a5b9737394cfe9d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3281 (liquid_dsp: autocorr_rrrf_push)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3281) · [LMX adapter: audio.lm2:11682](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11682)

- [`audio\dsp\autocorr_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L5448)

  Reset auto-correlator object's internals

  **Call shape [`autocorr_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L5448):**

  ```lm2
  audio\dsp\liquid_dsp\autocorr_rrrf_reset(input__q)
  ```

  **C implementation:** [autocorr.proto.c:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fautocorr.proto.c&lang=en#line-96)

  Source: [liquid.h:3236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3236) · [LMX adapter: audio.lm2:5430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5430) · [liquid.h:3281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3281) · [LMX adapter: audio.lm2:5430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5430)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9df71cbca23bbdac).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3281 (liquid_dsp: autocorr_rrrf_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3281) · [LMX adapter: audio.lm2:5430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5430)

- [`audio\dsp\autocorr_rrrf_write`](../../docs/core_catalog/bindings/audio.lm2#L11718)

  Write block of samples to auto-correlator object

  **Call shape [`autocorr_rrrf_write`](../../docs/core_catalog/bindings/audio.lm2#L11718):**

  ```lm2
  audio\dsp\liquid_dsp\autocorr_rrrf_write(input__q input__x input__n)
  ```

  **C implementation:** [autocorr.proto.c:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fautocorr.proto.c&lang=en#line-138)

  Source: [liquid.h:3248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3248) · [LMX adapter: audio.lm2:11708](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11708) · [liquid.h:3281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3281) · [LMX adapter: audio.lm2:11708](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11708)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_83ac4a5f7a8d6fc4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3281 (liquid_dsp: autocorr_rrrf_write)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3281) · [LMX adapter: audio.lm2:11708](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11708)

- [`audio\dsp\bsequence_accumulate`](../../docs/core_catalog/bindings/audio.lm2#L5674)

  accumulate the 1's in a binary sequence

  **Call shape [`bsequence_accumulate`](../../docs/core_catalog/bindings/audio.lm2#L5674):**

  ```lm2
  audio\dsp\liquid_dsp\bsequence_accumulate(input__bs)
  ```

  **C implementation:** [bsequence.c:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fbsequence.c&lang=en#line-257)

  Source: [bsequence.c:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fbsequence.c&lang=en#line-256) · [liquid.h:10609](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10609) · [LMX adapter: audio.lm2:5667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5667)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e1c554187fecd9f2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10610 (liquid_dsp: bsequence_accumulate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10610) · [LMX adapter: audio.lm2:5667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5667)

- [`audio\dsp\bsequence_add`](../../docs/core_catalog/bindings/audio.lm2#L5607)

  compute the binary addition of two bit sequences

  **Call shape [`bsequence_add`](../../docs/core_catalog/bindings/audio.lm2#L5607):**

  ```lm2
  audio\dsp\liquid_dsp\bsequence_add(input__bs1 input__bs2 input__bs3)
  ```

  **C implementation:** [bsequence.c:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fbsequence.c&lang=en#line-213)

  Source: [bsequence.c:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fbsequence.c&lang=en#line-212) · [liquid.h:10603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10603) · [LMX adapter: audio.lm2:5596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5596)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c4cfb909ca1d41ea).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10604 (liquid_dsp: bsequence_add)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10604) · [LMX adapter: audio.lm2:5596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5596)

- [`audio\dsp\bsequence_circshift`](../../docs/core_catalog/bindings/audio.lm2#L5642)

  circular shift (left)

  **Call shape [`bsequence_circshift`](../../docs/core_catalog/bindings/audio.lm2#L5642):**

  ```lm2
  audio\dsp\liquid_dsp\bsequence_circshift(input__bs)
  ```

  **C implementation:** [bsequence.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fbsequence.c&lang=en#line-175)

  Source: [bsequence.c:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fbsequence.c&lang=en#line-174) · [liquid.h:10597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10597) · [LMX adapter: audio.lm2:5635](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5635)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5d9c4bd6555d4662).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10598 (liquid_dsp: bsequence_circshift)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10598) · [LMX adapter: audio.lm2:5635](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5635)

- [`audio\dsp\bsequence_correlate`](../../docs/core_catalog/bindings/audio.lm2#L5631)

  Correlate two binary sequences together

  **Call shape [`bsequence_correlate`](../../docs/core_catalog/bindings/audio.lm2#L5631):**

  ```lm2
  audio\dsp\liquid_dsp\bsequence_correlate(input__bs1 input__bs2)
  ```

  **C implementation:** [bsequence.c:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fbsequence.c&lang=en#line-186)

  Source: [bsequence.c:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fbsequence.c&lang=en#line-185) · [liquid.h:10600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10600) · [LMX adapter: audio.lm2:5622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5622)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1cf2ae0af5169bd1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10601 (liquid_dsp: bsequence_correlate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10601) · [LMX adapter: audio.lm2:5622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5622)

- [`audio\dsp\bsequence_create`](../../docs/core_catalog/bindings/audio.lm2#L33486)

  Create a binary sequence of a specific length (number of bits)

  **Call shape [`bsequence_create`](../../docs/core_catalog/bindings/audio.lm2#L33486):**

  ```lm2
  audio\dsp\liquid_dsp\bsequence_create(input_num_bits)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Create a binary sequence of a specific length

  </details>

  **C implementation:** [bsequence.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fbsequence.c&lang=en#line-46)

  Source: [bsequence.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fbsequence.c&lang=en#line-45) · [liquid.h:10577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10577) · [LMX adapter: audio.lm2:33480](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-33480)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a2aca2d24ad77ce1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10578 (liquid_dsp: bsequence_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10578) · [LMX adapter: audio.lm2:33480](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-33480)

- [`audio\dsp\bsequence_create_ccodes`](../../docs/core_catalog/bindings/audio.lm2#L5592)

  Complementary codes

  **Call shape [`bsequence_create_ccodes`](../../docs/core_catalog/bindings/audio.lm2#L5592):**

  ```lm2
  audio\dsp\liquid_dsp\bsequence_create_ccodes(input__a input__b)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  initialize two sequences to complementary codes.  sequences must
  be of length at least 8 and a power of 2 (e.g. 8, 16, 32, 64,...)

  initialize two sequences to complementary codes.  sequences must
  be of length at least 8 and a power of 2 (e.g. 8, 16, 32, 64,...)

  </details>

  **C implementation:** [bsequence.c:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fbsequence.c&lang=en#line-293)

  Source: [bsequence.c:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fbsequence.c&lang=en#line-291) · [liquid.h:10618](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10618) · [LMX adapter: audio.lm2:5585](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5585)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_be62df859125b8d3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10624 (liquid_dsp: bsequence_create_ccodes)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10624) · [LMX adapter: audio.lm2:5585](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5585)

- [`audio\dsp\bsequence_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5649)

  Free memory in a binary sequence

  **Call shape [`bsequence_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5649):**

  ```lm2
  audio\dsp\liquid_dsp\bsequence_destroy(input__bs)
  ```

  **C implementation:** [bsequence.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fbsequence.c&lang=en#line-82)

  Source: [bsequence.c:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fbsequence.c&lang=en#line-81) · [liquid.h:10580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10580) · [LMX adapter: audio.lm2:5635](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5635)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4da9587544a653fa).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10581 (liquid_dsp: bsequence_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10581) · [LMX adapter: audio.lm2:5635](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5635)

- [`audio\dsp\bsequence_get_length`](../../docs/core_catalog/bindings/audio.lm2#L5681)

  Gen length of binary sequence object (number of bits)

  **Call shape [`bsequence_get_length`](../../docs/core_catalog/bindings/audio.lm2#L5681):**

  ```lm2
  audio\dsp\liquid_dsp\bsequence_get_length(input__bs)
  ```

  <a id="worked-capi_4c69b4b0a0cd079b"></a>
  **LMX example · `bsequence_get_length`**

  Compare the result of `bsequence_get_length` with a threshold of 16, including the boundary.

  ```lm2
  uint: measured := audio\dsp\liquid_dsp\bsequence_get_length(_bs)
  int: atLeast16 := measured >= 16
  ```

  The test is false for 15 and true for 16. The measured value remains available.

  <details>
  <summary>Details from the library documentation</summary>

  return the number of ones in a sequence

  </details>

  **C implementation:** [bsequence.c:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fbsequence.c&lang=en#line-269)

  Source: [bsequence.c:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fbsequence.c&lang=en#line-268) · [liquid.h:10612](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10612) · [LMX adapter: audio.lm2:5667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5667)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4c69b4b0a0cd079b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10613 (liquid_dsp: bsequence_get_length)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10613) · [LMX adapter: audio.lm2:5667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5667)

- [`audio\dsp\bsequence_index`](../../docs/core_catalog/bindings/audio.lm2#L11903)

  Gen bit value of binary sequence indexed a particular bit

  **Call shape [`bsequence_index`](../../docs/core_catalog/bindings/audio.lm2#L11903):**

  ```lm2
  audio\dsp\liquid_dsp\bsequence_index(input__bs input__i)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  return the i-th bit of the sequence

  </details>

  **C implementation:** [bsequence.c:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fbsequence.c&lang=en#line-275)

  Source: [bsequence.c:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fbsequence.c&lang=en#line-274) · [liquid.h:10615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10615) · [LMX adapter: audio.lm2:11894](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11894)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2418e77c616362a1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10616 (liquid_dsp: bsequence_index)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10616) · [LMX adapter: audio.lm2:11894](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11894)

- [`audio\dsp\bsequence_init`](../../docs/core_catalog/bindings/audio.lm2#L11876)

  initialize sequence on external array

  **Call shape [`bsequence_init`](../../docs/core_catalog/bindings/audio.lm2#L11876):**

  ```lm2
  audio\dsp\liquid_dsp\bsequence_init(input__bs input__v)
  ```

  **C implementation:** [bsequence.c:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fbsequence.c&lang=en#line-96)

  Source: [bsequence.c:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fbsequence.c&lang=en#line-95) · [liquid.h:10586](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10586) · [LMX adapter: audio.lm2:11867](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11867)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_345b1fcda6e4e9b5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10587 (liquid_dsp: bsequence_init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10587) · [LMX adapter: audio.lm2:11867](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11867)

- [`audio\dsp\bsequence_init_msequence`](../../docs/core_catalog/bindings/audio.lm2#L11862)

  Initialize a bsequence object on an msequence object

  **Call shape [`bsequence_init_msequence`](../../docs/core_catalog/bindings/audio.lm2#L11862):**

  ```lm2
  audio\dsp\liquid_dsp\bsequence_init_msequence(input__bs input__ms)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  initialize a bsequence object on an msequence object

  </details>

  **C implementation:** [msequence.c:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fmsequence.c&lang=en#line-201)

  Source: [msequence.c:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fmsequence.c&lang=en#line-198) · [liquid.h:10701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10701) · [LMX adapter: audio.lm2:11854](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11854)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ae8a9119ba2c2c25).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10704 (liquid_dsp: bsequence_init_msequence)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10704) · [LMX adapter: audio.lm2:11854](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11854)

- [`audio\dsp\bsequence_mul`](../../docs/core_catalog/bindings/audio.lm2#L5618)

  compute the binary multiplication of two bit sequences

  **Call shape [`bsequence_mul`](../../docs/core_catalog/bindings/audio.lm2#L5618):**

  ```lm2
  audio\dsp\liquid_dsp\bsequence_mul(input__bs1 input__bs2 input__bs3)
  ```

  **C implementation:** [bsequence.c:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fbsequence.c&lang=en#line-235)

  Source: [bsequence.c:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fbsequence.c&lang=en#line-234) · [liquid.h:10606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10606) · [LMX adapter: audio.lm2:5596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5596)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_cb80916913c4eecd).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10607 (liquid_dsp: bsequence_mul)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10607) · [LMX adapter: audio.lm2:5596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5596)

- [`audio\dsp\bsequence_print`](../../docs/core_catalog/bindings/audio.lm2#L5656)

  Print sequence to the screen

  **Call shape [`bsequence_print`](../../docs/core_catalog/bindings/audio.lm2#L5656):**

  ```lm2
  audio\dsp\liquid_dsp\bsequence_print(input__bs)
  ```

  **C implementation:** [bsequence.c:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fbsequence.c&lang=en#line-117)

  Source: [bsequence.c:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fbsequence.c&lang=en#line-116) · [liquid.h:10590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10590) · [LMX adapter: audio.lm2:5635](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5635)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9a942f614e417184).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10591 (liquid_dsp: bsequence_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10591) · [LMX adapter: audio.lm2:5635](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5635)

- [`audio\dsp\bsequence_push`](../../docs/core_catalog/bindings/audio.lm2#L11890)

  Push bit into to back of a binary sequence

  **Call shape [`bsequence_push`](../../docs/core_catalog/bindings/audio.lm2#L11890):**

  ```lm2
  audio\dsp\liquid_dsp\bsequence_push(input__bs input__bit)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  push bits in from the right

  </details>

  **C implementation:** [bsequence.c:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fbsequence.c&lang=en#line-147)

  Source: [bsequence.c:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fbsequence.c&lang=en#line-146) · [liquid.h:10593](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10593) · [LMX adapter: audio.lm2:11881](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11881)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_872e375916b77270).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10594 (liquid_dsp: bsequence_push)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10594) · [LMX adapter: audio.lm2:11881](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11881)

- [`audio\dsp\bsequence_reset`](../../docs/core_catalog/bindings/audio.lm2#L5663)

  Clear binary sequence (set to 0's)

  **Call shape [`bsequence_reset`](../../docs/core_catalog/bindings/audio.lm2#L5663):**

  ```lm2
  audio\dsp\liquid_dsp\bsequence_reset(input__bs)
  ```

  **C implementation:** [bsequence.c:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fbsequence.c&lang=en#line-89)

  Source: [liquid.h:10583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10583) · [LMX adapter: audio.lm2:5635](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5635) · [liquid.h:10584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10584) · [LMX adapter: audio.lm2:5635](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5635)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a50047106dfe1819).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10584 (liquid_dsp: bsequence_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10584) · [LMX adapter: audio.lm2:5635](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5635)

- [`audio\dsp\msequence_advance`](../../docs/core_catalog/bindings/audio.lm2#L28419)

  Advance msequence on shift register, returning output bit

  **Call shape [`msequence_advance`](../../docs/core_catalog/bindings/audio.lm2#L28419):**

  ```lm2
  audio\dsp\liquid_dsp\msequence_advance(input__ms)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  advance msequence on shift register, returning output bit

  </details>

  **C implementation:** [msequence.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fmsequence.c&lang=en#line-163)

  Source: [msequence.c:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fmsequence.c&lang=en#line-162) · [liquid.h:10688](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10688) · [LMX adapter: audio.lm2:28413](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28413)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_8d9f9b25fed9cc90).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10689 (liquid_dsp: msequence_advance)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10689) · [LMX adapter: audio.lm2:28413](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28413)

- [`audio\dsp\msequence_copy`](../../docs/core_catalog/bindings/audio.lm2#L28459)

  Copy maximal-length sequence (m-sequence) object

  **Call shape [`msequence_copy`](../../docs/core_catalog/bindings/audio.lm2#L28459):**

  ```lm2
  audio\dsp\liquid_dsp\msequence_copy(input_q_orig)
  ```

  **C implementation:** [msequence.c:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fmsequence.c&lang=en#line-75)

  Source: [msequence.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fmsequence.c&lang=en#line-74) · [liquid.h:10673](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10673) · [LMX adapter: audio.lm2:28453](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28453)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_cb072beb04219c47).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10674 (liquid_dsp: msequence_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10674) · [LMX adapter: audio.lm2:28453](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28453)

- [`audio\dsp\msequence_create`](../../docs/core_catalog/bindings/audio.lm2#L32898)

  Create a maximal-length sequence (m-sequence) object with an internal shift register length of _m bits.

  **Call shape [`msequence_create`](../../docs/core_catalog/bindings/audio.lm2#L32898):**

  ```lm2
  audio\dsp\liquid_dsp\msequence_create(input__m input__g input__a)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  create a maximal-length sequence (m-sequence) object with
  an internal shift register length of _m bits.

  </details>

  **C implementation:** [msequence.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fmsequence.c&lang=en#line-51)

  Source: [msequence.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fmsequence.c&lang=en#line-46) · [liquid.h:10664](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10664) · [LMX adapter: audio.lm2:32890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32890)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_edd1ed5da4836521).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10669 (liquid_dsp: msequence_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10669) · [LMX adapter: audio.lm2:32890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32890)

- [`audio\dsp\msequence_create_default`](../../docs/core_catalog/bindings/audio.lm2#L32942)

  Creates a default maximal-length sequence

  **Call shape [`msequence_create_default`](../../docs/core_catalog/bindings/audio.lm2#L32942):**

  ```lm2
  audio\dsp\liquid_dsp\msequence_create_default(input__m)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  creates a default maximal-length sequence

  </details>

  **C implementation:** [msequence.c:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fmsequence.c&lang=en#line-105)

  Source: [msequence.c:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fmsequence.c&lang=en#line-104) · [liquid.h:10679](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10679) · [LMX adapter: audio.lm2:32935](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32935)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2b96ab5786b33c45).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10680 (liquid_dsp: msequence_create_default)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10680) · [LMX adapter: audio.lm2:32935](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32935)

- [`audio\dsp\msequence_create_genpoly`](../../docs/core_catalog/bindings/audio.lm2#L32654)

  create a maximal-length sequence (m-sequence) object from a generator polynomial

  **Call shape [`msequence_create_genpoly`](../../docs/core_catalog/bindings/audio.lm2#L32654):**

  ```lm2
  audio\dsp\liquid_dsp\msequence_create_genpoly(input__g)
  ```

  **C implementation:** [msequence.c:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fmsequence.c&lang=en#line-88)

  Source: [msequence.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fmsequence.c&lang=en#line-87) · [liquid.h:10676](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10676) · [LMX adapter: audio.lm2:32648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32648)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ca85b03af5b2cc32).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10677 (liquid_dsp: msequence_create_genpoly)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10677) · [LMX adapter: audio.lm2:32648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32648)

- [`audio\dsp\msequence_destroy`](../../docs/core_catalog/bindings/audio.lm2#L28393)

  Destroy an msequence object, freeing all internal memory

  **Call shape [`msequence_destroy`](../../docs/core_catalog/bindings/audio.lm2#L28393):**

  ```lm2
  audio\dsp\liquid_dsp\msequence_destroy(input__m)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  destroy an msequence object, freeing all internal memory

  </details>

  **C implementation:** [msequence.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fmsequence.c&lang=en#line-148)

  Source: [msequence.c:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fmsequence.c&lang=en#line-147) · [liquid.h:10682](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10682) · [LMX adapter: audio.lm2:28387](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28387)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_8903546f590f25e0).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10683 (liquid_dsp: msequence_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10683) · [LMX adapter: audio.lm2:28387](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28387)

- [`audio\dsp\msequence_generate_symbol`](../../docs/core_catalog/bindings/audio.lm2#L18321)

  Generate pseudo-random symbol from shift register by advancing _bps bits and returning compacted symbol

  **Call shape [`msequence_generate_symbol`](../../docs/core_catalog/bindings/audio.lm2#L18321):**

  ```lm2
  audio\dsp\liquid_dsp\msequence_generate_symbol(input__ms input__bps)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  generate pseudo-random symbol from shift register

  </details>

  **C implementation:** [msequence.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fmsequence.c&lang=en#line-179)

  Source: [msequence.c:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fmsequence.c&lang=en#line-176) · [liquid.h:10691](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10691) · [LMX adapter: audio.lm2:18313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-18313)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_60a99df51a6d3bcc).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10695 (liquid_dsp: msequence_generate_symbol)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10695) · [LMX adapter: audio.lm2:18313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-18313)

- [`audio\dsp\msequence_genpoly_period`](../../docs/core_catalog/bindings/audio.lm2#L32611)

  Measure the period of a generator polynomial

  **Call shape [`msequence_genpoly_period`](../../docs/core_catalog/bindings/audio.lm2#L32611):**

  ```lm2
  audio\dsp\liquid_dsp\msequence_genpoly_period(input__g)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  measure the period of a generator polynomial

  </details>

  **C implementation:** [msequence.c:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fmsequence.c&lang=en#line-268)

  Source: [msequence.c:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fmsequence.c&lang=en#line-267) · [liquid.h:10726](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10726) · [LMX adapter: audio.lm2:32605](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32605)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5fccf46c449a3b08).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10727 (liquid_dsp: msequence_genpoly_period)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10727) · [LMX adapter: audio.lm2:32605](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32605)

- [`audio\dsp\msequence_get_genpoly`](../../docs/core_catalog/bindings/audio.lm2#L28425)

  Get the generator polynomial, g

  **Call shape [`msequence_get_genpoly`](../../docs/core_catalog/bindings/audio.lm2#L28425):**

  ```lm2
  audio\dsp\liquid_dsp\msequence_get_genpoly(input__ms)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  get the generator polynomial, g

  </details>

  **C implementation:** [msequence.c:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fmsequence.c&lang=en#line-226)

  Source: [msequence.c:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fmsequence.c&lang=en#line-225) · [liquid.h:10713](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10713) · [LMX adapter: audio.lm2:28413](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28413)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_570c540fcc44253b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10714 (liquid_dsp: msequence_get_genpoly)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10714) · [LMX adapter: audio.lm2:28413](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28413)

- [`audio\dsp\msequence_get_genpoly_length`](../../docs/core_catalog/bindings/audio.lm2#L28431)

  Get the length of the generator polynomial, g (m)

  **Call shape [`msequence_get_genpoly_length`](../../docs/core_catalog/bindings/audio.lm2#L28431):**

  ```lm2
  audio\dsp\liquid_dsp\msequence_get_genpoly_length(input__ms)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  get the length of the generator polynomial, g (m)

  </details>

  **C implementation:** [msequence.c:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fmsequence.c&lang=en#line-214)

  Source: [msequence.c:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fmsequence.c&lang=en#line-213) · [liquid.h:10707](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10707) · [LMX adapter: audio.lm2:28413](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28413)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4329d30780ada9e5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10708 (liquid_dsp: msequence_get_genpoly_length)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10708) · [LMX adapter: audio.lm2:28413](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28413)

- [`audio\dsp\msequence_get_length`](../../docs/core_catalog/bindings/audio.lm2#L28437)

  Get the length of the sequence (n=2^m-1)

  **Call shape [`msequence_get_length`](../../docs/core_catalog/bindings/audio.lm2#L28437):**

  ```lm2
  audio\dsp\liquid_dsp\msequence_get_length(input__ms)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  get the length of the sequence

  </details>

  **C implementation:** [msequence.c:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fmsequence.c&lang=en#line-220)

  Source: [msequence.c:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fmsequence.c&lang=en#line-219) · [liquid.h:10710](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10710) · [LMX adapter: audio.lm2:28413](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28413)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f524f7873d76bcd2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10711 (liquid_dsp: msequence_get_length)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10711) · [LMX adapter: audio.lm2:28413](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28413)

- [`audio\dsp\msequence_get_state`](../../docs/core_catalog/bindings/audio.lm2#L28443)

  Get the internal state of the sequence

  **Call shape [`msequence_get_state`](../../docs/core_catalog/bindings/audio.lm2#L28443):**

  ```lm2
  audio\dsp\liquid_dsp\msequence_get_state(input__ms)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  get the internal state of the sequence

  </details>

  **C implementation:** [msequence.c:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fmsequence.c&lang=en#line-232)

  Source: [msequence.c:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fmsequence.c&lang=en#line-231) · [liquid.h:10716](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10716) · [LMX adapter: audio.lm2:28413](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28413)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d2dd82ce96e4b584).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10717 (liquid_dsp: msequence_get_state)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10717) · [LMX adapter: audio.lm2:28413](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28413)

- [`audio\dsp\msequence_measure_period`](../../docs/core_catalog/bindings/audio.lm2#L28449)

  Measure the period the shift register (should be 2^m-1 with a proper generator polynomial)

  **Call shape [`msequence_measure_period`](../../docs/core_catalog/bindings/audio.lm2#L28449):**

  ```lm2
  audio\dsp\liquid_dsp\msequence_measure_period(input__ms)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  measure the period the shift register (should be 2^m-1 with a proper generator polynomial)

  </details>

  **C implementation:** [msequence.c:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fmsequence.c&lang=en#line-249)

  Source: [msequence.c:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fmsequence.c&lang=en#line-248) · [liquid.h:10723](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10723) · [LMX adapter: audio.lm2:28413](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28413)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e96d58c59441ebd2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10724 (liquid_dsp: msequence_measure_period)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10724) · [LMX adapter: audio.lm2:28413](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28413)

- [`audio\dsp\msequence_print`](../../docs/core_catalog/bindings/audio.lm2#L28399)

  Prints the sequence's internal state to the screen

  **Call shape [`msequence_print`](../../docs/core_catalog/bindings/audio.lm2#L28399):**

  ```lm2
  audio\dsp\liquid_dsp\msequence_print(input__m)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  prints the sequence's internal state to the screen

  </details>

  **C implementation:** [msequence.c:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fmsequence.c&lang=en#line-155)

  Source: [msequence.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fmsequence.c&lang=en#line-154) · [liquid.h:10685](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10685) · [LMX adapter: audio.lm2:28387](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28387)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_98f515fdcce012d6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10686 (liquid_dsp: msequence_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10686) · [LMX adapter: audio.lm2:28387](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28387)

- [`audio\dsp\msequence_reset`](../../docs/core_catalog/bindings/audio.lm2#L28409)

  Reset msequence shift register to original state, typically '1'

  **Call shape [`msequence_reset`](../../docs/core_catalog/bindings/audio.lm2#L28409):**

  ```lm2
  audio\dsp\liquid_dsp\msequence_reset(input__ms)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  reset msequence shift register to original state, typically '1'

  </details>

  **C implementation:** [msequence.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fmsequence.c&lang=en#line-192)

  Source: [msequence.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fmsequence.c&lang=en#line-191) · [liquid.h:10698](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10698) · [LMX adapter: audio.lm2:28403](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28403)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2b415475fe461694).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10699 (liquid_dsp: msequence_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10699) · [LMX adapter: audio.lm2:28403](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28403)

- [`audio\dsp\msequence_set_state`](../../docs/core_catalog/bindings/audio.lm2#L18309)

  Set the internal state of the sequence

  **Call shape [`msequence_set_state`](../../docs/core_catalog/bindings/audio.lm2#L18309):**

  ```lm2
  audio\dsp\liquid_dsp\msequence_set_state(input__ms input__a)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  set the internal state of the sequence

  </details>

  **C implementation:** [msequence.c:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fmsequence.c&lang=en#line-238)

  Source: [msequence.c:237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fmsequence.c&lang=en#line-237) · [liquid.h:10719](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10719) · [LMX adapter: audio.lm2:18301](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-18301)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2f7936029a06b6e5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10720 (liquid_dsp: msequence_set_state)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10720) · [LMX adapter: audio.lm2:18301](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-18301)

<a id="purpose-windows"></a>
## Window functions

A window function gives a sample's weight within a finite block. Spectral analysis applies those weights to the samples of the selected window.

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_i`, `_wlen` | Window sample index and full window length in samples. |
| `_beta`, `_as`, `_t`, `_dt`, `_arg`, `_type` | Selected window parameters: shape, attenuation in dB or fractional offset; `_type` selects the window family. |
| `_v`, `_n` | For a `window` object, samples being appended and their count; reading returns the current contiguous window region. |

- [`audio\dsp\blackmanharris`](../../docs/core_catalog/bindings/audio.lm2#L32702)

  **Call shape [`blackmanharris`](../../docs/core_catalog/bindings/audio.lm2#L32702):**

  ```lm2
  audio\dsp\liquid_dsp\blackmanharris(input__i input__wlen)
  ```

  **C implementation:** [windows.c:383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fwindows.c&lang=en#line-383)

  Source: [liquid.h:7979](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7979) · [LMX adapter: audio.lm2:32696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32696) · [windows.c:383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fwindows.c&lang=en#line-383)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_eb3a8fb5c02aba7f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7979 (liquid_dsp: blackmanharris)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7979) · [LMX adapter: audio.lm2:32696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32696)

- [`audio\dsp\blackmanharris7`](../../docs/core_catalog/bindings/audio.lm2#L32708)

  **Call shape [`blackmanharris7`](../../docs/core_catalog/bindings/audio.lm2#L32708):**

  ```lm2
  audio\dsp\liquid_dsp\blackmanharris7(input__i input__wlen)
  ```

  **C implementation:** [windows.c:386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fwindows.c&lang=en#line-386)

  Source: [liquid.h:7980](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7980) · [LMX adapter: audio.lm2:32696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32696) · [windows.c:386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fwindows.c&lang=en#line-386)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3bf9eb5810615c0d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7980 (liquid_dsp: blackmanharris7)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7980) · [LMX adapter: audio.lm2:32696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32696)

- [`audio\dsp\flattop`](../../docs/core_catalog/bindings/audio.lm2#L32714)

  **Call shape [`flattop`](../../docs/core_catalog/bindings/audio.lm2#L32714):**

  ```lm2
  audio\dsp\liquid_dsp\flattop(input__i input__wlen)
  ```

  **C implementation:** [windows.c:389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fwindows.c&lang=en#line-389)

  Source: [liquid.h:7981](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7981) · [LMX adapter: audio.lm2:32696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32696) · [windows.c:389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fwindows.c&lang=en#line-389)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d69d076b56c60874).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7981 (liquid_dsp: flattop)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7981) · [LMX adapter: audio.lm2:32696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32696)

- [`audio\dsp\hann`](../../docs/core_catalog/bindings/audio.lm2#L32726)

  **Call shape [`hann`](../../docs/core_catalog/bindings/audio.lm2#L32726):**

  ```lm2
  audio\dsp\liquid_dsp\hann(input__i input__wlen)
  ```

  **C implementation:** [windows.c:380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fwindows.c&lang=en#line-380)

  Source: [liquid.h:7978](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7978) · [LMX adapter: audio.lm2:32696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32696) · [windows.c:380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fwindows.c&lang=en#line-380)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_8311e57dfc27fa6a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7978 (liquid_dsp: hann)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7978) · [LMX adapter: audio.lm2:32696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32696)

- [`audio\dsp\kaiser`](../../docs/core_catalog/bindings/audio.lm2#L27286)

  shim to support legacy APIs (backwards compatible with 1.3.2)

  **Call shape [`kaiser`](../../docs/core_catalog/bindings/audio.lm2#L27286):**

  ```lm2
  audio\dsp\liquid_dsp\kaiser(input__i input__wlen input__beta input__dt)
  ```

  **C implementation:** [windows.c:374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fwindows.c&lang=en#line-374)

  Source: [windows.c:372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fwindows.c&lang=en#line-372) · [liquid.h:7975](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7975) · [LMX adapter: audio.lm2:27275](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27275)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_7e41c2983bac8fae).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Window function](https://en.wikipedia.org/wiki/Window_function) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7976 (liquid_dsp: kaiser)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7976) · [LMX adapter: audio.lm2:27275](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27275)

- [`audio\dsp\kaiser_beta_As`](../../docs/core_catalog/bindings/audio.lm2#L8845)

  returns the Kaiser window beta factor give the filter's target stop-band attenuation (As) [Vaidyanathan:1993]

  **Call shape [`kaiser_beta_As`](../../docs/core_catalog/bindings/audio.lm2#L8845):**

  ```lm2
  audio\dsp\liquid_dsp\kaiser_beta_As(input__as)
  ```

  <a id="worked-capi_313e5472dee0cf67"></a>
  **LMX example · `kaiser_beta_As`**

  Measure how far the result of `kaiser_beta_As` lies from `reference`.

  ```lm2
  float:
      observed := audio\dsp\liquid_dsp\kaiser_beta_As(_as)
      difference := observed - reference
  ```

  The sign gives the direction. For 2.5 and 2 the difference is 0.5.

  <details>
  <summary>Details from the library documentation</summary>

  returns the Kaiser window beta factor give the filter's target
  stop-band attenuation (_as) [Vaidyanathan:1993]

  </details>

  **C implementation:** [firdes.c:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdes.c&lang=en#line-248)

  Source: [firdes.c:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdes.c&lang=en#line-245) · [liquid.h:2646](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2646) · [LMX adapter: audio.lm2:8839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8839)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_313e5472dee0cf67).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Window function](https://en.wikipedia.org/wiki/Window_function) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:2649 (liquid_dsp: kaiser_beta_As)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2649) · [LMX adapter: audio.lm2:8839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8839)

- [`audio\dsp\kbd`](../../docs/core_catalog/bindings/audio.lm2#L27096)

  **Call shape [`kbd`](../../docs/core_catalog/bindings/audio.lm2#L27096):**

  ```lm2
  audio\dsp\liquid_dsp\kbd(input__i input__wlen input__beta)
  ```

  **C implementation:** [windows.c:398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fwindows.c&lang=en#line-398)

  Source: [liquid.h:7984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7984) · [LMX adapter: audio.lm2:27088](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27088) · [windows.c:398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fwindows.c&lang=en#line-398)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3dce0343f807f168).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7984 (liquid_dsp: kbd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7984) · [LMX adapter: audio.lm2:27088](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27088)

- [`audio\dsp\kbd_window`](../../docs/core_catalog/bindings/audio.lm2#L26179)

  **Call shape [`kbd_window`](../../docs/core_catalog/bindings/audio.lm2#L26179):**

  ```lm2
  audio\dsp\liquid_dsp\kbd_window(input__wlen input__beta input__w)
  ```

  **C implementation:** [windows.c:401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fwindows.c&lang=en#line-401)

  Source: [liquid.h:7985](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7985) · [LMX adapter: audio.lm2:26170](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26170) · [windows.c:401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fwindows.c&lang=en#line-401)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_005937bc3daca490).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Window function](https://en.wikipedia.org/wiki/Window_function) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7985 (liquid_dsp: kbd_window)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7985) · [LMX adapter: audio.lm2:26170](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26170)

- [`audio\dsp\liquid_blackmanharris`](../../docs/core_catalog/bindings/audio.lm2#L32733)

  Blackman-harris window

  **Call shape [`liquid_blackmanharris`](../../docs/core_catalog/bindings/audio.lm2#L32733):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_blackmanharris(input__i input__wlen)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Blackman-harris window [harris:1978]

  </details>

  **C implementation:** [windows.c:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fwindows.c&lang=en#line-262)

  Source: [windows.c:261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fwindows.c&lang=en#line-261) · [liquid.h:7925](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7925) · [LMX adapter: audio.lm2:32696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32696)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_7b89ee57c14b8326).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7928 (liquid_dsp: liquid_blackmanharris)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7928) · [LMX adapter: audio.lm2:32696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32696)

- [`audio\dsp\liquid_blackmanharris7`](../../docs/core_catalog/bindings/audio.lm2#L32740)

  7th order Blackman-harris window

  **Call shape [`liquid_blackmanharris7`](../../docs/core_catalog/bindings/audio.lm2#L32740):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_blackmanharris7(input__i input__wlen)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  7th-order Blackman-harris window

  </details>

  **C implementation:** [windows.c:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fwindows.c&lang=en#line-283)

  Source: [windows.c:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fwindows.c&lang=en#line-282) · [liquid.h:7931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7931) · [LMX adapter: audio.lm2:32696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32696)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2e3018c00f2f56e4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7934 (liquid_dsp: liquid_blackmanharris7)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7934) · [LMX adapter: audio.lm2:32696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32696)

- [`audio\dsp\liquid_flattop`](../../docs/core_catalog/bindings/audio.lm2#L32747)

  Flat-top window

  **Call shape [`liquid_flattop`](../../docs/core_catalog/bindings/audio.lm2#L32747):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_flattop(input__i input__wlen)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Flat-top window

  </details>

  **C implementation:** [windows.c:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fwindows.c&lang=en#line-306)

  Source: [windows.c:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fwindows.c&lang=en#line-305) · [liquid.h:7937](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7937) · [LMX adapter: audio.lm2:32696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32696)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3ac2f5c0bd0fdbfa).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7940 (liquid_dsp: liquid_flattop)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7940) · [LMX adapter: audio.lm2:32696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32696)

- [`audio\dsp\liquid_hann`](../../docs/core_catalog/bindings/audio.lm2#L32761)

  Hann window

  **Call shape [`liquid_hann`](../../docs/core_catalog/bindings/audio.lm2#L32761):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_hann(input__i input__wlen)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Hann window

  </details>

  **C implementation:** [windows.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fwindows.c&lang=en#line-247)

  Source: [windows.c:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fwindows.c&lang=en#line-246) · [liquid.h:7919](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7919) · [LMX adapter: audio.lm2:32696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32696)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_66ff91e28b43f5fa).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7922 (liquid_dsp: liquid_hann)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7922) · [LMX adapter: audio.lm2:32696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32696)

- [`audio\dsp\liquid_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L27104)

  Kaiser window

  **Call shape [`liquid_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L27104):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_kaiser(input__i input__wlen input__beta)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Kaiser window [Kaiser:1980]

  </details>

  **C implementation:** [windows.c:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fwindows.c&lang=en#line-212)

  Source: [windows.c:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fwindows.c&lang=en#line-208) · [liquid.h:7905](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7905) · [LMX adapter: audio.lm2:27088](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27088)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_28ed69cd01c37fa4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Window function](https://en.wikipedia.org/wiki/Window_function) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7909 (liquid_dsp: liquid_kaiser)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7909) · [LMX adapter: audio.lm2:27088](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27088)

- [`audio\dsp\liquid_kbd`](../../docs/core_catalog/bindings/audio.lm2#L27112)

  Kaiser-Bessel derived window (single sample)

  **Call shape [`liquid_kbd`](../../docs/core_catalog/bindings/audio.lm2#L27112):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_kbd(input__i input__wlen input__beta)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Kaiser-Bessel derived window
  TODO add reference

  </details>

  **C implementation:** [windows.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fwindows.c&lang=en#line-128)

  Source: [windows.c:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fwindows.c&lang=en#line-126) · [liquid.h:7959](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7959) · [LMX adapter: audio.lm2:27088](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27088)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ea969a4b633a897a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7963 (liquid_dsp: liquid_kbd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7963) · [LMX adapter: audio.lm2:27088](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27088)

- [`audio\dsp\liquid_kbd_window`](../../docs/core_catalog/bindings/audio.lm2#L26187)

  Kaiser-Bessel derived window (full window)

  **Call shape [`liquid_kbd_window`](../../docs/core_catalog/bindings/audio.lm2#L26187):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_kbd_window(input__wlen input__beta input__w)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Kaiser-Bessel derived window (full window function)
  TODO add reference

  </details>

  **C implementation:** [windows.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fwindows.c&lang=en#line-168)

  Source: [windows.c:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fwindows.c&lang=en#line-166) · [liquid.h:7967](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7967) · [LMX adapter: audio.lm2:26170](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26170)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ce3d526a88122cc1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Window function](https://en.wikipedia.org/wiki/Window_function) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7971 (liquid_dsp: liquid_kbd_window)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7971) · [LMX adapter: audio.lm2:26170](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26170)

- [`audio\dsp\liquid_rcostaper_window`](../../docs/core_catalog/bindings/audio.lm2#L32685)

  raised-cosine tapering window

  **Call shape [`liquid_rcostaper_window`](../../docs/core_catalog/bindings/audio.lm2#L32685):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_rcostaper_window(input__i input__wlen input__t)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  raised-cosine tapering window

  </details>

  **C implementation:** [windows.c:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fwindows.c&lang=en#line-351)

  Source: [windows.c:347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fwindows.c&lang=en#line-347) · [liquid.h:7951](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7951) · [LMX adapter: audio.lm2:32677](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32677)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9fe5ac896236178b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Window function](https://en.wikipedia.org/wiki/Window_function) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7955 (liquid_dsp: liquid_rcostaper_window)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7955) · [LMX adapter: audio.lm2:32677](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32677)

- [`audio\dsp\liquid_rcostaper_windowf`](../../docs/core_catalog/bindings/audio.lm2#L32692)

  **Call shape [`liquid_rcostaper_windowf`](../../docs/core_catalog/bindings/audio.lm2#L32692):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_rcostaper_windowf(input__i input__wlen input__t)
  ```

  **C implementation:** [windows.c:395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fwindows.c&lang=en#line-395)

  Source: [liquid.h:7983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7983) · [LMX adapter: audio.lm2:32677](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32677) · [windows.c:395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fwindows.c&lang=en#line-395)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a73a7a2079c2249d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Window function](https://en.wikipedia.org/wiki/Window_function) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7983 (liquid_dsp: liquid_rcostaper_windowf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7983) · [LMX adapter: audio.lm2:32677](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32677)

- [`audio\dsp\liquid_windowf`](../../docs/core_catalog/bindings/audio.lm2#L18140)

  generic window function given type

  **Call shape [`liquid_windowf`](../../docs/core_catalog/bindings/audio.lm2#L18140):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_windowf(input__type input__i input__wlen input__arg)
  ```

  **C implementation:** [windows.c:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fwindows.c&lang=en#line-104)

  Source: [windows.c:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fwindows.c&lang=en#line-99) · [liquid.h:7895](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7895) · [LMX adapter: audio.lm2:18129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-18129)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c16c9b23c32b919b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Window function](https://en.wikipedia.org/wiki/Window_function) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7900 (liquid_dsp: liquid_windowf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7900) · [LMX adapter: audio.lm2:18129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-18129)

- [`audio\dsp\windowcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L33695)

  Copy object including all internal objects and state

  **Call shape [`windowcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L33695):**

  ```lm2
  audio\dsp\liquid_dsp\windowcf_copy(input__q)
  ```

  **C implementation:** [window.proto.c:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fwindow.proto.c&lang=en#line-111)

  Source: [liquid.h:1016](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1016) · [LMX adapter: audio.lm2:33689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-33689) · [liquid.h:1077](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1077) · [LMX adapter: audio.lm2:33689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-33689)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_465eb8ef106cadda).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Window function](https://en.wikipedia.org/wiki/Window_function) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1077 (liquid_dsp: windowcf_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1077) · [LMX adapter: audio.lm2:33689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-33689)

- [`audio\dsp\windowcf_create`](../../docs/core_catalog/bindings/audio.lm2#L33134)

  Create window buffer object of a fixed length. Samples may be pushed into the buffer which retains the most recent \(n\) samples.

  **Call shape [`windowcf_create`](../../docs/core_catalog/bindings/audio.lm2#L33134):**

  ```lm2
  audio\dsp\liquid_dsp\windowcf_create(input__n)
  ```

  **C implementation:** [window.proto.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fwindow.proto.c&lang=en#line-45)

  Source: [liquid.h:1000](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1000) · [LMX adapter: audio.lm2:33127](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-33127) · [liquid.h:1077](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1077) · [LMX adapter: audio.lm2:33127](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-33127)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2d4c55e1092d3d54).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Window function](https://en.wikipedia.org/wiki/Window_function) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1077 (liquid_dsp: windowcf_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1077) · [LMX adapter: audio.lm2:33127](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-33127)

- [`audio\dsp\windowcf_debug_print`](../../docs/core_catalog/bindings/audio.lm2#L33705)

  Print window object to stdout (with extra information)

  **Call shape [`windowcf_debug_print`](../../docs/core_catalog/bindings/audio.lm2#L33705):**

  ```lm2
  audio\dsp\liquid_dsp\windowcf_debug_print(input__q)
  ```

  **C implementation:** [window.proto.c:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fwindow.proto.c&lang=en#line-155)

  Source: [liquid.h:1025](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1025) · [LMX adapter: audio.lm2:33699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-33699) · [liquid.h:1077](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1077) · [LMX adapter: audio.lm2:33699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-33699)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b0f654a821973ae2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Window function](https://en.wikipedia.org/wiki/Window_function) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1077 (liquid_dsp: windowcf_debug_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1077) · [LMX adapter: audio.lm2:33699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-33699)

- [`audio\dsp\windowcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L33711)

  Destroy window object, freeing all internally memory

  **Call shape [`windowcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L33711):**

  ```lm2
  audio\dsp\liquid_dsp\windowcf_destroy(input__q)
  ```

  **C implementation:** [window.proto.c:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fwindow.proto.c&lang=en#line-129)

  Source: [liquid.h:1019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1019) · [LMX adapter: audio.lm2:33699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-33699) · [liquid.h:1077](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1077) · [LMX adapter: audio.lm2:33699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-33699)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f5c9844e148632a8).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Window function](https://en.wikipedia.org/wiki/Window_function) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1077 (liquid_dsp: windowcf_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1077) · [LMX adapter: audio.lm2:33699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-33699)

- [`audio\dsp\windowcf_index`](../../docs/core_catalog/bindings/audio.lm2#L28059)

  Index single element in buffer at a particular index This retrieves the \(i^{th}\) sample in the window, storing the output value in _v. This is equivalent to first invoking read() and then indexing on the resulting pointer; however the result is obtained much faster. Therefore setting the index to 0 returns the oldest value in the window.

  **Call shape [`windowcf_index`](../../docs/core_catalog/bindings/audio.lm2#L28059):**

  ```lm2
  audio\dsp\liquid_dsp\windowcf_index(input__q input__i input__v)
  ```

  **C implementation:** [window.proto.c:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fwindow.proto.c&lang=en#line-203)

  Source: [liquid.h:1042](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1042) · [LMX adapter: audio.lm2:28047](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28047) · [liquid.h:1077](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1077) · [LMX adapter: audio.lm2:28047](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28047)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_107158e809a9f75b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Window function](https://en.wikipedia.org/wiki/Window_function) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1077 (liquid_dsp: windowcf_index)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1077) · [LMX adapter: audio.lm2:28047](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28047)

- [`audio\dsp\windowcf_print`](../../docs/core_catalog/bindings/audio.lm2#L33717)

  Print window object to stdout

  **Call shape [`windowcf_print`](../../docs/core_catalog/bindings/audio.lm2#L33717):**

  ```lm2
  audio\dsp\liquid_dsp\windowcf_print(input__q)
  ```

  **C implementation:** [window.proto.c:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fwindow.proto.c&lang=en#line-140)

  Source: [liquid.h:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1022) · [LMX adapter: audio.lm2:33699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-33699) · [liquid.h:1077](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1077) · [LMX adapter: audio.lm2:33699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-33699)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_59cb0ce8ea06dd1b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Window function](https://en.wikipedia.org/wiki/Window_function) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1077 (liquid_dsp: windowcf_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1077) · [LMX adapter: audio.lm2:33699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-33699)

- [`audio\dsp\windowcf_push`](../../docs/core_catalog/bindings/audio.lm2#L27994)

  Shifts a single sample into the right side of the window, pushing the oldest (left-most) sample out of the end. Unlike stacks, the window object has no equivalent "pop" method, as values are retained in memory until they are overwritten.

  **Call shape [`windowcf_push`](../../docs/core_catalog/bindings/audio.lm2#L27994):**

  ```lm2
  audio\dsp\liquid_dsp\windowcf_push(input__q input__v)
  ```

  **C implementation:** [window.proto.c:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fwindow.proto.c&lang=en#line-219)

  Source: [liquid.h:1056](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1056) · [LMX adapter: audio.lm2:27984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27984) · [liquid.h:1077](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1077) · [LMX adapter: audio.lm2:27984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27984)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e6f3374e4880e8eb).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Window function](https://en.wikipedia.org/wiki/Window_function) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1077 (liquid_dsp: windowcf_push)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1077) · [LMX adapter: audio.lm2:27984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27984)

- [`audio\dsp\windowcf_read`](../../docs/core_catalog/bindings/audio.lm2#L28026)

  Read the contents of the window by returning a pointer to the aligned internal memory array. This method guarantees that the elements are linearized. This method should only be used for reading; writing values to the buffer has unspecified results. Note that the returned pointer is only valid until another operation is performed on the window buffer object

  **Call shape [`windowcf_read`](../../docs/core_catalog/bindings/audio.lm2#L28026):**

  ```lm2
  audio\dsp\liquid_dsp\windowcf_read(input__q input__v)
  ```

  **C implementation:** [window.proto.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fwindow.proto.c&lang=en#line-192)

  Source: [liquid.h:1031](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1031) · [LMX adapter: audio.lm2:28015](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28015) · [liquid.h:1077](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1077) · [LMX adapter: audio.lm2:28015](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28015)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_fd69544e334406be).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Window function](https://en.wikipedia.org/wiki/Window_function) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1077 (liquid_dsp: windowcf_read)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1077) · [LMX adapter: audio.lm2:28015](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28015)

- [`audio\dsp\windowcf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L28042)

  Recreate window buffer object with new length. This extends an existing window's size, similar to the standard C library's realloc() to n samples. If the size of the new window is larger than the old one, the newest values are retained at the beginning of the buffer and the oldest values are truncated. If the size of the new window is smaller than the old one, the oldest values are truncated.

  **Call shape [`windowcf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L28042):**

  ```lm2
  audio\dsp\liquid_dsp\windowcf_recreate(input__q input__n)
  ```

  **C implementation:** [window.proto.c:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fwindow.proto.c&lang=en#line-77)

  Source: [liquid.h:1005](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1005) · [LMX adapter: audio.lm2:28031](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28031) · [liquid.h:1077](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1077) · [LMX adapter: audio.lm2:28031](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28031)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_fe0d37441b360750).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Window function](https://en.wikipedia.org/wiki/Window_function) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1077 (liquid_dsp: windowcf_recreate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1077) · [LMX adapter: audio.lm2:28031](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28031)

- [`audio\dsp\windowcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L33723)

  Reset window object (initialize to zeros)

  **Call shape [`windowcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L33723):**

  ```lm2
  audio\dsp\liquid_dsp\windowcf_reset(input__q)
  ```

  **C implementation:** [window.proto.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fwindow.proto.c&lang=en#line-179)

  Source: [liquid.h:1028](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1028) · [LMX adapter: audio.lm2:33699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-33699) · [liquid.h:1077](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1077) · [LMX adapter: audio.lm2:33699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-33699)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_eb6c9513d35cef7a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Window function](https://en.wikipedia.org/wiki/Window_function) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1077 (liquid_dsp: windowcf_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1077) · [LMX adapter: audio.lm2:33699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-33699)

- [`audio\dsp\windowcf_write`](../../docs/core_catalog/bindings/audio.lm2#L28010)

  Write array of elements onto window buffer Effectively, this is equivalent to pushing each sample one at a time, but executes much faster.

  **Call shape [`windowcf_write`](../../docs/core_catalog/bindings/audio.lm2#L28010):**

  ```lm2
  audio\dsp\liquid_dsp\windowcf_write(input__q input__v input__n)
  ```

  **C implementation:** [window.proto.c:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fwindow.proto.c&lang=en#line-240)

  Source: [liquid.h:1065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1065) · [LMX adapter: audio.lm2:27999](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27999) · [liquid.h:1077](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1077) · [LMX adapter: audio.lm2:27999](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27999)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b7e1592a8081c4ce).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Window function](https://en.wikipedia.org/wiki/Window_function) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1077 (liquid_dsp: windowcf_write)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1077) · [LMX adapter: audio.lm2:27999](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27999)

- [`audio\dsp\windowf_copy`](../../docs/core_catalog/bindings/audio.lm2#L33746)

  Copy object including all internal objects and state

  **Call shape [`windowf_copy`](../../docs/core_catalog/bindings/audio.lm2#L33746):**

  ```lm2
  audio\dsp\liquid_dsp\windowf_copy(input__q)
  ```

  **C implementation:** [window.proto.c:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fwindow.proto.c&lang=en#line-111)

  Source: [liquid.h:1016](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1016) · [LMX adapter: audio.lm2:33740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-33740) · [liquid.h:1076](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1076) · [LMX adapter: audio.lm2:33740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-33740)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f7307e5747981c38).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Window function](https://en.wikipedia.org/wiki/Window_function) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1076 (liquid_dsp: windowf_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1076) · [LMX adapter: audio.lm2:33740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-33740)

- [`audio\dsp\windowf_create`](../../docs/core_catalog/bindings/audio.lm2#L33145)

  Create window buffer object of a fixed length. Samples may be pushed into the buffer which retains the most recent \(n\) samples.

  **Call shape [`windowf_create`](../../docs/core_catalog/bindings/audio.lm2#L33145):**

  ```lm2
  audio\dsp\liquid_dsp\windowf_create(input__n)
  ```

  **C implementation:** [window.proto.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fwindow.proto.c&lang=en#line-45)

  Source: [liquid.h:1000](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1000) · [LMX adapter: audio.lm2:33138](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-33138) · [liquid.h:1076](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1076) · [LMX adapter: audio.lm2:33138](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-33138)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2c253cdcfb146c30).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Window function](https://en.wikipedia.org/wiki/Window_function) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1076 (liquid_dsp: windowf_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1076) · [LMX adapter: audio.lm2:33138](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-33138)

- [`audio\dsp\windowf_debug_print`](../../docs/core_catalog/bindings/audio.lm2#L33756)

  Print window object to stdout (with extra information)

  **Call shape [`windowf_debug_print`](../../docs/core_catalog/bindings/audio.lm2#L33756):**

  ```lm2
  audio\dsp\liquid_dsp\windowf_debug_print(input__q)
  ```

  **C implementation:** [window.proto.c:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fwindow.proto.c&lang=en#line-155)

  Source: [liquid.h:1025](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1025) · [LMX adapter: audio.lm2:33750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-33750) · [liquid.h:1076](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1076) · [LMX adapter: audio.lm2:33750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-33750)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ada47e1d15eec0a1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Window function](https://en.wikipedia.org/wiki/Window_function) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1076 (liquid_dsp: windowf_debug_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1076) · [LMX adapter: audio.lm2:33750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-33750)

- [`audio\dsp\windowf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L33762)

  Destroy window object, freeing all internally memory

  **Call shape [`windowf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L33762):**

  ```lm2
  audio\dsp\liquid_dsp\windowf_destroy(input__q)
  ```

  **C implementation:** [window.proto.c:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fwindow.proto.c&lang=en#line-129)

  Source: [liquid.h:1019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1019) · [LMX adapter: audio.lm2:33750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-33750) · [liquid.h:1076](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1076) · [LMX adapter: audio.lm2:33750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-33750)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6390e58f362d99a1).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Window function](https://en.wikipedia.org/wiki/Window_function) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1076 (liquid_dsp: windowf_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1076) · [LMX adapter: audio.lm2:33750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-33750)

- [`audio\dsp\windowf_index`](../../docs/core_catalog/bindings/audio.lm2#L28139)

  Index single element in buffer at a particular index This retrieves the \(i^{th}\) sample in the window, storing the output value in _v. This is equivalent to first invoking read() and then indexing on the resulting pointer; however the result is obtained much faster. Therefore setting the index to 0 returns the oldest value in the window.

  **Call shape [`windowf_index`](../../docs/core_catalog/bindings/audio.lm2#L28139):**

  ```lm2
  audio\dsp\liquid_dsp\windowf_index(input__q input__i input__v)
  ```

  **C implementation:** [window.proto.c:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fwindow.proto.c&lang=en#line-203)

  Source: [liquid.h:1042](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1042) · [LMX adapter: audio.lm2:28127](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28127) · [liquid.h:1076](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1076) · [LMX adapter: audio.lm2:28127](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28127)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_493792db2ce4af84).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Window function](https://en.wikipedia.org/wiki/Window_function) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1076 (liquid_dsp: windowf_index)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1076) · [LMX adapter: audio.lm2:28127](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28127)

- [`audio\dsp\windowf_print`](../../docs/core_catalog/bindings/audio.lm2#L33768)

  Print window object to stdout

  **Call shape [`windowf_print`](../../docs/core_catalog/bindings/audio.lm2#L33768):**

  ```lm2
  audio\dsp\liquid_dsp\windowf_print(input__q)
  ```

  **C implementation:** [window.proto.c:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fwindow.proto.c&lang=en#line-140)

  Source: [liquid.h:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1022) · [LMX adapter: audio.lm2:33750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-33750) · [liquid.h:1076](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1076) · [LMX adapter: audio.lm2:33750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-33750)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a55d5aa1f273a090).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Window function](https://en.wikipedia.org/wiki/Window_function) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1076 (liquid_dsp: windowf_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1076) · [LMX adapter: audio.lm2:33750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-33750)

- [`audio\dsp\windowf_push`](../../docs/core_catalog/bindings/audio.lm2#L28074)

  Shifts a single sample into the right side of the window, pushing the oldest (left-most) sample out of the end. Unlike stacks, the window object has no equivalent "pop" method, as values are retained in memory until they are overwritten.

  **Call shape [`windowf_push`](../../docs/core_catalog/bindings/audio.lm2#L28074):**

  ```lm2
  audio\dsp\liquid_dsp\windowf_push(input__q input__v)
  ```

  **C implementation:** [window.proto.c:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fwindow.proto.c&lang=en#line-219)

  Source: [liquid.h:1056](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1056) · [LMX adapter: audio.lm2:28064](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28064) · [liquid.h:1076](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1076) · [LMX adapter: audio.lm2:28064](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28064)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_34b07a4ff4ddc440).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Window function](https://en.wikipedia.org/wiki/Window_function) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1076 (liquid_dsp: windowf_push)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1076) · [LMX adapter: audio.lm2:28064](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28064)

- [`audio\dsp\windowf_read`](../../docs/core_catalog/bindings/audio.lm2#L28106)

  Read the contents of the window by returning a pointer to the aligned internal memory array. This method guarantees that the elements are linearized. This method should only be used for reading; writing values to the buffer has unspecified results. Note that the returned pointer is only valid until another operation is performed on the window buffer object

  **Call shape [`windowf_read`](../../docs/core_catalog/bindings/audio.lm2#L28106):**

  ```lm2
  audio\dsp\liquid_dsp\windowf_read(input__q input__v)
  ```

  **C implementation:** [window.proto.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fwindow.proto.c&lang=en#line-192)

  Source: [liquid.h:1031](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1031) · [LMX adapter: audio.lm2:28095](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28095) · [liquid.h:1076](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1076) · [LMX adapter: audio.lm2:28095](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28095)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_132c602f7695bac3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Window function](https://en.wikipedia.org/wiki/Window_function) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1076 (liquid_dsp: windowf_read)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1076) · [LMX adapter: audio.lm2:28095](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28095)

- [`audio\dsp\windowf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L28122)

  Recreate window buffer object with new length. This extends an existing window's size, similar to the standard C library's realloc() to n samples. If the size of the new window is larger than the old one, the newest values are retained at the beginning of the buffer and the oldest values are truncated. If the size of the new window is smaller than the old one, the oldest values are truncated.

  **Call shape [`windowf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L28122):**

  ```lm2
  audio\dsp\liquid_dsp\windowf_recreate(input__q input__n)
  ```

  **C implementation:** [window.proto.c:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fwindow.proto.c&lang=en#line-77)

  Source: [liquid.h:1005](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1005) · [LMX adapter: audio.lm2:28111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28111) · [liquid.h:1076](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1076) · [LMX adapter: audio.lm2:28111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28111)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_aeac64505bcaefac).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Window function](https://en.wikipedia.org/wiki/Window_function) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1076 (liquid_dsp: windowf_recreate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1076) · [LMX adapter: audio.lm2:28111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28111)

- [`audio\dsp\windowf_reset`](../../docs/core_catalog/bindings/audio.lm2#L33774)

  Reset window object (initialize to zeros)

  **Call shape [`windowf_reset`](../../docs/core_catalog/bindings/audio.lm2#L33774):**

  ```lm2
  audio\dsp\liquid_dsp\windowf_reset(input__q)
  ```

  **C implementation:** [window.proto.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fwindow.proto.c&lang=en#line-179)

  Source: [liquid.h:1028](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1028) · [LMX adapter: audio.lm2:33750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-33750) · [liquid.h:1076](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1076) · [LMX adapter: audio.lm2:33750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-33750)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_94b8a8c999e12f17).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Window function](https://en.wikipedia.org/wiki/Window_function) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1076 (liquid_dsp: windowf_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1076) · [LMX adapter: audio.lm2:33750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-33750)

- [`audio\dsp\windowf_write`](../../docs/core_catalog/bindings/audio.lm2#L28090)

  Write array of elements onto window buffer Effectively, this is equivalent to pushing each sample one at a time, but executes much faster.

  **Call shape [`windowf_write`](../../docs/core_catalog/bindings/audio.lm2#L28090):**

  ```lm2
  audio\dsp\liquid_dsp\windowf_write(input__q input__v input__n)
  ```

  **C implementation:** [window.proto.c:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fwindow.proto.c&lang=en#line-240)

  Source: [liquid.h:1065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1065) · [LMX adapter: audio.lm2:28079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28079) · [liquid.h:1076](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1076) · [LMX adapter: audio.lm2:28079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28079)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e8898e9e6d7be45d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Window function](https://en.wikipedia.org/wiki/Window_function) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1076 (liquid_dsp: windowf_write)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1076) · [LMX adapter: audio.lm2:28079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28079)

<a id="purpose-quantization"></a>
## Quantization and sample conversion

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_ctype`, `_num_bits` | Compander type and bits per quantized sample. |
| `_x`, `_s` | In `execute_adc`, `_x` is the input sample and `_s` the output code; `execute_dac` reverses their roles. |
| `_data`, `_audio`, `_audio_sample`, `_bit` | Data/audio sample or bit for the selected quantized-signal conversion. |

- [`audio\dsp\cvsd_create`](../../docs/core_catalog/bindings/audio.lm2#L25988)

  Create cvsd object for encoding/decoding audio signal NOTE: _alpha must be in [0,1]

  **Call shape [`cvsd_create`](../../docs/core_catalog/bindings/audio.lm2#L25988):**

  ```lm2
  audio\dsp\liquid_dsp\cvsd_create(input__num_bits input__zeta input__alpha)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  create cvsd object
  NOTE: _alpha must be in [0,1]

  </details>

  **C implementation:** [cvsd.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Faudio%2Fsrc%2Fcvsd.c&lang=en#line-59)

  Source: [cvsd.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Faudio%2Fsrc%2Fcvsd.c&lang=en#line-54) · [liquid.h:846](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-846) · [LMX adapter: audio.lm2:25979](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25979)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b44d065e87b4a16e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:851 (liquid_dsp: cvsd_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-851) · [LMX adapter: audio.lm2:25979](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25979)

- [`audio\dsp\cvsd_decode`](../../docs/core_catalog/bindings/audio.lm2#L12381)

  Decode a single sample from input bit, returning the output sample value

  **Call shape [`cvsd_decode`](../../docs/core_catalog/bindings/audio.lm2#L12381):**

  ```lm2
  audio\dsp\liquid_dsp\cvsd_decode(input__q input__bit)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  decode single sample

  </details>

  **C implementation:** [cvsd.c:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Faudio%2Fsrc%2Fcvsd.c&lang=en#line-164)

  Source: [cvsd.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Faudio%2Fsrc%2Fcvsd.c&lang=en#line-163) · [liquid.h:864](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-864) · [LMX adapter: audio.lm2:12373](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12373)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a785fd842ae5a578).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:865 (liquid_dsp: cvsd_decode)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-865) · [LMX adapter: audio.lm2:12373](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12373)

- [`audio\dsp\cvsd_decode8`](../../docs/core_catalog/bindings/audio.lm2#L12396)

  Decode eight samples at a time

  **Call shape [`cvsd_decode8`](../../docs/core_catalog/bindings/audio.lm2#L12396):**

  ```lm2
  audio\dsp\liquid_dsp\cvsd_decode8(input__q input__data input__audio)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  decode 8 samples

  </details>

  **C implementation:** [cvsd.c:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Faudio%2Fsrc%2Fcvsd.c&lang=en#line-218)

  Source: [cvsd.c:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Faudio%2Fsrc%2Fcvsd.c&lang=en#line-217) · [liquid.h:875](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-875) · [LMX adapter: audio.lm2:12386](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12386)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_64b630ffb16e784b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:879 (liquid_dsp: cvsd_decode8)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-879) · [LMX adapter: audio.lm2:12386](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12386)

- [`audio\dsp\cvsd_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6361)

  Destroy cvsd object, freeing all internal memory

  **Call shape [`cvsd_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6361):**

  ```lm2
  audio\dsp\liquid_dsp\cvsd_destroy(input__q)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  destroy cvsd object

  </details>

  **C implementation:** [cvsd.c:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Faudio%2Fsrc%2Fcvsd.c&lang=en#line-99)

  Source: [cvsd.c:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Faudio%2Fsrc%2Fcvsd.c&lang=en#line-98) · [liquid.h:855](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-855) · [LMX adapter: audio.lm2:6355](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6355)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4b0c728c7b968a08).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:856 (liquid_dsp: cvsd_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-856) · [LMX adapter: audio.lm2:6355](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6355)

- [`audio\dsp\cvsd_encode`](../../docs/core_catalog/bindings/audio.lm2#L12353)

  Encode a single sample, returning a single bit for encoding

  **Call shape [`cvsd_encode`](../../docs/core_catalog/bindings/audio.lm2#L12353):**

  ```lm2
  audio\dsp\liquid_dsp\cvsd_encode(input__q input__audio_sample)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  encode single sample

  </details>

  **C implementation:** [cvsd.c:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Faudio%2Fsrc%2Fcvsd.c&lang=en#line-124)

  Source: [cvsd.c:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Faudio%2Fsrc%2Fcvsd.c&lang=en#line-123) · [liquid.h:861](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-861) · [LMX adapter: audio.lm2:12345](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12345)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_aff1a61fdb8195de).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:862 (liquid_dsp: cvsd_encode)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-862) · [LMX adapter: audio.lm2:12345](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12345)

- [`audio\dsp\cvsd_encode8`](../../docs/core_catalog/bindings/audio.lm2#L12368)

  Encode eight samples at a time

  **Call shape [`cvsd_encode8`](../../docs/core_catalog/bindings/audio.lm2#L12368):**

  ```lm2
  audio\dsp\liquid_dsp\cvsd_encode8(input__q input__audio input__data)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  encode 8 samples

  </details>

  **C implementation:** [cvsd.c:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Faudio%2Fsrc%2Fcvsd.c&lang=en#line-201)

  Source: [cvsd.c:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Faudio%2Fsrc%2Fcvsd.c&lang=en#line-200) · [liquid.h:867](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-867) · [LMX adapter: audio.lm2:12358](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12358)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ae2e097d106efa5f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:871 (liquid_dsp: cvsd_encode8)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-871) · [LMX adapter: audio.lm2:12358](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12358)

- [`audio\dsp\cvsd_print`](../../docs/core_catalog/bindings/audio.lm2#L6367)

  Print cvsd object parameters to stdout

  **Call shape [`cvsd_print`](../../docs/core_catalog/bindings/audio.lm2#L6367):**

  ```lm2
  audio\dsp\liquid_dsp\cvsd_print(input__q)
  ```

  <a id="worked-capi_5138e99ac123546b"></a>
  **LMX example · `cvsd_print`**

  Compare the result of `cvsd_print` with a reference value `expected` of the same type.

  ```lm2
  int: observed := audio\dsp\liquid_dsp\cvsd_print(_q), matches := observed = expected
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  <details>
  <summary>Details from the library documentation</summary>

  print cvsd object parameters

  </details>

  **C implementation:** [cvsd.c:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Faudio%2Fsrc%2Fcvsd.c&lang=en#line-113)

  Source: [cvsd.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Faudio%2Fsrc%2Fcvsd.c&lang=en#line-112) · [liquid.h:858](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-858) · [LMX adapter: audio.lm2:6355](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6355)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5138e99ac123546b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:859 (liquid_dsp: cvsd_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-859) · [LMX adapter: audio.lm2:6355](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6355)

- [`audio\dsp\quantize_adc`](../../docs/core_catalog/bindings/audio.lm2#L15601)

  float compress_alaw(float _x, float _a); float expand_alaw(float _x, float _a);

  **Call shape [`quantize_adc`](../../docs/core_catalog/bindings/audio.lm2#L15601):**

  ```lm2
  audio\dsp\liquid_dsp\quantize_adc(input__x input__num_bits)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  inline quantizer: 'analog' signal in [-1, 1]

  inline quantizer: 'analog' signal in [-1, 1]

  </details>

  **C implementation:** [quantizer.inline.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fquantization%2Fsrc%2Fquantizer.inline.c&lang=en#line-38)

  Source: [quantizer.inline.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fquantization%2Fsrc%2Fquantizer.inline.c&lang=en#line-36) · [liquid.h:10411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10411) · [LMX adapter: audio.lm2:15593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15593)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_792b1eb71ed21003).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10415 (liquid_dsp: quantize_adc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10415) · [LMX adapter: audio.lm2:15593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15593)

- [`audio\dsp\quantize_dac`](../../docs/core_catalog/bindings/audio.lm2#L33379)

  **Call shape [`quantize_dac`](../../docs/core_catalog/bindings/audio.lm2#L33379):**

  ```lm2
  audio\dsp\liquid_dsp\quantize_dac(input__s input__num_bits)
  ```

  **C implementation:** [quantizer.inline.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fquantization%2Fsrc%2Fquantizer.inline.c&lang=en#line-68)

  Source: [liquid.h:10416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10416) · [LMX adapter: audio.lm2:33373](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-33373)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_78a28ca27cfd2593).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10416 (liquid_dsp: quantize_dac)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10416) · [LMX adapter: audio.lm2:33373](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-33373)

- [`audio\dsp\quantizercf_create`](../../docs/core_catalog/bindings/audio.lm2#L17790)

  Create quantizer object given compander type, input range, and the number of bits to represent the output

  **Call shape [`quantizercf_create`](../../docs/core_catalog/bindings/audio.lm2#L17790):**

  ```lm2
  audio\dsp\liquid_dsp\quantizercf_create(input__ctype input__range input__num_bits)
  ```

  **C implementation:** [quantizer.proto.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fquantization%2Fsrc%2Fquantizer.proto.c&lang=en#line-40)

  Source: [liquid.h:10438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10438) · [LMX adapter: audio.lm2:17780](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17780) · [liquid.h:10473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10473) · [LMX adapter: audio.lm2:17780](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17780)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f2bb665c353985e5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10473 (liquid_dsp: quantizercf_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10473) · [LMX adapter: audio.lm2:17780](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17780)

- [`audio\dsp\quantizercf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L30252)

  Destroy object, freeing all internally-allocated memory.

  **Call shape [`quantizercf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L30252):**

  ```lm2
  audio\dsp\liquid_dsp\quantizercf_destroy(input__q)
  ```

  **C implementation:** [quantizer.proto.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fquantization%2Fsrc%2Fquantizer.proto.c&lang=en#line-59)

  Source: [liquid.h:10447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10447) · [LMX adapter: audio.lm2:30246](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30246) · [liquid.h:10473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10473) · [LMX adapter: audio.lm2:30246](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30246)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ad196a9c5e68be53).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10473 (liquid_dsp: quantizercf_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10473) · [LMX adapter: audio.lm2:30246](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30246)

- [`audio\dsp\quantizercf_execute_adc`](../../docs/core_catalog/bindings/audio.lm2#L19714)

  Execute quantizer as analog-to-digital converter, accepting input sample and returning digitized output bits

  **Call shape [`quantizercf_execute_adc`](../../docs/core_catalog/bindings/audio.lm2#L19714):**

  ```lm2
  audio\dsp\liquid_dsp\quantizercf_execute_adc(input__q input__x input__s)
  ```

  **C implementation:** [quantizer.proto.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fquantization%2Fsrc%2Fquantizer.proto.c&lang=en#line-82)

  Source: [liquid.h:10454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10454) · [LMX adapter: audio.lm2:19704](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19704) · [liquid.h:10473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10473) · [LMX adapter: audio.lm2:19704](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19704)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d8e4c27b4efff8e5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10473 (liquid_dsp: quantizercf_execute_adc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10473) · [LMX adapter: audio.lm2:19704](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19704)

- [`audio\dsp\quantizercf_execute_dac`](../../docs/core_catalog/bindings/audio.lm2#L19730)

  Execute quantizer as digital-to-analog converter, accepting input bits and returning representation of original input sample

  **Call shape [`quantizercf_execute_dac`](../../docs/core_catalog/bindings/audio.lm2#L19730):**

  ```lm2
  audio\dsp\liquid_dsp\quantizercf_execute_dac(input__q input__s input__x)
  ```

  **C implementation:** [quantizer.proto.c:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fquantization%2Fsrc%2Fquantizer.proto.c&lang=en#line-93)

  Source: [liquid.h:10463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10463) · [LMX adapter: audio.lm2:19719](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19719) · [liquid.h:10473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10473) · [LMX adapter: audio.lm2:19719](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19719)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_40b04d00627a0058).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10473 (liquid_dsp: quantizercf_execute_dac)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10473) · [LMX adapter: audio.lm2:19719](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19719)

- [`audio\dsp\quantizercf_print`](../../docs/core_catalog/bindings/audio.lm2#L30258)

  Print object properties to stdout, including compander type and number of bits per sample

  **Call shape [`quantizercf_print`](../../docs/core_catalog/bindings/audio.lm2#L30258):**

  ```lm2
  audio\dsp\liquid_dsp\quantizercf_print(input__q)
  ```

  **C implementation:** [quantizer.proto.c:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fquantization%2Fsrc%2Fquantizer.proto.c&lang=en#line-66)

  Source: [liquid.h:10450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10450) · [LMX adapter: audio.lm2:30246](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30246) · [liquid.h:10473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10473) · [LMX adapter: audio.lm2:30246](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30246)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2cf6c0486f243a75).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10473 (liquid_dsp: quantizercf_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10473) · [LMX adapter: audio.lm2:30246](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30246)

- [`audio\dsp\quantizerf_create`](../../docs/core_catalog/bindings/audio.lm2#L17804)

  Create quantizer object given compander type, input range, and the number of bits to represent the output

  **Call shape [`quantizerf_create`](../../docs/core_catalog/bindings/audio.lm2#L17804):**

  ```lm2
  audio\dsp\liquid_dsp\quantizerf_create(input__ctype input__range input__num_bits)
  ```

  **C implementation:** [quantizer.proto.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fquantization%2Fsrc%2Fquantizer.proto.c&lang=en#line-40)

  Source: [liquid.h:10438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10438) · [LMX adapter: audio.lm2:17794](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17794) · [liquid.h:10472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10472) · [LMX adapter: audio.lm2:17794](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17794)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a7c180848f4fb88d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10472 (liquid_dsp: quantizerf_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10472) · [LMX adapter: audio.lm2:17794](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17794)

- [`audio\dsp\quantizerf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L30281)

  Destroy object, freeing all internally-allocated memory.

  **Call shape [`quantizerf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L30281):**

  ```lm2
  audio\dsp\liquid_dsp\quantizerf_destroy(input__q)
  ```

  **C implementation:** [quantizer.proto.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fquantization%2Fsrc%2Fquantizer.proto.c&lang=en#line-59)

  Source: [liquid.h:10447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10447) · [LMX adapter: audio.lm2:30275](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30275) · [liquid.h:10472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10472) · [LMX adapter: audio.lm2:30275](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30275)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_dab0ec4179bf2509).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10472 (liquid_dsp: quantizerf_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10472) · [LMX adapter: audio.lm2:30275](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30275)

- [`audio\dsp\quantizerf_execute_adc`](../../docs/core_catalog/bindings/audio.lm2#L19745)

  Execute quantizer as analog-to-digital converter, accepting input sample and returning digitized output bits

  **Call shape [`quantizerf_execute_adc`](../../docs/core_catalog/bindings/audio.lm2#L19745):**

  ```lm2
  audio\dsp\liquid_dsp\quantizerf_execute_adc(input__q input__x input__s)
  ```

  **C implementation:** [quantizer.proto.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fquantization%2Fsrc%2Fquantizer.proto.c&lang=en#line-82)

  Source: [liquid.h:10454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10454) · [LMX adapter: audio.lm2:19735](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19735) · [liquid.h:10472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10472) · [LMX adapter: audio.lm2:19735](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19735)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4ca7d321d948976e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10472 (liquid_dsp: quantizerf_execute_adc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10472) · [LMX adapter: audio.lm2:19735](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19735)

- [`audio\dsp\quantizerf_execute_dac`](../../docs/core_catalog/bindings/audio.lm2#L19761)

  Execute quantizer as digital-to-analog converter, accepting input bits and returning representation of original input sample

  **Call shape [`quantizerf_execute_dac`](../../docs/core_catalog/bindings/audio.lm2#L19761):**

  ```lm2
  audio\dsp\liquid_dsp\quantizerf_execute_dac(input__q input__s input__x)
  ```

  **C implementation:** [quantizer.proto.c:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fquantization%2Fsrc%2Fquantizer.proto.c&lang=en#line-93)

  Source: [liquid.h:10463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10463) · [LMX adapter: audio.lm2:19750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19750) · [liquid.h:10472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10472) · [LMX adapter: audio.lm2:19750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19750)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b9df16c71d21087d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10472 (liquid_dsp: quantizerf_execute_dac)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10472) · [LMX adapter: audio.lm2:19750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19750)

- [`audio\dsp\quantizerf_print`](../../docs/core_catalog/bindings/audio.lm2#L30287)

  Print object properties to stdout, including compander type and number of bits per sample

  **Call shape [`quantizerf_print`](../../docs/core_catalog/bindings/audio.lm2#L30287):**

  ```lm2
  audio\dsp\liquid_dsp\quantizerf_print(input__q)
  ```

  **C implementation:** [quantizer.proto.c:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fquantization%2Fsrc%2Fquantizer.proto.c&lang=en#line-66)

  Source: [liquid.h:10450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10450) · [LMX adapter: audio.lm2:30275](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30275) · [liquid.h:10472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10472) · [LMX adapter: audio.lm2:30275](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30275)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_aa0bcb9aaef519e5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10472 (liquid_dsp: quantizerf_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10472) · [LMX adapter: audio.lm2:30275](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30275)

<a id="purpose-utilities"></a>
## Options, memory and diagnostics

| Arguments | Meaning and use |
| --- | --- |
| `_q`, `_orig` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_str`, `_type`, `_impl` | Text name used to select an operation type or implementation. |
| `_size`, `_alignment`, `_p` | Allocation byte size, alignment and pointer being freed. |
| `_code`, `_file`, `_line`, `_format`, `varargs` | Diagnostic code, source location and message format/arguments. |

- [`audio\dsp\liquid_aligned_alloc`](../../docs/core_catalog/bindings/audio.lm2#L31164)

  portable aligned memory allocation

  **Call shape [`liquid_aligned_alloc`](../../docs/core_catalog/bindings/audio.lm2#L31164):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_aligned_alloc(input__alignment input__size)
  ```

  **C implementation:** [memory.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fmemory.c&lang=en#line-43)

  Source: [memory.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fmemory.c&lang=en#line-40) · [liquid.h:10740](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10740) · [LMX adapter: audio.lm2:31157](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31157)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_29fd1e2eec982197).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10743 (liquid_dsp: liquid_aligned_alloc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10743) · [LMX adapter: audio.lm2:31157](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31157)

- [`audio\dsp\liquid_aligned_free`](../../docs/core_catalog/bindings/audio.lm2#L30298)

  portable aligned free

  **Call shape [`liquid_aligned_free`](../../docs/core_catalog/bindings/audio.lm2#L30298):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_aligned_free(input__p)
  ```

  **C implementation:** [memory.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fmemory.c&lang=en#line-56)

  Source: [memory.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fmemory.c&lang=en#line-55) · [liquid.h:10745](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10745) · [LMX adapter: audio.lm2:30292](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30292)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_04aa5d8e0cf8611b).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10746 (liquid_dsp: liquid_aligned_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10746) · [LMX adapter: audio.lm2:30292](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30292)

- [`audio\dsp\liquid_build_info_print`](../../docs/core_catalog/bindings/audio.lm2#L29118)

  print build information

  **Call shape [`liquid_build_info_print`](../../docs/core_catalog/bindings/audio.lm2#L29118):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_build_info_print()
  ```

  **C implementation:** [libliquid.c:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Flibliquid.c&lang=en#line-99)

  Source: [liquid.h:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-181) · [LMX adapter: audio.lm2:29112](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29112) · [liquid.h:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-182) · [LMX adapter: audio.lm2:29112](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29112)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f548c4c9e6f2b416).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:182 (liquid_dsp: liquid_build_info_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-182) · [LMX adapter: audio.lm2:29112](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29112)

- [`audio\dsp\liquid_error_config_fl`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e8936449879d684b)

  report error specifically for invalid object configuration

  **Call form `liquid_error_config_fl`:** variadic arguments require a finite typed specialization

  **C implementation:** [error.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Ferror.c&lang=en#line-68)

  Source: [liquid.h:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-229) · [LMX description: acoustic_liquid_dsp.lmx:1630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-1630) · [liquid.h:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-230) · [LMX description: acoustic_liquid_dsp.lmx:1630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-1630)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e8936449879d684b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:230 (liquid_dsp: liquid_error_config_fl)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-230) · [LMX description: acoustic_liquid_dsp.lmx:1630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-1630)

- [`audio\dsp\liquid_error_fl`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ffe894e6a5086b0d)

  report error

  **Call form `liquid_error_fl`:** variadic arguments require a finite typed specialization

  **C implementation:** [error.c:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Ferror.c&lang=en#line-41)

  Source: [liquid.h:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-226) · [LMX description: acoustic_liquid_dsp.lmx:1631](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-1631) · [liquid.h:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-227) · [LMX description: acoustic_liquid_dsp.lmx:1631](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-1631)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ffe894e6a5086b0d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:227 (liquid_dsp: liquid_error_fl)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-227) · [LMX description: acoustic_liquid_dsp.lmx:1631](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-1631)

- [`audio\dsp\liquid_error_info`](../../docs/core_catalog/bindings/audio.lm2#L10799)

  get error string given code

  **Call shape [`liquid_error_info`](../../docs/core_catalog/bindings/audio.lm2#L10799):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_error_info(input__code)
  ```

  **C implementation:** [error.c:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Ferror.c&lang=en#line-111)

  Source: [error.c:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Ferror.c&lang=en#line-110) · [liquid.h:304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-304) · [LMX adapter: audio.lm2:10793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10793)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5176a04e68d7e141).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:304 (liquid_dsp: liquid_error_info)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-304) · [LMX adapter: audio.lm2:10793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10793)

- [`audio\dsp\liquid_get_cpuinfo`](../../docs/core_catalog/bindings/audio.lm2#L10764)

  check which instruction extensions are supported on this system

  **Call shape [`liquid_get_cpuinfo`](../../docs/core_catalog/bindings/audio.lm2#L10764):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_get_cpuinfo(input__cpu)
  ```

  **C implementation:** [runtime.c:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Fruntime.c&lang=en#line-173)

  Source: [runtime.c:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Fruntime.c&lang=en#line-172) · [liquid.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-126) · [LMX adapter: audio.lm2:10758](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10758)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e6fd8e4f83909686).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:127 (liquid_dsp: liquid_get_cpuinfo)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-127) · [LMX adapter: audio.lm2:10758](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10758)

- [`audio\dsp\liquid_getopt_str2crc`](../../docs/core_catalog/bindings/audio.lm2#L6079)

  returns crc_scheme based on input string

  **Call shape [`liquid_getopt_str2crc`](../../docs/core_catalog/bindings/audio.lm2#L6079):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_getopt_str2crc(input__str)
  ```

  **C implementation:** [crc.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Fcrc.c&lang=en#line-82)

  Source: [liquid.h:1714](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1714) · [LMX adapter: audio.lm2:6073](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6073) · [liquid.h:1715](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1715) · [LMX adapter: audio.lm2:6073](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6073)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_06f6879c86d27293).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1715 (liquid_dsp: liquid_getopt_str2crc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1715) · [LMX adapter: audio.lm2:6073](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6073)

- [`audio\dsp\liquid_getopt_str2fec`](../../docs/core_catalog/bindings/audio.lm2#L6089)

  returns fec_scheme based on input string

  **Call shape [`liquid_getopt_str2fec`](../../docs/core_catalog/bindings/audio.lm2#L6089):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_getopt_str2fec(input__str)
  ```

  **C implementation:** [fec.c:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Ffec.c&lang=en#line-96)

  Source: [liquid.h:1805](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1805) · [LMX adapter: audio.lm2:6083](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6083) · [liquid.h:1806](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1806) · [LMX adapter: audio.lm2:6083](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6083)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_374a0fbe4225cd5f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Error correction code](https://en.wikipedia.org/wiki/Error_correction_code) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1806 (liquid_dsp: liquid_getopt_str2fec)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1806) · [LMX adapter: audio.lm2:6083](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6083)

- [`audio\dsp\liquid_getopt_str2firfilt`](../../docs/core_catalog/bindings/audio.lm2#L6099)

  returns filter type based on input string

  **Call shape [`liquid_getopt_str2firfilt`](../../docs/core_catalog/bindings/audio.lm2#L6099):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_getopt_str2firfilt(input__str)
  ```

  **C implementation:** [firdes.c:719](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdes.c&lang=en#line-719)

  Source: [firdes.c:718](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdes.c&lang=en#line-718) · [liquid.h:2624](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2624) · [LMX adapter: audio.lm2:6093](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6093)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_93ff9a21a6c7f69b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:2625 (liquid_dsp: liquid_getopt_str2firfilt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2625) · [LMX adapter: audio.lm2:6093](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6093)

- [`audio\dsp\liquid_getopt_str2mod`](../../docs/core_catalog/bindings/audio.lm2#L6119)

  returns modulation_scheme based on input string

  **Call shape [`liquid_getopt_str2mod`](../../docs/core_catalog/bindings/audio.lm2#L6119):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_getopt_str2mod(input__str)
  ```

  **C implementation:** [modem_utilities.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fmodem_utilities.c&lang=en#line-109)

  Source: [liquid.h:8804](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8804) · [LMX adapter: audio.lm2:6113](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6113) · [liquid.h:8805](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8805) · [LMX adapter: audio.lm2:6113](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6113)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2e0ffe68b567a356).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8805 (liquid_dsp: liquid_getopt_str2mod)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8805) · [LMX adapter: audio.lm2:6113](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6113)

- [`audio\dsp\liquid_getopt_str2window`](../../docs/core_catalog/bindings/audio.lm2#L6109)

  returns window type based on input string

  **Call shape [`liquid_getopt_str2window`](../../docs/core_catalog/bindings/audio.lm2#L6109):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_getopt_str2window(input__str)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  returns modulation_scheme based on input string

  </details>

  **C implementation:** [windows.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fwindows.c&lang=en#line-85)

  Source: [windows.c:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fwindows.c&lang=en#line-84) · [liquid.h:7892](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7892) · [LMX adapter: audio.lm2:6103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6103)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ab01adc107849e19).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Window function](https://en.wikipedia.org/wiki/Window_function) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7893 (liquid_dsp: liquid_getopt_str2window)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7893) · [LMX adapter: audio.lm2:6103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6103)

- [`audio\dsp\liquid_keywords_subset`](../../docs/core_catalog/bindings/audio.lm2#L6069)

  determine if all requested keywords are present in the existing keywords returns true if every non-empty keyword in _requested also appears in _existing as an exact, comma-delimited token match; an empty _requested is considered a subset of any _existing (returns true)

  **Call shape [`liquid_keywords_subset`](../../docs/core_catalog/bindings/audio.lm2#L6069):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_keywords_subset(input__existing input__requested)
  ```

  **C implementation:** [utility.c:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Futility.c&lang=en#line-81)

  Source: [utility.c:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Futility.c&lang=en#line-75) · [liquid.h:11008](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-11008) · [LMX adapter: audio.lm2:6060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6060)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_144760aa3d4c9f93).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:11014 (liquid_dsp: liquid_keywords_subset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-11014) · [LMX adapter: audio.lm2:6060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6060)

- [`audio\dsp\liquid_libversion`](../../docs/core_catalog/bindings/audio.lm2#L29064)

  **Call shape [`liquid_libversion`](../../docs/core_catalog/bindings/audio.lm2#L29064):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_libversion()
  ```

  <a id="worked-capi_9fc631ae4c8fdf35"></a>
  **LMX example · `liquid_libversion`**

  Save the address returned by `liquid_libversion` and check it before accessing the data.

  ```lm2
  const: @char: address := audio\dsp\liquid_dsp\liquid_libversion()
  int: hasAddress := address != 0
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  **C implementation:** [libliquid.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Flibliquid.c&lang=en#line-37)

  Source: [liquid.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-86) · [LMX adapter: audio.lm2:29059](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29059)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9fc631ae4c8fdf35).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:86 (liquid_dsp: liquid_libversion)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-86) · [LMX adapter: audio.lm2:29059](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29059)

- [`audio\dsp\liquid_libversion_number`](../../docs/core_catalog/bindings/audio.lm2#L29131)

  **Call shape [`liquid_libversion_number`](../../docs/core_catalog/bindings/audio.lm2#L29131):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_libversion_number()
  ```

  **C implementation:** [libliquid.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Flibliquid.c&lang=en#line-42)

  Source: [liquid.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-87) · [LMX adapter: audio.lm2:29112](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29112)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_39a0f53f6dcd0327).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:87 (liquid_dsp: liquid_libversion_number)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-87) · [LMX adapter: audio.lm2:29112](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29112)

- [`audio\dsp\liquid_malloc_copy`](../../docs/core_catalog/bindings/audio.lm2#L19853)

  MODULE : utility

  **Call shape [`liquid_malloc_copy`](../../docs/core_catalog/bindings/audio.lm2#L19853):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_malloc_copy(input__orig input__num input__size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  allocate memory and copy from original location

  allocate memory and copy from original location

  </details>

  **C implementation:** [memory.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fmemory.c&lang=en#line-31)

  Source: [memory.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fmemory.c&lang=en#line-27) · [liquid.h:10730](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10730) · [LMX adapter: audio.lm2:19844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19844)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_920efc106c646f53).

  **Further reading:** [DevDocs: malloc (related C operation)](https://devdocs.io/c/memory/malloc) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10738 (liquid_dsp: liquid_malloc_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10738) · [LMX adapter: audio.lm2:19844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19844)

- [`audio\dsp\liquid_print_bitstring`](../../docs/core_catalog/bindings/audio.lm2#L33465)

  Print string of bits to stdout

  **Call shape [`liquid_print_bitstring`](../../docs/core_catalog/bindings/audio.lm2#L33465):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_print_bitstring(input__x input__n)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  print string of bits to standard output

  </details>

  **C implementation:** [byte_utilities.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fbyte_utilities.c&lang=en#line-151)

  Source: [byte_utilities.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fbyte_utilities.c&lang=en#line-150) · [liquid.h:10981](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10981) · [LMX adapter: audio.lm2:33458](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-33458)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2d8fc3344c86ae3e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10982 (liquid_dsp: liquid_print_bitstring)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10982) · [LMX adapter: audio.lm2:33458](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-33458)

- [`audio\dsp\liquid_print_crc_schemes`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_97f9520b3698b835)

  Print compact list of existing and available CRC schemes

  **Call form `liquid_print_crc_schemes`:** C99 f() does not establish the argument contract

  **C implementation:** [crc.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Fcrc.c&lang=en#line-59)

  Source: [liquid.h:1711](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1711) · [LMX description: acoustic_liquid_dsp.lmx:1742](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-1742) · [liquid.h:1712](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1712) · [LMX description: acoustic_liquid_dsp.lmx:1742](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-1742)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_97f9520b3698b835).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1712 (liquid_dsp: liquid_print_crc_schemes)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1712) · [LMX description: acoustic_liquid_dsp.lmx:1742](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-1742)

- [`audio\dsp\liquid_print_fec_schemes`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b43fe4f35a5fc51d)

  Print compact list of existing and available FEC schemes

  **Call form `liquid_print_fec_schemes`:** C99 f() does not establish the argument contract

  **C implementation:** [fec.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Ffec.c&lang=en#line-68)

  Source: [liquid.h:1802](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1802) · [LMX description: acoustic_liquid_dsp.lmx:1743](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-1743) · [liquid.h:1803](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1803) · [LMX description: acoustic_liquid_dsp.lmx:1743](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-1743)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b43fe4f35a5fc51d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Error correction code](https://en.wikipedia.org/wiki/Error_correction_code) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1803 (liquid_dsp: liquid_print_fec_schemes)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1803) · [LMX description: acoustic_liquid_dsp.lmx:1743](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-1743)

- [`audio\dsp\liquid_print_modulation_schemes`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b9fbf0659f08df5b)

  Print compact list of existing and available modulation schemes

  **Call form `liquid_print_modulation_schemes`:** C99 f() does not establish the argument contract

  **C implementation:** [modem_utilities.c:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fmodem_utilities.c&lang=en#line-122)

  Source: [liquid.h:8801](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8801) · [LMX description: acoustic_liquid_dsp.lmx:1744](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-1744) · [liquid.h:8802](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8802) · [LMX description: acoustic_liquid_dsp.lmx:1744](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-1744)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b9fbf0659f08df5b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8802 (liquid_dsp: liquid_print_modulation_schemes)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8802) · [LMX description: acoustic_liquid_dsp.lmx:1744](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-1744)

- [`audio\dsp\liquid_print_windows`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_03b36de7089a5633)

  Print compact list of existing and available windowing functions

  **Call form `liquid_print_windows`:** C99 f() does not establish the argument contract

  **C implementation:** [windows.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fwindows.c&lang=en#line-61)

  Source: [liquid.h:7889](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7889) · [LMX description: acoustic_liquid_dsp.lmx:1745](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-1745) · [liquid.h:7890](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7890) · [LMX description: acoustic_liquid_dsp.lmx:1745](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-1745)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_03b36de7089a5633).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Window function](https://en.wikipedia.org/wiki/Window_function) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7890 (liquid_dsp: liquid_print_windows)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7890) · [LMX description: acoustic_liquid_dsp.lmx:1745](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-1745)

- [`audio\dsp\liquid_runtime_detect`](../../docs/core_catalog/bindings/audio.lm2#L30453)

  detect best runtime hardware acceleration mode to NULL for generic build-time version. For example, the CPU might support AVX2, but the algorithm might not have an implementation for AVX2 in which case liquid_runtime_detect() would return the next best option.

  **Call shape [`liquid_runtime_detect`](../../docs/core_catalog/bindings/audio.lm2#L30453):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_runtime_detect(input__impl)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  detect best runtime hardware acceleration mode

  </details>

  **C implementation:** [runtime.c:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Fruntime.c&lang=en#line-221)

  Source: [runtime.c:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Fruntime.c&lang=en#line-220) · [liquid.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-217) · [LMX adapter: audio.lm2:30443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30443)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f0e9746d1f39795c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:223 (liquid_dsp: liquid_runtime_detect)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-223) · [LMX adapter: audio.lm2:30443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30443)

- [`audio\dsp\liquid_runtime_supported`](../../docs/core_catalog/bindings/audio.lm2#L11068)

  check which instruction extensions are supported on this system

  **Call shape [`liquid_runtime_supported`](../../docs/core_catalog/bindings/audio.lm2#L11068):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_runtime_supported(input__q)
  ```

  **C implementation:** [runtime.c:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Fruntime.c&lang=en#line-209)

  Source: [runtime.c:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Fruntime.c&lang=en#line-208) · [liquid.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-141) · [LMX adapter: audio.lm2:11062](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11062)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_7e358a2814e932dc).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:142 (liquid_dsp: liquid_runtime_supported)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-142) · [LMX adapter: audio.lm2:11062](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11062)

- [`audio\dsp\liquid_tic`](../../docs/core_catalog/bindings/audio.lm2#L29140)

  compact: create and start timer

  **Call shape [`liquid_tic`](../../docs/core_catalog/bindings/audio.lm2#L29140):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_tic()
  ```

  **C implementation:** [timer.c:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Ftimer.c&lang=en#line-118)

  Source: [liquid.h:615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-615) · [LMX adapter: audio.lm2:29134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29134) · [liquid.h:616](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-616) · [LMX adapter: audio.lm2:29134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29134)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_fb045e148ee9af88).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:616 (liquid_dsp: liquid_tic)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-616) · [LMX adapter: audio.lm2:29134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29134)

- [`audio\dsp\liquid_timer_create`](../../docs/core_catalog/bindings/audio.lm2#L10678)

  create and start timer

  **Call shape [`liquid_timer_create`](../../docs/core_catalog/bindings/audio.lm2#L10678):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_timer_create(input__type)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  create liquid_timer object

  </details>

  **C implementation:** [timer.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Ftimer.c&lang=en#line-45)

  Source: [timer.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Ftimer.c&lang=en#line-44) · [liquid.h:602](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-602) · [LMX adapter: audio.lm2:10671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10671)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9ac6bae01b813280).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:603 (liquid_dsp: liquid_timer_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-603) · [LMX adapter: audio.lm2:10671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10671)

- [`audio\dsp\liquid_timer_destroy`](../../docs/core_catalog/bindings/audio.lm2#L11107)

  destroy timer

  **Call shape [`liquid_timer_destroy`](../../docs/core_catalog/bindings/audio.lm2#L11107):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_timer_destroy(input__q)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  create liquid_timer object

  </details>

  **C implementation:** [timer.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Ftimer.c&lang=en#line-68)

  Source: [timer.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Ftimer.c&lang=en#line-67) · [liquid.h:605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-605) · [LMX adapter: audio.lm2:11101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11101)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2b14c62558156b08).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:606 (liquid_dsp: liquid_timer_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-606) · [LMX adapter: audio.lm2:11101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11101)

- [`audio\dsp\liquid_timer_tic`](../../docs/core_catalog/bindings/audio.lm2#L11113)

  reset timer

  **Call shape [`liquid_timer_tic`](../../docs/core_catalog/bindings/audio.lm2#L11113):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_timer_tic(input__q)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  create liquid_timer object

  </details>

  **C implementation:** [timer.c:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Ftimer.c&lang=en#line-75)

  Source: [timer.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Ftimer.c&lang=en#line-74) · [liquid.h:608](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-608) · [LMX adapter: audio.lm2:11101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11101)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_efa312288cbc95f5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:609 (liquid_dsp: liquid_timer_tic)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-609) · [LMX adapter: audio.lm2:11101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11101)

- [`audio\dsp\liquid_timer_toc`](../../docs/core_catalog/bindings/audio.lm2#L11091)

  retrieve runtime in seconds since last tic

  **Call shape [`liquid_timer_toc`](../../docs/core_catalog/bindings/audio.lm2#L11091):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_timer_toc(input__q)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  get elapsed time since 'tic' in seconds

  </details>

  **C implementation:** [timer.c:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Ftimer.c&lang=en#line-89)

  Source: [timer.c:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Ftimer.c&lang=en#line-88) · [liquid.h:611](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-611) · [LMX adapter: audio.lm2:11085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11085)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e9ba38850d22c294).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:612 (liquid_dsp: liquid_timer_toc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-612) · [LMX adapter: audio.lm2:11085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11085)

- [`audio\dsp\liquid_toc`](../../docs/core_catalog/bindings/audio.lm2#L11097)

  compact: destroy timer and retrieve runtime in seconds

  **Call shape [`liquid_toc`](../../docs/core_catalog/bindings/audio.lm2#L11097):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_toc(input__q)
  ```

  **C implementation:** [timer.c:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Ftimer.c&lang=en#line-124)

  Source: [timer.c:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Ftimer.c&lang=en#line-123) · [liquid.h:618](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-618) · [LMX adapter: audio.lm2:11085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11085)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1c6b3882aa7736e0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:619 (liquid_dsp: liquid_toc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-619) · [LMX adapter: audio.lm2:11085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11085)

<a id="example-capi_39a0f53f6dcd0327"></a>
### LMX example · `liquid_libversion_number`

The three parts of a liquid-dsp version occupy one byte each. Version 1.8.3 is encoded as `0x010803`.

```lm2
LiquidMajorVersion:
    return: int
    run:
        int: version := audio\dsp\liquid_dsp\liquid_libversion_number()
        return: version >> 16
```

Shifting right by 16 bits leaves the major version, 1. This groups all 1.x releases together.

[`liquid_libversion_number`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_39a0f53f6dcd0327) · [Reference inputs](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lm2#L45) · [Call check](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lm2#L58)

**Practical examples**

- [Smoothing with three coefficients](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#scenario-more_science_three_tap_smoothing)
