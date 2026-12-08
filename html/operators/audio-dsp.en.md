# Signal processing

Signal processing — the liquid-dsp library.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `audio\dsp`.

Streaming processing operates on a sequence of samples. A filter, synchronizer or generator retains state between calls; preparation, block processing, reset and release form its usual lifecycle.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| liquid-dsp | [Help](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lm2) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L4616) | Streaming filters, modulation, resampling and signal-processing primitives. |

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

- [`audio\dsp\autocorr_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L33378)

  Create auto-correlator object with a particular window length and delay

  **Call shape [`autocorr_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L33378):**

  ```lm2
  audio\dsp\liquid_dsp\autocorr_cccf_create(input__window_size input__delay)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [autocorr.proto.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fautocorr.proto.c&lang=en#line-56)

  Source: [liquid.h:3226](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3226) · [liquid.h:3276](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3276)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d55af417e4557818).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: autocorr_cccf_create](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3276)

- [`audio\dsp\autocorr_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5122)

  Destroy auto-correlator object, freeing internal memory

  **Call shape [`autocorr_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5122):**

  ```lm2
  audio\dsp\liquid_dsp\autocorr_cccf_destroy(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [autocorr.proto.c:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fautocorr.proto.c&lang=en#line-81)

  Source: [liquid.h:3233](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3233) · [liquid.h:3276](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3276)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b120c337118e6120).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: autocorr_cccf_destroy](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3276)

- [`audio\dsp\autocorr_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L11193)

  Compute single auto-correlation output

  **Call shape [`autocorr_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L11193):**

  ```lm2
  audio\dsp\liquid_dsp\autocorr_cccf_execute(input__q input__rxx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [autocorr.proto.c:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fautocorr.proto.c&lang=en#line-149)

  Source: [liquid.h:3256](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3256) · [liquid.h:3276](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3276)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6524f7186e3b7eef).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: autocorr_cccf_execute](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3276)

- [`audio\dsp\autocorr_cccf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L11225)

  Compute auto-correlation on block of samples; the input and output arrays may have the same pointer

  **Call shape [`autocorr_cccf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L11225):**

  ```lm2
  audio\dsp\liquid_dsp\autocorr_cccf_execute_block(input__q input__x input__n input__rxx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [autocorr.proto.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fautocorr.proto.c&lang=en#line-170)

  Source: [liquid.h:3262](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3262) · [liquid.h:3276](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3276)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_234b03e7d24bdb49).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: autocorr_cccf_execute_block](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3276)

- [`audio\dsp\autocorr_cccf_get_energy`](../../docs/core_catalog/bindings/audio.lm2#L5112)

  return sum of squares of buffered samples

  **Call shape [`autocorr_cccf_get_energy`](../../docs/core_catalog/bindings/audio.lm2#L5112):**

  ```lm2
  audio\dsp\liquid_dsp\autocorr_cccf_get_energy(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [autocorr.proto.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fautocorr.proto.c&lang=en#line-187)

  Source: [liquid.h:3273](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3273) · [liquid.h:3276](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3276)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_7067d3fce0a8a074).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: autocorr_cccf_get_energy](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3276)

- [`audio\dsp\autocorr_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L5128)

  Print auto-correlator parameters to stdout

  **Call shape [`autocorr_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L5128):**

  ```lm2
  audio\dsp\liquid_dsp\autocorr_cccf_print(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [autocorr.proto.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fautocorr.proto.c&lang=en#line-112)

  Source: [liquid.h:3239](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3239) · [liquid.h:3276](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3276)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c23cf02aca7f329d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: autocorr_cccf_print](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3276)

- [`audio\dsp\autocorr_cccf_push`](../../docs/core_catalog/bindings/audio.lm2#L11180)

  Push sample into auto-correlator object

  **Call shape [`autocorr_cccf_push`](../../docs/core_catalog/bindings/audio.lm2#L11180):**

  ```lm2
  audio\dsp\liquid_dsp\autocorr_cccf_push(input__q input__x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [autocorr.proto.c:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fautocorr.proto.c&lang=en#line-119)

  Source: [liquid.h:3242](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3242) · [liquid.h:3276](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3276)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_eed4bfcc20f5648b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: autocorr_cccf_push](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3276)

- [`audio\dsp\autocorr_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L5134)

  Reset auto-correlator object's internals

  **Call shape [`autocorr_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L5134):**

  ```lm2
  audio\dsp\liquid_dsp\autocorr_cccf_reset(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [autocorr.proto.c:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fautocorr.proto.c&lang=en#line-96)

  Source: [liquid.h:3236](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3236) · [liquid.h:3276](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3276)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4e5c39def9669700).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: autocorr_cccf_reset](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3276)

- [`audio\dsp\autocorr_cccf_write`](../../docs/core_catalog/bindings/audio.lm2#L11208)

  Write block of samples to auto-correlator object

  **Call shape [`autocorr_cccf_write`](../../docs/core_catalog/bindings/audio.lm2#L11208):**

  ```lm2
  audio\dsp\liquid_dsp\autocorr_cccf_write(input__q input__x input__n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [autocorr.proto.c:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fautocorr.proto.c&lang=en#line-138)

  Source: [liquid.h:3248](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3248) · [liquid.h:3276](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3276)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_27b8b85d9de0d87c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: autocorr_cccf_write](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3276)

- [`audio\dsp\autocorr_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L33390)

  Create auto-correlator object with a particular window length and delay

  **Call shape [`autocorr_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L33390):**

  ```lm2
  audio\dsp\liquid_dsp\autocorr_rrrf_create(input__window_size input__delay)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [autocorr.proto.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fautocorr.proto.c&lang=en#line-56)

  Source: [liquid.h:3226](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3226) · [liquid.h:3281](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3281)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_00b0cd878bb9aab1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: autocorr_rrrf_create](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3281)

- [`audio\dsp\autocorr_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5165)

  Destroy auto-correlator object, freeing internal memory

  **Call shape [`autocorr_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5165):**

  ```lm2
  audio\dsp\liquid_dsp\autocorr_rrrf_destroy(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [autocorr.proto.c:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fautocorr.proto.c&lang=en#line-81)

  Source: [liquid.h:3233](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3233) · [liquid.h:3281](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3281)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_eed3c43798e7a742).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: autocorr_rrrf_destroy](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3281)

- [`audio\dsp\autocorr_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L11251)

  Compute single auto-correlation output

  **Call shape [`autocorr_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L11251):**

  ```lm2
  audio\dsp\liquid_dsp\autocorr_rrrf_execute(input__q input__rxx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [autocorr.proto.c:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fautocorr.proto.c&lang=en#line-149)

  Source: [liquid.h:3256](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3256) · [liquid.h:3281](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3281)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_33eaee734354cb88).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: autocorr_rrrf_execute](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3281)

- [`audio\dsp\autocorr_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L11283)

  Compute auto-correlation on block of samples; the input and output arrays may have the same pointer

  **Call shape [`autocorr_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L11283):**

  ```lm2
  audio\dsp\liquid_dsp\autocorr_rrrf_execute_block(input__q input__x input__n input__rxx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [autocorr.proto.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fautocorr.proto.c&lang=en#line-170)

  Source: [liquid.h:3262](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3262) · [liquid.h:3281](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3281)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0b72bf5697079140).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: autocorr_rrrf_execute_block](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3281)

- [`audio\dsp\autocorr_rrrf_get_energy`](../../docs/core_catalog/bindings/audio.lm2#L5155)

  return sum of squares of buffered samples

  **Call shape [`autocorr_rrrf_get_energy`](../../docs/core_catalog/bindings/audio.lm2#L5155):**

  ```lm2
  audio\dsp\liquid_dsp\autocorr_rrrf_get_energy(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [autocorr.proto.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fautocorr.proto.c&lang=en#line-187)

  Source: [liquid.h:3273](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3273) · [liquid.h:3281](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3281)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3bc5fc55847bba6e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: autocorr_rrrf_get_energy](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3281)

- [`audio\dsp\autocorr_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L5171)

  Print auto-correlator parameters to stdout

  **Call shape [`autocorr_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L5171):**

  ```lm2
  audio\dsp\liquid_dsp\autocorr_rrrf_print(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [autocorr.proto.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fautocorr.proto.c&lang=en#line-112)

  Source: [liquid.h:3239](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3239) · [liquid.h:3281](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3281)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6e44e108269145a5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: autocorr_rrrf_print](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3281)

- [`audio\dsp\autocorr_rrrf_push`](../../docs/core_catalog/bindings/audio.lm2#L11238)

  Push sample into auto-correlator object

  **Call shape [`autocorr_rrrf_push`](../../docs/core_catalog/bindings/audio.lm2#L11238):**

  ```lm2
  audio\dsp\liquid_dsp\autocorr_rrrf_push(input__q input__x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [autocorr.proto.c:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fautocorr.proto.c&lang=en#line-119)

  Source: [liquid.h:3242](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3242) · [liquid.h:3281](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3281)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3a5b9737394cfe9d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: autocorr_rrrf_push](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3281)

- [`audio\dsp\autocorr_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L5177)

  Reset auto-correlator object's internals

  **Call shape [`autocorr_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L5177):**

  ```lm2
  audio\dsp\liquid_dsp\autocorr_rrrf_reset(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [autocorr.proto.c:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fautocorr.proto.c&lang=en#line-96)

  Source: [liquid.h:3236](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3236) · [liquid.h:3281](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3281)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9df71cbca23bbdac).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: autocorr_rrrf_reset](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3281)

- [`audio\dsp\autocorr_rrrf_write`](../../docs/core_catalog/bindings/audio.lm2#L11266)

  Write block of samples to auto-correlator object

  **Call shape [`autocorr_rrrf_write`](../../docs/core_catalog/bindings/audio.lm2#L11266):**

  ```lm2
  audio\dsp\liquid_dsp\autocorr_rrrf_write(input__q input__x input__n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [autocorr.proto.c:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fautocorr.proto.c&lang=en#line-138)

  Source: [liquid.h:3248](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3248) · [liquid.h:3281](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3281)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_83ac4a5f7a8d6fc4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: autocorr_rrrf_write](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3281)

- [`audio\dsp\bsequence_accumulate`](../../docs/core_catalog/bindings/audio.lm2#L5397)

  accumulate the 1's in a binary sequence

  **Call shape [`bsequence_accumulate`](../../docs/core_catalog/bindings/audio.lm2#L5397):**

  ```lm2
  audio\dsp\liquid_dsp\bsequence_accumulate(input__bs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bsequence.c:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fbsequence.c&lang=en#line-257)

  Source: [bsequence.c:256](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/sequence/src/bsequence.c#L256) · [liquid.h:10609](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10609)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e1c554187fecd9f2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: bsequence_accumulate](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10610)

- [`audio\dsp\bsequence_add`](../../docs/core_catalog/bindings/audio.lm2#L5329)

  compute the binary addition of two bit sequences

  **Call shape [`bsequence_add`](../../docs/core_catalog/bindings/audio.lm2#L5329):**

  ```lm2
  audio\dsp\liquid_dsp\bsequence_add(input__bs1 input__bs2 input__bs3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bsequence.c:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fbsequence.c&lang=en#line-213)

  Source: [bsequence.c:212](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/sequence/src/bsequence.c#L212) · [liquid.h:10603](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10603)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c4cfb909ca1d41ea).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: bsequence_add](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10604)

- [`audio\dsp\bsequence_circshift`](../../docs/core_catalog/bindings/audio.lm2#L5365)

  circular shift (left)

  **Call shape [`bsequence_circshift`](../../docs/core_catalog/bindings/audio.lm2#L5365):**

  ```lm2
  audio\dsp\liquid_dsp\bsequence_circshift(input__bs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bsequence.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fbsequence.c&lang=en#line-175)

  Source: [bsequence.c:174](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/sequence/src/bsequence.c#L174) · [liquid.h:10597](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10597)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5d9c4bd6555d4662).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: bsequence_circshift](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10598)

- [`audio\dsp\bsequence_correlate`](../../docs/core_catalog/bindings/audio.lm2#L5354)

  Correlate two binary sequences together

  **Call shape [`bsequence_correlate`](../../docs/core_catalog/bindings/audio.lm2#L5354):**

  ```lm2
  audio\dsp\liquid_dsp\bsequence_correlate(input__bs1 input__bs2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bsequence.c:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fbsequence.c&lang=en#line-186)

  Source: [bsequence.c:185](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/sequence/src/bsequence.c#L185) · [liquid.h:10600](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10600)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1cf2ae0af5169bd1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: bsequence_correlate](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10601)

- [`audio\dsp\bsequence_create`](../../docs/core_catalog/bindings/audio.lm2#L33476)

  Create a binary sequence of a specific length (number of bits)

  **Call shape [`bsequence_create`](../../docs/core_catalog/bindings/audio.lm2#L33476):**

  ```lm2
  audio\dsp\liquid_dsp\bsequence_create(input_num_bits)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bsequence.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fbsequence.c&lang=en#line-46)

  Source: [bsequence.c:45](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/sequence/src/bsequence.c#L45) · [liquid.h:10577](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10577)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a2aca2d24ad77ce1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: bsequence_create](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10578)

- [`audio\dsp\bsequence_create_ccodes`](../../docs/core_catalog/bindings/audio.lm2#L5312)

  Complementary codes

  **Call shape [`bsequence_create_ccodes`](../../docs/core_catalog/bindings/audio.lm2#L5312):**

  ```lm2
  audio\dsp\liquid_dsp\bsequence_create_ccodes(input__a input__b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bsequence.c:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fbsequence.c&lang=en#line-293)

  Source: [bsequence.c:291](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/sequence/src/bsequence.c#L291) · [liquid.h:10618](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10618)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_be62df859125b8d3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: bsequence_create_ccodes](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10624)

- [`audio\dsp\bsequence_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5372)

  Free memory in a binary sequence

  **Call shape [`bsequence_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5372):**

  ```lm2
  audio\dsp\liquid_dsp\bsequence_destroy(input__bs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bsequence.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fbsequence.c&lang=en#line-82)

  Source: [bsequence.c:81](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/sequence/src/bsequence.c#L81) · [liquid.h:10580](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10580)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4da9587544a653fa).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: bsequence_destroy](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10581)

- [`audio\dsp\bsequence_get_length`](../../docs/core_catalog/bindings/audio.lm2#L5404)

  Gen length of binary sequence object (number of bits)

  **Call shape [`bsequence_get_length`](../../docs/core_catalog/bindings/audio.lm2#L5404):**

  ```lm2
  audio\dsp\liquid_dsp\bsequence_get_length(input__bs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bsequence.c:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fbsequence.c&lang=en#line-269)

  Source: [bsequence.c:268](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/sequence/src/bsequence.c#L268) · [liquid.h:10612](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10612)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4c69b4b0a0cd079b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: bsequence_get_length](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10613)

- [`audio\dsp\bsequence_index`](../../docs/core_catalog/bindings/audio.lm2#L11455)

  Gen bit value of binary sequence indexed a particular bit

  **Call shape [`bsequence_index`](../../docs/core_catalog/bindings/audio.lm2#L11455):**

  ```lm2
  audio\dsp\liquid_dsp\bsequence_index(input__bs input__i)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bsequence.c:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fbsequence.c&lang=en#line-275)

  Source: [bsequence.c:274](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/sequence/src/bsequence.c#L274) · [liquid.h:10615](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10615)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2418e77c616362a1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: bsequence_index](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10616)

- [`audio\dsp\bsequence_init`](../../docs/core_catalog/bindings/audio.lm2#L11428)

  initialize sequence on external array

  **Call shape [`bsequence_init`](../../docs/core_catalog/bindings/audio.lm2#L11428):**

  ```lm2
  audio\dsp\liquid_dsp\bsequence_init(input__bs input__v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bsequence.c:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fbsequence.c&lang=en#line-96)

  Source: [bsequence.c:95](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/sequence/src/bsequence.c#L95) · [liquid.h:10586](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10586)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_345b1fcda6e4e9b5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: bsequence_init](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10587)

- [`audio\dsp\bsequence_init_msequence`](../../docs/core_catalog/bindings/audio.lm2#L11414)

  Initialize a bsequence object on an msequence object

  **Call shape [`bsequence_init_msequence`](../../docs/core_catalog/bindings/audio.lm2#L11414):**

  ```lm2
  audio\dsp\liquid_dsp\bsequence_init_msequence(input__bs input__ms)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [msequence.c:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fmsequence.c&lang=en#line-201)

  Source: [msequence.c:198](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/sequence/src/msequence.c#L198) · [liquid.h:10701](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10701)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ae8a9119ba2c2c25).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: bsequence_init_msequence](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10704)

- [`audio\dsp\bsequence_mul`](../../docs/core_catalog/bindings/audio.lm2#L5340)

  compute the binary multiplication of two bit sequences

  **Call shape [`bsequence_mul`](../../docs/core_catalog/bindings/audio.lm2#L5340):**

  ```lm2
  audio\dsp\liquid_dsp\bsequence_mul(input__bs1 input__bs2 input__bs3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bsequence.c:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fbsequence.c&lang=en#line-235)

  Source: [bsequence.c:234](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/sequence/src/bsequence.c#L234) · [liquid.h:10606](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10606)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_cb80916913c4eecd).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: bsequence_mul](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10607)

- [`audio\dsp\bsequence_print`](../../docs/core_catalog/bindings/audio.lm2#L5379)

  Print sequence to the screen

  **Call shape [`bsequence_print`](../../docs/core_catalog/bindings/audio.lm2#L5379):**

  ```lm2
  audio\dsp\liquid_dsp\bsequence_print(input__bs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bsequence.c:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fbsequence.c&lang=en#line-117)

  Source: [bsequence.c:116](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/sequence/src/bsequence.c#L116) · [liquid.h:10590](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10590)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9a942f614e417184).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: bsequence_print](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10591)

- [`audio\dsp\bsequence_push`](../../docs/core_catalog/bindings/audio.lm2#L11442)

  Push bit into to back of a binary sequence

  **Call shape [`bsequence_push`](../../docs/core_catalog/bindings/audio.lm2#L11442):**

  ```lm2
  audio\dsp\liquid_dsp\bsequence_push(input__bs input__bit)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bsequence.c:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fbsequence.c&lang=en#line-147)

  Source: [bsequence.c:146](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/sequence/src/bsequence.c#L146) · [liquid.h:10593](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10593)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_872e375916b77270).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: bsequence_push](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10594)

- [`audio\dsp\bsequence_reset`](../../docs/core_catalog/bindings/audio.lm2#L5386)

  Clear binary sequence (set to 0's)

  **Call shape [`bsequence_reset`](../../docs/core_catalog/bindings/audio.lm2#L5386):**

  ```lm2
  audio\dsp\liquid_dsp\bsequence_reset(input__bs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bsequence.c:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fbsequence.c&lang=en#line-89)

  Source: [liquid.h:10583](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10583) · [liquid.h:10584](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10584)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a50047106dfe1819).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: bsequence_reset](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10584)

- [`audio\dsp\msequence_advance`](../../docs/core_catalog/bindings/audio.lm2#L28463)

  Advance msequence on shift register, returning output bit

  **Call shape [`msequence_advance`](../../docs/core_catalog/bindings/audio.lm2#L28463):**

  ```lm2
  audio\dsp\liquid_dsp\msequence_advance(input__ms)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [msequence.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fmsequence.c&lang=en#line-163)

  Source: [msequence.c:162](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/sequence/src/msequence.c#L162) · [liquid.h:10688](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10688)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_8d9f9b25fed9cc90).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: msequence_advance](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10689)

- [`audio\dsp\msequence_copy`](../../docs/core_catalog/bindings/audio.lm2#L28503)

  Copy maximal-length sequence (m-sequence) object

  **Call shape [`msequence_copy`](../../docs/core_catalog/bindings/audio.lm2#L28503):**

  ```lm2
  audio\dsp\liquid_dsp\msequence_copy(input_q_orig)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [msequence.c:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fmsequence.c&lang=en#line-75)

  Source: [msequence.c:74](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/sequence/src/msequence.c#L74) · [liquid.h:10673](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10673)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_cb072beb04219c47).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: msequence_copy](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10674)

- [`audio\dsp\msequence_create`](../../docs/core_catalog/bindings/audio.lm2#L32867)

  Create a maximal-length sequence (m-sequence) object with an internal shift register length of _m bits.

  **Call shape [`msequence_create`](../../docs/core_catalog/bindings/audio.lm2#L32867):**

  ```lm2
  audio\dsp\liquid_dsp\msequence_create(input__m input__g input__a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [msequence.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fmsequence.c&lang=en#line-51)

  Source: [msequence.c:46](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/sequence/src/msequence.c#L46) · [liquid.h:10664](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10664)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_edd1ed5da4836521).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: msequence_create](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10669)

- [`audio\dsp\msequence_create_default`](../../docs/core_catalog/bindings/audio.lm2#L32913)

  Creates a default maximal-length sequence

  **Call shape [`msequence_create_default`](../../docs/core_catalog/bindings/audio.lm2#L32913):**

  ```lm2
  audio\dsp\liquid_dsp\msequence_create_default(input__m)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [msequence.c:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fmsequence.c&lang=en#line-105)

  Source: [msequence.c:104](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/sequence/src/msequence.c#L104) · [liquid.h:10679](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10679)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2b96ab5786b33c45).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: msequence_create_default](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10680)

- [`audio\dsp\msequence_create_genpoly`](../../docs/core_catalog/bindings/audio.lm2#L32610)

  create a maximal-length sequence (m-sequence) object from a generator polynomial

  **Call shape [`msequence_create_genpoly`](../../docs/core_catalog/bindings/audio.lm2#L32610):**

  ```lm2
  audio\dsp\liquid_dsp\msequence_create_genpoly(input__g)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [msequence.c:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fmsequence.c&lang=en#line-88)

  Source: [msequence.c:87](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/sequence/src/msequence.c#L87) · [liquid.h:10676](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10676)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ca85b03af5b2cc32).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: msequence_create_genpoly](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10677)

- [`audio\dsp\msequence_destroy`](../../docs/core_catalog/bindings/audio.lm2#L28437)

  Destroy an msequence object, freeing all internal memory

  **Call shape [`msequence_destroy`](../../docs/core_catalog/bindings/audio.lm2#L28437):**

  ```lm2
  audio\dsp\liquid_dsp\msequence_destroy(input__m)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [msequence.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fmsequence.c&lang=en#line-148)

  Source: [msequence.c:147](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/sequence/src/msequence.c#L147) · [liquid.h:10682](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10682)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_8903546f590f25e0).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: msequence_destroy](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10683)

- [`audio\dsp\msequence_generate_symbol`](../../docs/core_catalog/bindings/audio.lm2#L17999)

  Generate pseudo-random symbol from shift register by advancing _bps bits and returning compacted symbol

  **Call shape [`msequence_generate_symbol`](../../docs/core_catalog/bindings/audio.lm2#L17999):**

  ```lm2
  audio\dsp\liquid_dsp\msequence_generate_symbol(input__ms input__bps)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [msequence.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fmsequence.c&lang=en#line-179)

  Source: [msequence.c:176](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/sequence/src/msequence.c#L176) · [liquid.h:10691](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10691)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_60a99df51a6d3bcc).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: msequence_generate_symbol](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10695)

- [`audio\dsp\msequence_genpoly_period`](../../docs/core_catalog/bindings/audio.lm2#L32564)

  Measure the period of a generator polynomial

  **Call shape [`msequence_genpoly_period`](../../docs/core_catalog/bindings/audio.lm2#L32564):**

  ```lm2
  audio\dsp\liquid_dsp\msequence_genpoly_period(input__g)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [msequence.c:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fmsequence.c&lang=en#line-268)

  Source: [msequence.c:267](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/sequence/src/msequence.c#L267) · [liquid.h:10726](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10726)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5fccf46c449a3b08).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: msequence_genpoly_period](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10727)

- [`audio\dsp\msequence_get_genpoly`](../../docs/core_catalog/bindings/audio.lm2#L28469)

  Get the generator polynomial, g

  **Call shape [`msequence_get_genpoly`](../../docs/core_catalog/bindings/audio.lm2#L28469):**

  ```lm2
  audio\dsp\liquid_dsp\msequence_get_genpoly(input__ms)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [msequence.c:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fmsequence.c&lang=en#line-226)

  Source: [msequence.c:225](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/sequence/src/msequence.c#L225) · [liquid.h:10713](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10713)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_570c540fcc44253b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: msequence_get_genpoly](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10714)

- [`audio\dsp\msequence_get_genpoly_length`](../../docs/core_catalog/bindings/audio.lm2#L28475)

  Get the length of the generator polynomial, g (m)

  **Call shape [`msequence_get_genpoly_length`](../../docs/core_catalog/bindings/audio.lm2#L28475):**

  ```lm2
  audio\dsp\liquid_dsp\msequence_get_genpoly_length(input__ms)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [msequence.c:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fmsequence.c&lang=en#line-214)

  Source: [msequence.c:213](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/sequence/src/msequence.c#L213) · [liquid.h:10707](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10707)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4329d30780ada9e5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: msequence_get_genpoly_length](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10708)

- [`audio\dsp\msequence_get_length`](../../docs/core_catalog/bindings/audio.lm2#L28481)

  Get the length of the sequence (n=2^m-1)

  **Call shape [`msequence_get_length`](../../docs/core_catalog/bindings/audio.lm2#L28481):**

  ```lm2
  audio\dsp\liquid_dsp\msequence_get_length(input__ms)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [msequence.c:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fmsequence.c&lang=en#line-220)

  Source: [msequence.c:219](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/sequence/src/msequence.c#L219) · [liquid.h:10710](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10710)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f524f7873d76bcd2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: msequence_get_length](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10711)

- [`audio\dsp\msequence_get_state`](../../docs/core_catalog/bindings/audio.lm2#L28487)

  Get the internal state of the sequence

  **Call shape [`msequence_get_state`](../../docs/core_catalog/bindings/audio.lm2#L28487):**

  ```lm2
  audio\dsp\liquid_dsp\msequence_get_state(input__ms)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [msequence.c:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fmsequence.c&lang=en#line-232)

  Source: [msequence.c:231](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/sequence/src/msequence.c#L231) · [liquid.h:10716](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10716)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d2dd82ce96e4b584).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: msequence_get_state](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10717)

- [`audio\dsp\msequence_measure_period`](../../docs/core_catalog/bindings/audio.lm2#L28493)

  Measure the period the shift register (should be 2^m-1 with a proper generator polynomial)

  **Call shape [`msequence_measure_period`](../../docs/core_catalog/bindings/audio.lm2#L28493):**

  ```lm2
  audio\dsp\liquid_dsp\msequence_measure_period(input__ms)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [msequence.c:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fmsequence.c&lang=en#line-249)

  Source: [msequence.c:248](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/sequence/src/msequence.c#L248) · [liquid.h:10723](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10723)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e96d58c59441ebd2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: msequence_measure_period](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10724)

- [`audio\dsp\msequence_print`](../../docs/core_catalog/bindings/audio.lm2#L28443)

  Prints the sequence's internal state to the screen

  **Call shape [`msequence_print`](../../docs/core_catalog/bindings/audio.lm2#L28443):**

  ```lm2
  audio\dsp\liquid_dsp\msequence_print(input__m)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [msequence.c:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fmsequence.c&lang=en#line-155)

  Source: [msequence.c:154](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/sequence/src/msequence.c#L154) · [liquid.h:10685](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10685)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_98f515fdcce012d6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: msequence_print](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10686)

- [`audio\dsp\msequence_reset`](../../docs/core_catalog/bindings/audio.lm2#L28453)

  Reset msequence shift register to original state, typically '1'

  **Call shape [`msequence_reset`](../../docs/core_catalog/bindings/audio.lm2#L28453):**

  ```lm2
  audio\dsp\liquid_dsp\msequence_reset(input__ms)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [msequence.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fmsequence.c&lang=en#line-192)

  Source: [msequence.c:191](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/sequence/src/msequence.c#L191) · [liquid.h:10698](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10698)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2b415475fe461694).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: msequence_reset](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10699)

- [`audio\dsp\msequence_set_state`](../../docs/core_catalog/bindings/audio.lm2#L17987)

  Set the internal state of the sequence

  **Call shape [`msequence_set_state`](../../docs/core_catalog/bindings/audio.lm2#L17987):**

  ```lm2
  audio\dsp\liquid_dsp\msequence_set_state(input__ms input__a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [msequence.c:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fsequence%2Fsrc%2Fmsequence.c&lang=en#line-238)

  Source: [msequence.c:237](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/sequence/src/msequence.c#L237) · [liquid.h:10719](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10719)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2f7936029a06b6e5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: msequence_set_state](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10720)

<a id="purpose-windows"></a>
## Window functions

A window function gives a sample's weight within a finite block. Spectral analysis applies those weights to the samples of the selected window.

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_i`, `_wlen` | Window sample index and full window length in samples. |
| `_beta`, `_as`, `_t`, `_dt`, `_arg`, `_type` | Selected window parameters: shape, attenuation in dB or fractional offset; `_type` selects the window family. |
| `_v`, `_n` | For a `window` object, samples being appended and their count; reading returns the current contiguous window region. |

- [`audio\dsp\blackmanharris`](../../docs/core_catalog/bindings/audio.lm2#L32663)

  **Call shape [`blackmanharris`](../../docs/core_catalog/bindings/audio.lm2#L32663):**

  ```lm2
  audio\dsp\liquid_dsp\blackmanharris(input__i input__wlen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [windows.c:383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fwindows.c&lang=en#line-383)

  Source: [liquid.h:7979](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7979) · [windows.c:383](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/liquid_dsp/src/math/src/windows.c#L383)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_eb3a8fb5c02aba7f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: blackmanharris](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7979)

- [`audio\dsp\blackmanharris7`](../../docs/core_catalog/bindings/audio.lm2#L32669)

  **Call shape [`blackmanharris7`](../../docs/core_catalog/bindings/audio.lm2#L32669):**

  ```lm2
  audio\dsp\liquid_dsp\blackmanharris7(input__i input__wlen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [windows.c:386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fwindows.c&lang=en#line-386)

  Source: [liquid.h:7980](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7980) · [windows.c:386](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/liquid_dsp/src/math/src/windows.c#L386)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3bf9eb5810615c0d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: blackmanharris7](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7980)

- [`audio\dsp\flattop`](../../docs/core_catalog/bindings/audio.lm2#L32675)

  **Call shape [`flattop`](../../docs/core_catalog/bindings/audio.lm2#L32675):**

  ```lm2
  audio\dsp\liquid_dsp\flattop(input__i input__wlen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [windows.c:389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fwindows.c&lang=en#line-389)

  Source: [liquid.h:7981](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7981) · [windows.c:389](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/liquid_dsp/src/math/src/windows.c#L389)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d69d076b56c60874).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: flattop](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7981)

- [`audio\dsp\hann`](../../docs/core_catalog/bindings/audio.lm2#L32687)

  **Call shape [`hann`](../../docs/core_catalog/bindings/audio.lm2#L32687):**

  ```lm2
  audio\dsp\liquid_dsp\hann(input__i input__wlen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [windows.c:380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fwindows.c&lang=en#line-380)

  Source: [liquid.h:7978](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7978) · [windows.c:380](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/liquid_dsp/src/math/src/windows.c#L380)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_8311e57dfc27fa6a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: hann](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7978)

- [`audio\dsp\kaiser`](../../docs/core_catalog/bindings/audio.lm2#L27283)

  shim to support legacy APIs (backwards compatible with 1.3.2)

  **Call shape [`kaiser`](../../docs/core_catalog/bindings/audio.lm2#L27283):**

  ```lm2
  audio\dsp\liquid_dsp\kaiser(input__i input__wlen input__beta input__dt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [windows.c:374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fwindows.c&lang=en#line-374)

  Source: [windows.c:372](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/math/src/windows.c#L372) · [liquid.h:7975](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7975)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_7e41c2983bac8fae).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Window function](https://en.wikipedia.org/wiki/Window_function) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: kaiser](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7976)

- [`audio\dsp\kaiser_beta_As`](../../docs/core_catalog/bindings/audio.lm2#L8472)

  returns the Kaiser window beta factor give the filter's target stop-band attenuation (As) [Vaidyanathan:1993]

  **Call shape [`kaiser_beta_As`](../../docs/core_catalog/bindings/audio.lm2#L8472):**

  ```lm2
  audio\dsp\liquid_dsp\kaiser_beta_As(input__as)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [firdes.c:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdes.c&lang=en#line-248)

  Source: [firdes.c:245](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/filter/src/firdes.c#L245) · [liquid.h:2646](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2646)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_313e5472dee0cf67).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Window function](https://en.wikipedia.org/wiki/Window_function) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: kaiser_beta_As](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2649)

- [`audio\dsp\kbd`](../../docs/core_catalog/bindings/audio.lm2#L27078)

  **Call shape [`kbd`](../../docs/core_catalog/bindings/audio.lm2#L27078):**

  ```lm2
  audio\dsp\liquid_dsp\kbd(input__i input__wlen input__beta)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [windows.c:398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fwindows.c&lang=en#line-398)

  Source: [liquid.h:7984](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7984) · [windows.c:398](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/liquid_dsp/src/math/src/windows.c#L398)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3dce0343f807f168).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: kbd](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7984)

- [`audio\dsp\kbd_window`](../../docs/core_catalog/bindings/audio.lm2#L26110)

  **Call shape [`kbd_window`](../../docs/core_catalog/bindings/audio.lm2#L26110):**

  ```lm2
  audio\dsp\liquid_dsp\kbd_window(input__wlen input__beta input__w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [windows.c:401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fwindows.c&lang=en#line-401)

  Source: [liquid.h:7985](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7985) · [windows.c:401](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/liquid_dsp/src/math/src/windows.c#L401)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_005937bc3daca490).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Window function](https://en.wikipedia.org/wiki/Window_function) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: kbd_window](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7985)

- [`audio\dsp\liquid_blackmanharris`](../../docs/core_catalog/bindings/audio.lm2#L32694)

  Blackman-harris window

  **Call shape [`liquid_blackmanharris`](../../docs/core_catalog/bindings/audio.lm2#L32694):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_blackmanharris(input__i input__wlen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [windows.c:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fwindows.c&lang=en#line-262)

  Source: [windows.c:261](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/math/src/windows.c#L261) · [liquid.h:7925](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7925)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_7b89ee57c14b8326).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: liquid_blackmanharris](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7928)

- [`audio\dsp\liquid_blackmanharris7`](../../docs/core_catalog/bindings/audio.lm2#L32701)

  7th order Blackman-harris window

  **Call shape [`liquid_blackmanharris7`](../../docs/core_catalog/bindings/audio.lm2#L32701):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_blackmanharris7(input__i input__wlen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [windows.c:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fwindows.c&lang=en#line-283)

  Source: [windows.c:282](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/math/src/windows.c#L282) · [liquid.h:7931](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7931)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2e3018c00f2f56e4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: liquid_blackmanharris7](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7934)

- [`audio\dsp\liquid_flattop`](../../docs/core_catalog/bindings/audio.lm2#L32708)

  Flat-top window

  **Call shape [`liquid_flattop`](../../docs/core_catalog/bindings/audio.lm2#L32708):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_flattop(input__i input__wlen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [windows.c:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fwindows.c&lang=en#line-306)

  Source: [windows.c:305](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/math/src/windows.c#L305) · [liquid.h:7937](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7937)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3ac2f5c0bd0fdbfa).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: liquid_flattop](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7940)

- [`audio\dsp\liquid_hann`](../../docs/core_catalog/bindings/audio.lm2#L32722)

  Hann window

  **Call shape [`liquid_hann`](../../docs/core_catalog/bindings/audio.lm2#L32722):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_hann(input__i input__wlen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [windows.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fwindows.c&lang=en#line-247)

  Source: [windows.c:246](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/math/src/windows.c#L246) · [liquid.h:7919](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7919)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_66ff91e28b43f5fa).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: liquid_hann](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7922)

- [`audio\dsp\liquid_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L27086)

  Kaiser window

  **Call shape [`liquid_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L27086):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_kaiser(input__i input__wlen input__beta)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [windows.c:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fwindows.c&lang=en#line-212)

  Source: [windows.c:208](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/math/src/windows.c#L208) · [liquid.h:7905](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7905)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_28ed69cd01c37fa4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Window function](https://en.wikipedia.org/wiki/Window_function) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: liquid_kaiser](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7909)

- [`audio\dsp\liquid_kbd`](../../docs/core_catalog/bindings/audio.lm2#L27094)

  Kaiser-Bessel derived window (single sample)

  **Call shape [`liquid_kbd`](../../docs/core_catalog/bindings/audio.lm2#L27094):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_kbd(input__i input__wlen input__beta)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [windows.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fwindows.c&lang=en#line-128)

  Source: [windows.c:126](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/math/src/windows.c#L126) · [liquid.h:7959](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7959)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ea969a4b633a897a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: liquid_kbd](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7963)

- [`audio\dsp\liquid_kbd_window`](../../docs/core_catalog/bindings/audio.lm2#L26118)

  Kaiser-Bessel derived window (full window)

  **Call shape [`liquid_kbd_window`](../../docs/core_catalog/bindings/audio.lm2#L26118):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_kbd_window(input__wlen input__beta input__w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [windows.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fwindows.c&lang=en#line-168)

  Source: [windows.c:166](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/math/src/windows.c#L166) · [liquid.h:7967](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7967)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ce3d526a88122cc1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Window function](https://en.wikipedia.org/wiki/Window_function) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: liquid_kbd_window](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7971)

- [`audio\dsp\liquid_rcostaper_window`](../../docs/core_catalog/bindings/audio.lm2#L32645)

  raised-cosine tapering window

  **Call shape [`liquid_rcostaper_window`](../../docs/core_catalog/bindings/audio.lm2#L32645):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_rcostaper_window(input__i input__wlen input__t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [windows.c:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fwindows.c&lang=en#line-351)

  Source: [windows.c:347](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/math/src/windows.c#L347) · [liquid.h:7951](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7951)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9fe5ac896236178b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Window function](https://en.wikipedia.org/wiki/Window_function) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: liquid_rcostaper_window](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7955)

- [`audio\dsp\liquid_rcostaper_windowf`](../../docs/core_catalog/bindings/audio.lm2#L32652)

  **Call shape [`liquid_rcostaper_windowf`](../../docs/core_catalog/bindings/audio.lm2#L32652):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_rcostaper_windowf(input__i input__wlen input__t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [windows.c:395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fwindows.c&lang=en#line-395)

  Source: [liquid.h:7983](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7983) · [windows.c:395](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/liquid_dsp/src/math/src/windows.c#L395)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a73a7a2079c2249d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Window function](https://en.wikipedia.org/wiki/Window_function) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: liquid_rcostaper_windowf](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7983)

- [`audio\dsp\liquid_windowf`](../../docs/core_catalog/bindings/audio.lm2#L17820)

  generic window function given type

  **Call shape [`liquid_windowf`](../../docs/core_catalog/bindings/audio.lm2#L17820):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_windowf(input__type input__i input__wlen input__arg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [windows.c:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fwindows.c&lang=en#line-104)

  Source: [windows.c:99](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/math/src/windows.c#L99) · [liquid.h:7895](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7895)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c16c9b23c32b919b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Window function](https://en.wikipedia.org/wiki/Window_function) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: liquid_windowf](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7900)

- [`audio\dsp\windowcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L33680)

  Copy object including all internal objects and state

  **Call shape [`windowcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L33680):**

  ```lm2
  audio\dsp\liquid_dsp\windowcf_copy(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [window.proto.c:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fwindow.proto.c&lang=en#line-111)

  Source: [liquid.h:1016](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1016) · [liquid.h:1077](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1077)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_465eb8ef106cadda).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Window function](https://en.wikipedia.org/wiki/Window_function) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: windowcf_copy](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1077)

- [`audio\dsp\windowcf_create`](../../docs/core_catalog/bindings/audio.lm2#L33109)

  Create window buffer object of a fixed length. Samples may be pushed into the buffer which retains the most recent \(n\) samples.

  **Call shape [`windowcf_create`](../../docs/core_catalog/bindings/audio.lm2#L33109):**

  ```lm2
  audio\dsp\liquid_dsp\windowcf_create(input__n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [window.proto.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fwindow.proto.c&lang=en#line-45)

  Source: [liquid.h:1000](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1000) · [liquid.h:1077](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1077)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2d4c55e1092d3d54).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Window function](https://en.wikipedia.org/wiki/Window_function) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: windowcf_create](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1077)

- [`audio\dsp\windowcf_debug_print`](../../docs/core_catalog/bindings/audio.lm2#L33690)

  Print window object to stdout (with extra information)

  **Call shape [`windowcf_debug_print`](../../docs/core_catalog/bindings/audio.lm2#L33690):**

  ```lm2
  audio\dsp\liquid_dsp\windowcf_debug_print(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [window.proto.c:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fwindow.proto.c&lang=en#line-155)

  Source: [liquid.h:1025](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1025) · [liquid.h:1077](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1077)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b0f654a821973ae2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Window function](https://en.wikipedia.org/wiki/Window_function) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: windowcf_debug_print](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1077)

- [`audio\dsp\windowcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L33696)

  Destroy window object, freeing all internally memory

  **Call shape [`windowcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L33696):**

  ```lm2
  audio\dsp\liquid_dsp\windowcf_destroy(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [window.proto.c:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fwindow.proto.c&lang=en#line-129)

  Source: [liquid.h:1019](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1019) · [liquid.h:1077](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1077)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f5c9844e148632a8).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Window function](https://en.wikipedia.org/wiki/Window_function) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: windowcf_destroy](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1077)

- [`audio\dsp\windowcf_index`](../../docs/core_catalog/bindings/audio.lm2#L28111)

  Index single element in buffer at a particular index This retrieves the \(i^{th}\) sample in the window, storing the output value in _v. This is equivalent to first invoking read() and then indexing on the resulting pointer; however the result is obtained much faster. Therefore setting the index to 0 returns the oldest value in the window.

  **Call shape [`windowcf_index`](../../docs/core_catalog/bindings/audio.lm2#L28111):**

  ```lm2
  audio\dsp\liquid_dsp\windowcf_index(input__q input__i input__v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [window.proto.c:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fwindow.proto.c&lang=en#line-203)

  Source: [liquid.h:1042](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1042) · [liquid.h:1077](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1077)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_107158e809a9f75b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Window function](https://en.wikipedia.org/wiki/Window_function) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: windowcf_index](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1077)

- [`audio\dsp\windowcf_print`](../../docs/core_catalog/bindings/audio.lm2#L33702)

  Print window object to stdout

  **Call shape [`windowcf_print`](../../docs/core_catalog/bindings/audio.lm2#L33702):**

  ```lm2
  audio\dsp\liquid_dsp\windowcf_print(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [window.proto.c:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fwindow.proto.c&lang=en#line-140)

  Source: [liquid.h:1022](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1022) · [liquid.h:1077](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1077)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_59cb0ce8ea06dd1b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Window function](https://en.wikipedia.org/wiki/Window_function) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: windowcf_print](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1077)

- [`audio\dsp\windowcf_push`](../../docs/core_catalog/bindings/audio.lm2#L28046)

  Shifts a single sample into the right side of the window, pushing the oldest (left-most) sample out of the end. Unlike stacks, the window object has no equivalent "pop" method, as values are retained in memory until they are overwritten.

  **Call shape [`windowcf_push`](../../docs/core_catalog/bindings/audio.lm2#L28046):**

  ```lm2
  audio\dsp\liquid_dsp\windowcf_push(input__q input__v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [window.proto.c:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fwindow.proto.c&lang=en#line-219)

  Source: [liquid.h:1056](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1056) · [liquid.h:1077](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1077)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e6f3374e4880e8eb).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Window function](https://en.wikipedia.org/wiki/Window_function) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: windowcf_push](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1077)

- [`audio\dsp\windowcf_read`](../../docs/core_catalog/bindings/audio.lm2#L28078)

  Read the contents of the window by returning a pointer to the aligned internal memory array. This method guarantees that the elements are linearized. This method should only be used for reading; writing values to the buffer has unspecified results. Note that the returned pointer is only valid until another operation is performed on the window buffer object

  **Call shape [`windowcf_read`](../../docs/core_catalog/bindings/audio.lm2#L28078):**

  ```lm2
  audio\dsp\liquid_dsp\windowcf_read(input__q input__v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [window.proto.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fwindow.proto.c&lang=en#line-192)

  Source: [liquid.h:1031](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1031) · [liquid.h:1077](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1077)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_fd69544e334406be).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Window function](https://en.wikipedia.org/wiki/Window_function) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: windowcf_read](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1077)

- [`audio\dsp\windowcf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L28094)

  Recreate window buffer object with new length. This extends an existing window's size, similar to the standard C library's realloc() to n samples. If the size of the new window is larger than the old one, the newest values are retained at the beginning of the buffer and the oldest values are truncated. If the size of the new window is smaller than the old one, the oldest values are truncated.

  **Call shape [`windowcf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L28094):**

  ```lm2
  audio\dsp\liquid_dsp\windowcf_recreate(input__q input__n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [window.proto.c:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fwindow.proto.c&lang=en#line-77)

  Source: [liquid.h:1005](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1005) · [liquid.h:1077](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1077)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_fe0d37441b360750).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Window function](https://en.wikipedia.org/wiki/Window_function) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: windowcf_recreate](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1077)

- [`audio\dsp\windowcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L33708)

  Reset window object (initialize to zeros)

  **Call shape [`windowcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L33708):**

  ```lm2
  audio\dsp\liquid_dsp\windowcf_reset(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [window.proto.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fwindow.proto.c&lang=en#line-179)

  Source: [liquid.h:1028](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1028) · [liquid.h:1077](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1077)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_eb6c9513d35cef7a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Window function](https://en.wikipedia.org/wiki/Window_function) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: windowcf_reset](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1077)

- [`audio\dsp\windowcf_write`](../../docs/core_catalog/bindings/audio.lm2#L28062)

  Write array of elements onto window buffer Effectively, this is equivalent to pushing each sample one at a time, but executes much faster.

  **Call shape [`windowcf_write`](../../docs/core_catalog/bindings/audio.lm2#L28062):**

  ```lm2
  audio\dsp\liquid_dsp\windowcf_write(input__q input__v input__n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [window.proto.c:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fwindow.proto.c&lang=en#line-240)

  Source: [liquid.h:1065](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1065) · [liquid.h:1077](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1077)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b7e1592a8081c4ce).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Window function](https://en.wikipedia.org/wiki/Window_function) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: windowcf_write](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1077)

- [`audio\dsp\windowf_copy`](../../docs/core_catalog/bindings/audio.lm2#L33729)

  Copy object including all internal objects and state

  **Call shape [`windowf_copy`](../../docs/core_catalog/bindings/audio.lm2#L33729):**

  ```lm2
  audio\dsp\liquid_dsp\windowf_copy(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [window.proto.c:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fwindow.proto.c&lang=en#line-111)

  Source: [liquid.h:1016](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1016) · [liquid.h:1076](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1076)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f7307e5747981c38).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Window function](https://en.wikipedia.org/wiki/Window_function) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: windowf_copy](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1076)

- [`audio\dsp\windowf_create`](../../docs/core_catalog/bindings/audio.lm2#L33120)

  Create window buffer object of a fixed length. Samples may be pushed into the buffer which retains the most recent \(n\) samples.

  **Call shape [`windowf_create`](../../docs/core_catalog/bindings/audio.lm2#L33120):**

  ```lm2
  audio\dsp\liquid_dsp\windowf_create(input__n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [window.proto.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fwindow.proto.c&lang=en#line-45)

  Source: [liquid.h:1000](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1000) · [liquid.h:1076](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1076)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2c253cdcfb146c30).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Window function](https://en.wikipedia.org/wiki/Window_function) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: windowf_create](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1076)

- [`audio\dsp\windowf_debug_print`](../../docs/core_catalog/bindings/audio.lm2#L33739)

  Print window object to stdout (with extra information)

  **Call shape [`windowf_debug_print`](../../docs/core_catalog/bindings/audio.lm2#L33739):**

  ```lm2
  audio\dsp\liquid_dsp\windowf_debug_print(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [window.proto.c:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fwindow.proto.c&lang=en#line-155)

  Source: [liquid.h:1025](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1025) · [liquid.h:1076](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1076)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ada47e1d15eec0a1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Window function](https://en.wikipedia.org/wiki/Window_function) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: windowf_debug_print](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1076)

- [`audio\dsp\windowf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L33745)

  Destroy window object, freeing all internally memory

  **Call shape [`windowf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L33745):**

  ```lm2
  audio\dsp\liquid_dsp\windowf_destroy(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [window.proto.c:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fwindow.proto.c&lang=en#line-129)

  Source: [liquid.h:1019](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1019) · [liquid.h:1076](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1076)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6390e58f362d99a1).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Window function](https://en.wikipedia.org/wiki/Window_function) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: windowf_destroy](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1076)

- [`audio\dsp\windowf_index`](../../docs/core_catalog/bindings/audio.lm2#L28191)

  Index single element in buffer at a particular index This retrieves the \(i^{th}\) sample in the window, storing the output value in _v. This is equivalent to first invoking read() and then indexing on the resulting pointer; however the result is obtained much faster. Therefore setting the index to 0 returns the oldest value in the window.

  **Call shape [`windowf_index`](../../docs/core_catalog/bindings/audio.lm2#L28191):**

  ```lm2
  audio\dsp\liquid_dsp\windowf_index(input__q input__i input__v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [window.proto.c:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fwindow.proto.c&lang=en#line-203)

  Source: [liquid.h:1042](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1042) · [liquid.h:1076](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1076)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_493792db2ce4af84).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Window function](https://en.wikipedia.org/wiki/Window_function) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: windowf_index](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1076)

- [`audio\dsp\windowf_print`](../../docs/core_catalog/bindings/audio.lm2#L33751)

  Print window object to stdout

  **Call shape [`windowf_print`](../../docs/core_catalog/bindings/audio.lm2#L33751):**

  ```lm2
  audio\dsp\liquid_dsp\windowf_print(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [window.proto.c:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fwindow.proto.c&lang=en#line-140)

  Source: [liquid.h:1022](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1022) · [liquid.h:1076](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1076)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a55d5aa1f273a090).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Window function](https://en.wikipedia.org/wiki/Window_function) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: windowf_print](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1076)

- [`audio\dsp\windowf_push`](../../docs/core_catalog/bindings/audio.lm2#L28126)

  Shifts a single sample into the right side of the window, pushing the oldest (left-most) sample out of the end. Unlike stacks, the window object has no equivalent "pop" method, as values are retained in memory until they are overwritten.

  **Call shape [`windowf_push`](../../docs/core_catalog/bindings/audio.lm2#L28126):**

  ```lm2
  audio\dsp\liquid_dsp\windowf_push(input__q input__v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [window.proto.c:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fwindow.proto.c&lang=en#line-219)

  Source: [liquid.h:1056](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1056) · [liquid.h:1076](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1076)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_34b07a4ff4ddc440).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Window function](https://en.wikipedia.org/wiki/Window_function) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: windowf_push](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1076)

- [`audio\dsp\windowf_read`](../../docs/core_catalog/bindings/audio.lm2#L28158)

  Read the contents of the window by returning a pointer to the aligned internal memory array. This method guarantees that the elements are linearized. This method should only be used for reading; writing values to the buffer has unspecified results. Note that the returned pointer is only valid until another operation is performed on the window buffer object

  **Call shape [`windowf_read`](../../docs/core_catalog/bindings/audio.lm2#L28158):**

  ```lm2
  audio\dsp\liquid_dsp\windowf_read(input__q input__v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [window.proto.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fwindow.proto.c&lang=en#line-192)

  Source: [liquid.h:1031](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1031) · [liquid.h:1076](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1076)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_132c602f7695bac3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Window function](https://en.wikipedia.org/wiki/Window_function) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: windowf_read](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1076)

- [`audio\dsp\windowf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L28174)

  Recreate window buffer object with new length. This extends an existing window's size, similar to the standard C library's realloc() to n samples. If the size of the new window is larger than the old one, the newest values are retained at the beginning of the buffer and the oldest values are truncated. If the size of the new window is smaller than the old one, the oldest values are truncated.

  **Call shape [`windowf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L28174):**

  ```lm2
  audio\dsp\liquid_dsp\windowf_recreate(input__q input__n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [window.proto.c:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fwindow.proto.c&lang=en#line-77)

  Source: [liquid.h:1005](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1005) · [liquid.h:1076](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1076)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_aeac64505bcaefac).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Window function](https://en.wikipedia.org/wiki/Window_function) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: windowf_recreate](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1076)

- [`audio\dsp\windowf_reset`](../../docs/core_catalog/bindings/audio.lm2#L33757)

  Reset window object (initialize to zeros)

  **Call shape [`windowf_reset`](../../docs/core_catalog/bindings/audio.lm2#L33757):**

  ```lm2
  audio\dsp\liquid_dsp\windowf_reset(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [window.proto.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fwindow.proto.c&lang=en#line-179)

  Source: [liquid.h:1028](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1028) · [liquid.h:1076](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1076)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_94b8a8c999e12f17).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Window function](https://en.wikipedia.org/wiki/Window_function) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: windowf_reset](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1076)

- [`audio\dsp\windowf_write`](../../docs/core_catalog/bindings/audio.lm2#L28142)

  Write array of elements onto window buffer Effectively, this is equivalent to pushing each sample one at a time, but executes much faster.

  **Call shape [`windowf_write`](../../docs/core_catalog/bindings/audio.lm2#L28142):**

  ```lm2
  audio\dsp\liquid_dsp\windowf_write(input__q input__v input__n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [window.proto.c:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fbuffer%2Fsrc%2Fwindow.proto.c&lang=en#line-240)

  Source: [liquid.h:1065](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1065) · [liquid.h:1076](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1076)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e8898e9e6d7be45d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Window function](https://en.wikipedia.org/wiki/Window_function) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: windowf_write](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1076)

<a id="purpose-quantization"></a>
## Quantization and sample conversion

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_ctype`, `_num_bits` | Compander type and bits per quantized sample. |
| `_x`, `_s` | In `execute_adc`, `_x` is the input sample and `_s` the output code; `execute_dac` reverses their roles. |
| `_data`, `_audio`, `_audio_sample`, `_bit` | Data/audio sample or bit for the selected quantized-signal conversion. |

- [`audio\dsp\cvsd_create`](../../docs/core_catalog/bindings/audio.lm2#L25902)

  Create cvsd object for encoding/decoding audio signal NOTE: _alpha must be in [0,1]

  **Call shape [`cvsd_create`](../../docs/core_catalog/bindings/audio.lm2#L25902):**

  ```lm2
  audio\dsp\liquid_dsp\cvsd_create(input__num_bits input__zeta input__alpha)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cvsd.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Faudio%2Fsrc%2Fcvsd.c&lang=en#line-59)

  Source: [cvsd.c:54](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/audio/src/cvsd.c#L54) · [liquid.h:846](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L846)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b44d065e87b4a16e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: cvsd_create](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L851)

- [`audio\dsp\cvsd_decode`](../../docs/core_catalog/bindings/audio.lm2#L11938)

  Decode a single sample from input bit, returning the output sample value

  **Call shape [`cvsd_decode`](../../docs/core_catalog/bindings/audio.lm2#L11938):**

  ```lm2
  audio\dsp\liquid_dsp\cvsd_decode(input__q input__bit)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cvsd.c:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Faudio%2Fsrc%2Fcvsd.c&lang=en#line-164)

  Source: [cvsd.c:163](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/audio/src/cvsd.c#L163) · [liquid.h:864](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L864)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a785fd842ae5a578).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: cvsd_decode](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L865)

- [`audio\dsp\cvsd_decode8`](../../docs/core_catalog/bindings/audio.lm2#L11953)

  Decode eight samples at a time

  **Call shape [`cvsd_decode8`](../../docs/core_catalog/bindings/audio.lm2#L11953):**

  ```lm2
  audio\dsp\liquid_dsp\cvsd_decode8(input__q input__data input__audio)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cvsd.c:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Faudio%2Fsrc%2Fcvsd.c&lang=en#line-218)

  Source: [cvsd.c:217](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/audio/src/cvsd.c#L217) · [liquid.h:875](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L875)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_64b630ffb16e784b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: cvsd_decode8](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L879)

- [`audio\dsp\cvsd_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6075)

  Destroy cvsd object, freeing all internal memory

  **Call shape [`cvsd_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6075):**

  ```lm2
  audio\dsp\liquid_dsp\cvsd_destroy(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cvsd.c:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Faudio%2Fsrc%2Fcvsd.c&lang=en#line-99)

  Source: [cvsd.c:98](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/audio/src/cvsd.c#L98) · [liquid.h:855](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L855)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4b0c728c7b968a08).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: cvsd_destroy](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L856)

- [`audio\dsp\cvsd_encode`](../../docs/core_catalog/bindings/audio.lm2#L11910)

  Encode a single sample, returning a single bit for encoding

  **Call shape [`cvsd_encode`](../../docs/core_catalog/bindings/audio.lm2#L11910):**

  ```lm2
  audio\dsp\liquid_dsp\cvsd_encode(input__q input__audio_sample)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cvsd.c:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Faudio%2Fsrc%2Fcvsd.c&lang=en#line-124)

  Source: [cvsd.c:123](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/audio/src/cvsd.c#L123) · [liquid.h:861](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L861)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_aff1a61fdb8195de).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: cvsd_encode](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L862)

- [`audio\dsp\cvsd_encode8`](../../docs/core_catalog/bindings/audio.lm2#L11925)

  Encode eight samples at a time

  **Call shape [`cvsd_encode8`](../../docs/core_catalog/bindings/audio.lm2#L11925):**

  ```lm2
  audio\dsp\liquid_dsp\cvsd_encode8(input__q input__audio input__data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cvsd.c:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Faudio%2Fsrc%2Fcvsd.c&lang=en#line-201)

  Source: [cvsd.c:200](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/audio/src/cvsd.c#L200) · [liquid.h:867](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L867)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ae2e097d106efa5f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: cvsd_encode8](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L871)

- [`audio\dsp\cvsd_print`](../../docs/core_catalog/bindings/audio.lm2#L6081)

  Print cvsd object parameters to stdout

  **Call shape [`cvsd_print`](../../docs/core_catalog/bindings/audio.lm2#L6081):**

  ```lm2
  audio\dsp\liquid_dsp\cvsd_print(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cvsd.c:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Faudio%2Fsrc%2Fcvsd.c&lang=en#line-113)

  Source: [cvsd.c:112](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/audio/src/cvsd.c#L112) · [liquid.h:858](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L858)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5138e99ac123546b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: cvsd_print](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L859)

- [`audio\dsp\quantize_adc`](../../docs/core_catalog/bindings/audio.lm2#L15196)

  float compress_alaw(float _x, float _a); float expand_alaw(float _x, float _a);

  **Call shape [`quantize_adc`](../../docs/core_catalog/bindings/audio.lm2#L15196):**

  ```lm2
  audio\dsp\liquid_dsp\quantize_adc(input__x input__num_bits)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [quantizer.inline.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fquantization%2Fsrc%2Fquantizer.inline.c&lang=en#line-38)

  Source: [quantizer.inline.c:36](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/quantization/src/quantizer.inline.c#L36) · [liquid.h:10411](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10411)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_792b1eb71ed21003).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: quantize_adc](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10415)

- [`audio\dsp\quantize_dac`](../../docs/core_catalog/bindings/audio.lm2#L33366)

  **Call shape [`quantize_dac`](../../docs/core_catalog/bindings/audio.lm2#L33366):**

  ```lm2
  audio\dsp\liquid_dsp\quantize_dac(input__s input__num_bits)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [quantizer.inline.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fquantization%2Fsrc%2Fquantizer.inline.c&lang=en#line-68)

  Source: [liquid.h:10416](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10416)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_78a28ca27cfd2593).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: quantize_dac](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10416)

- [`audio\dsp\quantizercf_create`](../../docs/core_catalog/bindings/audio.lm2#L17455)

  Create quantizer object given compander type, input range, and the number of bits to represent the output

  **Call shape [`quantizercf_create`](../../docs/core_catalog/bindings/audio.lm2#L17455):**

  ```lm2
  audio\dsp\liquid_dsp\quantizercf_create(input__ctype input__range input__num_bits)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [quantizer.proto.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fquantization%2Fsrc%2Fquantizer.proto.c&lang=en#line-40)

  Source: [liquid.h:10438](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10438) · [liquid.h:10473](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10473)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f2bb665c353985e5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: quantizercf_create](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10473)

- [`audio\dsp\quantizercf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L30242)

  Destroy object, freeing all internally-allocated memory.

  **Call shape [`quantizercf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L30242):**

  ```lm2
  audio\dsp\liquid_dsp\quantizercf_destroy(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [quantizer.proto.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fquantization%2Fsrc%2Fquantizer.proto.c&lang=en#line-59)

  Source: [liquid.h:10447](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10447) · [liquid.h:10473](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10473)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ad196a9c5e68be53).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: quantizercf_destroy](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10473)

- [`audio\dsp\quantizercf_execute_adc`](../../docs/core_catalog/bindings/audio.lm2#L19418)

  Execute quantizer as analog-to-digital converter, accepting input sample and returning digitized output bits

  **Call shape [`quantizercf_execute_adc`](../../docs/core_catalog/bindings/audio.lm2#L19418):**

  ```lm2
  audio\dsp\liquid_dsp\quantizercf_execute_adc(input__q input__x input__s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [quantizer.proto.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fquantization%2Fsrc%2Fquantizer.proto.c&lang=en#line-82)

  Source: [liquid.h:10454](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10454) · [liquid.h:10473](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10473)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d8e4c27b4efff8e5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: quantizercf_execute_adc](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10473)

- [`audio\dsp\quantizercf_execute_dac`](../../docs/core_catalog/bindings/audio.lm2#L19434)

  Execute quantizer as digital-to-analog converter, accepting input bits and returning representation of original input sample

  **Call shape [`quantizercf_execute_dac`](../../docs/core_catalog/bindings/audio.lm2#L19434):**

  ```lm2
  audio\dsp\liquid_dsp\quantizercf_execute_dac(input__q input__s input__x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [quantizer.proto.c:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fquantization%2Fsrc%2Fquantizer.proto.c&lang=en#line-93)

  Source: [liquid.h:10463](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10463) · [liquid.h:10473](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10473)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_40b04d00627a0058).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: quantizercf_execute_dac](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10473)

- [`audio\dsp\quantizercf_print`](../../docs/core_catalog/bindings/audio.lm2#L30248)

  Print object properties to stdout, including compander type and number of bits per sample

  **Call shape [`quantizercf_print`](../../docs/core_catalog/bindings/audio.lm2#L30248):**

  ```lm2
  audio\dsp\liquid_dsp\quantizercf_print(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [quantizer.proto.c:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fquantization%2Fsrc%2Fquantizer.proto.c&lang=en#line-66)

  Source: [liquid.h:10450](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10450) · [liquid.h:10473](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10473)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2cf6c0486f243a75).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: quantizercf_print](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10473)

- [`audio\dsp\quantizerf_create`](../../docs/core_catalog/bindings/audio.lm2#L17469)

  Create quantizer object given compander type, input range, and the number of bits to represent the output

  **Call shape [`quantizerf_create`](../../docs/core_catalog/bindings/audio.lm2#L17469):**

  ```lm2
  audio\dsp\liquid_dsp\quantizerf_create(input__ctype input__range input__num_bits)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [quantizer.proto.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fquantization%2Fsrc%2Fquantizer.proto.c&lang=en#line-40)

  Source: [liquid.h:10438](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10438) · [liquid.h:10472](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10472)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a7c180848f4fb88d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: quantizerf_create](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10472)

- [`audio\dsp\quantizerf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L30269)

  Destroy object, freeing all internally-allocated memory.

  **Call shape [`quantizerf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L30269):**

  ```lm2
  audio\dsp\liquid_dsp\quantizerf_destroy(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [quantizer.proto.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fquantization%2Fsrc%2Fquantizer.proto.c&lang=en#line-59)

  Source: [liquid.h:10447](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10447) · [liquid.h:10472](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10472)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_dab0ec4179bf2509).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: quantizerf_destroy](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10472)

- [`audio\dsp\quantizerf_execute_adc`](../../docs/core_catalog/bindings/audio.lm2#L19449)

  Execute quantizer as analog-to-digital converter, accepting input sample and returning digitized output bits

  **Call shape [`quantizerf_execute_adc`](../../docs/core_catalog/bindings/audio.lm2#L19449):**

  ```lm2
  audio\dsp\liquid_dsp\quantizerf_execute_adc(input__q input__x input__s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [quantizer.proto.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fquantization%2Fsrc%2Fquantizer.proto.c&lang=en#line-82)

  Source: [liquid.h:10454](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10454) · [liquid.h:10472](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10472)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4ca7d321d948976e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: quantizerf_execute_adc](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10472)

- [`audio\dsp\quantizerf_execute_dac`](../../docs/core_catalog/bindings/audio.lm2#L19465)

  Execute quantizer as digital-to-analog converter, accepting input bits and returning representation of original input sample

  **Call shape [`quantizerf_execute_dac`](../../docs/core_catalog/bindings/audio.lm2#L19465):**

  ```lm2
  audio\dsp\liquid_dsp\quantizerf_execute_dac(input__q input__s input__x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [quantizer.proto.c:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fquantization%2Fsrc%2Fquantizer.proto.c&lang=en#line-93)

  Source: [liquid.h:10463](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10463) · [liquid.h:10472](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10472)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b9df16c71d21087d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: quantizerf_execute_dac](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10472)

- [`audio\dsp\quantizerf_print`](../../docs/core_catalog/bindings/audio.lm2#L30275)

  Print object properties to stdout, including compander type and number of bits per sample

  **Call shape [`quantizerf_print`](../../docs/core_catalog/bindings/audio.lm2#L30275):**

  ```lm2
  audio\dsp\liquid_dsp\quantizerf_print(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [quantizer.proto.c:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fquantization%2Fsrc%2Fquantizer.proto.c&lang=en#line-66)

  Source: [liquid.h:10450](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10450) · [liquid.h:10472](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10472)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_aa0bcb9aaef519e5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: quantizerf_print](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10472)

<a id="purpose-utilities"></a>
## Options, memory and diagnostics

| Arguments | Meaning and use |
| --- | --- |
| `_q`, `_orig` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_str`, `_type`, `_impl` | Text name used to select an operation type or implementation. |
| `_size`, `_alignment`, `_p` | Allocation byte size, alignment and pointer being freed. |
| `_code`, `_file`, `_line`, `_format`, `varargs` | Diagnostic code, source location and message format/arguments. |

- [`audio\dsp\liquid_aligned_alloc`](../../docs/core_catalog/bindings/audio.lm2#L31135)

  portable aligned memory allocation

  **Call shape [`liquid_aligned_alloc`](../../docs/core_catalog/bindings/audio.lm2#L31135):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_aligned_alloc(input__alignment input__size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [memory.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fmemory.c&lang=en#line-43)

  Source: [memory.c:40](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/utility/src/memory.c#L40) · [liquid.h:10740](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10740)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_29fd1e2eec982197).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: liquid_aligned_alloc](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10743)

- [`audio\dsp\liquid_aligned_free`](../../docs/core_catalog/bindings/audio.lm2#L30286)

  portable aligned free

  **Call shape [`liquid_aligned_free`](../../docs/core_catalog/bindings/audio.lm2#L30286):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_aligned_free(input__p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [memory.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fmemory.c&lang=en#line-56)

  Source: [memory.c:55](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/utility/src/memory.c#L55) · [liquid.h:10745](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10745)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_04aa5d8e0cf8611b).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: liquid_aligned_free](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10746)

- [`audio\dsp\liquid_build_info_print`](../../docs/core_catalog/bindings/audio.lm2#L29144)

  print build information

  **Call shape [`liquid_build_info_print`](../../docs/core_catalog/bindings/audio.lm2#L29144):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_build_info_print()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [libliquid.c:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Flibliquid.c&lang=en#line-99)

  Source: [liquid.h:181](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L181) · [liquid.h:182](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L182)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f548c4c9e6f2b416).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: liquid_build_info_print](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L182)

- [`audio\dsp\liquid_error_config_fl`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e8936449879d684b)

  report error specifically for invalid object configuration

  **Call form `liquid_error_config_fl`:** variadic arguments require a finite typed specialization

  **C implementation:** [error.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Ferror.c&lang=en#line-68)

  Source: [liquid.h:229](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L229) · [liquid.h:230](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L230)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e8936449879d684b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: liquid_error_config_fl](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L230)

- [`audio\dsp\liquid_error_fl`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ffe894e6a5086b0d)

  report error

  **Call form `liquid_error_fl`:** variadic arguments require a finite typed specialization

  **C implementation:** [error.c:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Ferror.c&lang=en#line-41)

  Source: [liquid.h:226](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L226) · [liquid.h:227](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L227)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ffe894e6a5086b0d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: liquid_error_fl](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L227)

- [`audio\dsp\liquid_error_info`](../../docs/core_catalog/bindings/audio.lm2#L10375)

  get error string given code

  **Call shape [`liquid_error_info`](../../docs/core_catalog/bindings/audio.lm2#L10375):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_error_info(input__code)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [error.c:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Ferror.c&lang=en#line-111)

  Source: [error.c:110](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/core/src/error.c#L110) · [liquid.h:304](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L304)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5176a04e68d7e141).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: liquid_error_info](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L304)

- [`audio\dsp\liquid_get_cpuinfo`](../../docs/core_catalog/bindings/audio.lm2#L10344)

  check which instruction extensions are supported on this system

  **Call shape [`liquid_get_cpuinfo`](../../docs/core_catalog/bindings/audio.lm2#L10344):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_get_cpuinfo(input__cpu)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [runtime.c:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Fruntime.c&lang=en#line-173)

  Source: [runtime.c:172](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/core/src/runtime.c#L172) · [liquid.h:126](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L126)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e6fd8e4f83909686).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: liquid_get_cpuinfo](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L127)

- [`audio\dsp\liquid_getopt_str2crc`](../../docs/core_catalog/bindings/audio.lm2#L5790)

  returns crc_scheme based on input string

  **Call shape [`liquid_getopt_str2crc`](../../docs/core_catalog/bindings/audio.lm2#L5790):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_getopt_str2crc(input__str)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [crc.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Fcrc.c&lang=en#line-82)

  Source: [liquid.h:1714](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1714) · [liquid.h:1715](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1715)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_06f6879c86d27293).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: liquid_getopt_str2crc](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1715)

- [`audio\dsp\liquid_getopt_str2fec`](../../docs/core_catalog/bindings/audio.lm2#L5800)

  returns fec_scheme based on input string

  **Call shape [`liquid_getopt_str2fec`](../../docs/core_catalog/bindings/audio.lm2#L5800):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_getopt_str2fec(input__str)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fec.c:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Ffec.c&lang=en#line-96)

  Source: [liquid.h:1805](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1805) · [liquid.h:1806](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1806)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_374a0fbe4225cd5f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Error correction code](https://en.wikipedia.org/wiki/Error_correction_code) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: liquid_getopt_str2fec](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1806)

- [`audio\dsp\liquid_getopt_str2firfilt`](../../docs/core_catalog/bindings/audio.lm2#L5810)

  returns filter type based on input string

  **Call shape [`liquid_getopt_str2firfilt`](../../docs/core_catalog/bindings/audio.lm2#L5810):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_getopt_str2firfilt(input__str)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [firdes.c:719](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdes.c&lang=en#line-719)

  Source: [firdes.c:718](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/filter/src/firdes.c#L718) · [liquid.h:2624](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2624)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_93ff9a21a6c7f69b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: liquid_getopt_str2firfilt](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2625)

- [`audio\dsp\liquid_getopt_str2mod`](../../docs/core_catalog/bindings/audio.lm2#L5830)

  returns modulation_scheme based on input string

  **Call shape [`liquid_getopt_str2mod`](../../docs/core_catalog/bindings/audio.lm2#L5830):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_getopt_str2mod(input__str)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [modem_utilities.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fmodem_utilities.c&lang=en#line-109)

  Source: [liquid.h:8804](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8804) · [liquid.h:8805](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8805)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2e0ffe68b567a356).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: liquid_getopt_str2mod](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8805)

- [`audio\dsp\liquid_getopt_str2window`](../../docs/core_catalog/bindings/audio.lm2#L5820)

  returns window type based on input string

  **Call shape [`liquid_getopt_str2window`](../../docs/core_catalog/bindings/audio.lm2#L5820):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_getopt_str2window(input__str)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [windows.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fwindows.c&lang=en#line-85)

  Source: [windows.c:84](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/math/src/windows.c#L84) · [liquid.h:7892](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7892)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ab01adc107849e19).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Window function](https://en.wikipedia.org/wiki/Window_function) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: liquid_getopt_str2window](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7893)

- [`audio\dsp\liquid_keywords_subset`](../../docs/core_catalog/bindings/audio.lm2#L5780)

  determine if all requested keywords are present in the existing keywords returns true if every non-empty keyword in _requested also appears in _existing as an exact, comma-delimited token match; an empty _requested is considered a subset of any _existing (returns true)

  **Call shape [`liquid_keywords_subset`](../../docs/core_catalog/bindings/audio.lm2#L5780):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_keywords_subset(input__existing input__requested)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [utility.c:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Futility.c&lang=en#line-81)

  Source: [utility.c:75](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/utility/src/utility.c#L75) · [liquid.h:11008](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L11008)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_144760aa3d4c9f93).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: liquid_keywords_subset](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L11014)

- [`audio\dsp\liquid_libversion`](../../docs/core_catalog/bindings/audio.lm2#L29090)

  **Call shape [`liquid_libversion`](../../docs/core_catalog/bindings/audio.lm2#L29090):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_libversion()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [libliquid.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Flibliquid.c&lang=en#line-37)

  Source: [liquid.h:86](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L86)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9fc631ae4c8fdf35).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: liquid_libversion](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L86)

- [`audio\dsp\liquid_libversion_number`](../../docs/core_catalog/bindings/audio.lm2#L29157)

  **Call shape [`liquid_libversion_number`](../../docs/core_catalog/bindings/audio.lm2#L29157):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_libversion_number()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [libliquid.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Flibliquid.c&lang=en#line-42)

  Source: [liquid.h:87](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L87)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_39a0f53f6dcd0327).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: liquid_libversion_number](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L87)

- [`audio\dsp\liquid_malloc_copy`](../../docs/core_catalog/bindings/audio.lm2#L19556)

  MODULE : utility

  **Call shape [`liquid_malloc_copy`](../../docs/core_catalog/bindings/audio.lm2#L19556):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_malloc_copy(input__orig input__num input__size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [memory.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fmemory.c&lang=en#line-31)

  Source: [memory.c:27](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/utility/src/memory.c#L27) · [liquid.h:10730](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10730)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_920efc106c646f53).

  **Further reading:** [DevDocs: malloc (related C operation)](https://devdocs.io/c/memory/malloc) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: liquid_malloc_copy](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10738)

- [`audio\dsp\liquid_print_bitstring`](../../docs/core_catalog/bindings/audio.lm2#L33454)

  Print string of bits to stdout

  **Call shape [`liquid_print_bitstring`](../../docs/core_catalog/bindings/audio.lm2#L33454):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_print_bitstring(input__x input__n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [byte_utilities.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fbyte_utilities.c&lang=en#line-151)

  Source: [byte_utilities.c:150](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/utility/src/byte_utilities.c#L150) · [liquid.h:10981](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10981)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2d8fc3344c86ae3e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: liquid_print_bitstring](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10982)

- [`audio\dsp\liquid_print_crc_schemes`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_97f9520b3698b835)

  Print compact list of existing and available CRC schemes

  **Call form `liquid_print_crc_schemes`:** C99 f() does not establish the argument contract

  **C implementation:** [crc.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Fcrc.c&lang=en#line-59)

  Source: [liquid.h:1711](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1711) · [liquid.h:1712](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1712)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_97f9520b3698b835).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: liquid_print_crc_schemes](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1712)

- [`audio\dsp\liquid_print_fec_schemes`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b43fe4f35a5fc51d)

  Print compact list of existing and available FEC schemes

  **Call form `liquid_print_fec_schemes`:** C99 f() does not establish the argument contract

  **C implementation:** [fec.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffec%2Fsrc%2Ffec.c&lang=en#line-68)

  Source: [liquid.h:1802](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1802) · [liquid.h:1803](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1803)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b43fe4f35a5fc51d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Error correction code](https://en.wikipedia.org/wiki/Error_correction_code) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: liquid_print_fec_schemes](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1803)

- [`audio\dsp\liquid_print_modulation_schemes`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b9fbf0659f08df5b)

  Print compact list of existing and available modulation schemes

  **Call form `liquid_print_modulation_schemes`:** C99 f() does not establish the argument contract

  **C implementation:** [modem_utilities.c:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fmodem_utilities.c&lang=en#line-122)

  Source: [liquid.h:8801](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8801) · [liquid.h:8802](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8802)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b9fbf0659f08df5b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: liquid_print_modulation_schemes](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8802)

- [`audio\dsp\liquid_print_windows`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_03b36de7089a5633)

  Print compact list of existing and available windowing functions

  **Call form `liquid_print_windows`:** C99 f() does not establish the argument contract

  **C implementation:** [windows.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fwindows.c&lang=en#line-61)

  Source: [liquid.h:7889](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7889) · [liquid.h:7890](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7890)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_03b36de7089a5633).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Window function](https://en.wikipedia.org/wiki/Window_function) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: liquid_print_windows](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7890)

- [`audio\dsp\liquid_runtime_detect`](../../docs/core_catalog/bindings/audio.lm2#L30441)

  detect best runtime hardware acceleration mode to NULL for generic build-time version. For example, the CPU might support AVX2, but the algorithm might not have an implementation for AVX2 in which case liquid_runtime_detect() would return the next best option.

  **Call shape [`liquid_runtime_detect`](../../docs/core_catalog/bindings/audio.lm2#L30441):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_runtime_detect(input__impl)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [runtime.c:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Fruntime.c&lang=en#line-221)

  Source: [runtime.c:220](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/core/src/runtime.c#L220) · [liquid.h:217](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L217)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f0e9746d1f39795c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: liquid_runtime_detect](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L223)

- [`audio\dsp\liquid_runtime_supported`](../../docs/core_catalog/bindings/audio.lm2#L10618)

  check which instruction extensions are supported on this system

  **Call shape [`liquid_runtime_supported`](../../docs/core_catalog/bindings/audio.lm2#L10618):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_runtime_supported(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [runtime.c:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Fruntime.c&lang=en#line-209)

  Source: [runtime.c:208](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/core/src/runtime.c#L208) · [liquid.h:141](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L141)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_7e358a2814e932dc).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: liquid_runtime_supported](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L142)

- [`audio\dsp\liquid_tic`](../../docs/core_catalog/bindings/audio.lm2#L29166)

  compact: create and start timer

  **Call shape [`liquid_tic`](../../docs/core_catalog/bindings/audio.lm2#L29166):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_tic()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [timer.c:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Ftimer.c&lang=en#line-118)

  Source: [liquid.h:615](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L615) · [liquid.h:616](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L616)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_fb045e148ee9af88).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: liquid_tic](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L616)

- [`audio\dsp\liquid_timer_create`](../../docs/core_catalog/bindings/audio.lm2#L10266)

  create and start timer

  **Call shape [`liquid_timer_create`](../../docs/core_catalog/bindings/audio.lm2#L10266):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_timer_create(input__type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [timer.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Ftimer.c&lang=en#line-45)

  Source: [timer.c:44](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/core/src/timer.c#L44) · [liquid.h:602](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L602)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9ac6bae01b813280).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: liquid_timer_create](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L603)

- [`audio\dsp\liquid_timer_destroy`](../../docs/core_catalog/bindings/audio.lm2#L10655)

  destroy timer

  **Call shape [`liquid_timer_destroy`](../../docs/core_catalog/bindings/audio.lm2#L10655):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_timer_destroy(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [timer.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Ftimer.c&lang=en#line-68)

  Source: [timer.c:67](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/core/src/timer.c#L67) · [liquid.h:605](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L605)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2b14c62558156b08).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: liquid_timer_destroy](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L606)

- [`audio\dsp\liquid_timer_tic`](../../docs/core_catalog/bindings/audio.lm2#L10661)

  reset timer

  **Call shape [`liquid_timer_tic`](../../docs/core_catalog/bindings/audio.lm2#L10661):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_timer_tic(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [timer.c:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Ftimer.c&lang=en#line-75)

  Source: [timer.c:74](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/core/src/timer.c#L74) · [liquid.h:608](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L608)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_efa312288cbc95f5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: liquid_timer_tic](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L609)

- [`audio\dsp\liquid_timer_toc`](../../docs/core_catalog/bindings/audio.lm2#L10639)

  retrieve runtime in seconds since last tic

  **Call shape [`liquid_timer_toc`](../../docs/core_catalog/bindings/audio.lm2#L10639):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_timer_toc(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [timer.c:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Ftimer.c&lang=en#line-89)

  Source: [timer.c:88](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/core/src/timer.c#L88) · [liquid.h:611](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L611)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e9ba38850d22c294).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: liquid_timer_toc](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L612)

- [`audio\dsp\liquid_toc`](../../docs/core_catalog/bindings/audio.lm2#L10645)

  compact: destroy timer and retrieve runtime in seconds

  **Call shape [`liquid_toc`](../../docs/core_catalog/bindings/audio.lm2#L10645):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_toc(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [timer.c:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Ftimer.c&lang=en#line-124)

  Source: [timer.c:123](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/core/src/timer.c#L123) · [liquid.h:618](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L618)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1c6b3882aa7736e0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: liquid_toc](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L619)

<a id="example-capi_39a0f53f6dcd0327"></a>
### Example: `audio\dsp\liquid_libversion_number`

Read the pinned runtime version number encoded as major<<16 | minor<<8 | patch.

```lm2
Examples:
    usage:
        return: int
        run:
            return: audio\dsp\liquid_libversion_number()
```

With these initialized values, the call in CODE is:

```lm2
C99Help_acoustic_liquid_dsp\Examples\usage\run()
```

The check expects the native result: `67587`.

[LMX example](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lm2#L41) · [LMX test](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lm2#L53)

Test execution status: `NOT_RUN`.
