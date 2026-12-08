# Synchronization and channel estimation

Synchronization and channel estimation — the liquid-dsp library.

[All operator groups](../operators.en.md) · [Signal processing](audio-dsp.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `audio\dsp`.

Synchronization recovers symbol timing, frequency and phase from a received stream. Detectors locate a known sequence, equalizers compensate for a channel, and tracking objects update estimates as samples arrive.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| liquid-dsp | [Help](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lm2) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L4616) | Streaming filters, modulation, resampling and signal-processing primitives. |

<a id="purpose-synchronization"></a>
## Synchronization and channel estimation

Recover timing and phase parameters and estimate or equalize the channel.


<a id="family-dsp-detector"></a>
### Sequence detection and synchronization

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_v`, `_s`, `_s_len` | Reference sequence to detect and its length. |
| `_x`, `_n`, `_buf_len` | Input signal and input-sample count. |
| `_threshold`, `_dphi_max` | Detection threshold and frequency-offset search bound in radians per sample. |
| `_dphi_hat`, `_tau_hat`, `_rxy`, `_g` | Estimated frequency/timing offset, correlation and amplitude. |
| `_ftype`, `_k`, `_m`, `_beta` | Prototype type; for pulse-shaping filters, `_k` is samples per symbol, `_m` delay in symbols, `_beta` roll-off, and `_dt`/`_mu` a fractional-sample offset. |
| `_callback`, `_context` | Detection callback and user data. |

- [`audio\dsp\bpresync_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L22460)

  Create pre-demod synchronizer from external sequence

  **Call shape [`bpresync_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L22460):**

  ```lm2
  audio\dsp\liquid_dsp\bpresync_cccf_create(input__v input__n input__dphi_max input__m)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bpresync.proto.c:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fbpresync.proto.c&lang=en#line-65)

  Source: [liquid.h:6954](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L6954) · [liquid.h:6994](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L6994)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b72b9486b19f72b7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: bpresync_cccf_create](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L6994)

- [`audio\dsp\bpresync_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5277)

  Destroy pre-demod synchronizer, freeing all internal memory

  **Call shape [`bpresync_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5277):**

  ```lm2
  audio\dsp\liquid_dsp\bpresync_cccf_destroy(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bpresync.proto.c:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fbpresync.proto.c&lang=en#line-120)

  Source: [liquid.h:6964](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L6964) · [liquid.h:6994](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L6994)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2630c8336d6e79b8).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: bpresync_cccf_destroy](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L6994)

- [`audio\dsp\bpresync_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L11401)

  Correlate original sequence with internal input buffer

  **Call shape [`bpresync_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L11401):**

  ```lm2
  audio\dsp\liquid_dsp\bpresync_cccf_execute(input__q input__rxy input__dphi_hat)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bpresync.proto.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fbpresync.proto.c&lang=en#line-179)

  Source: [liquid.h:6979](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L6979) · [liquid.h:6994](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L6994)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3859d2e19d7e1a17).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: bpresync_cccf_execute](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L6994)

- [`audio\dsp\bpresync_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L5283)

  Print pre-demod synchronizer internal state

  **Call shape [`bpresync_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L5283):**

  ```lm2
  audio\dsp\liquid_dsp\bpresync_cccf_print(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bpresync.proto.c:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fbpresync.proto.c&lang=en#line-147)

  Source: [liquid.h:6967](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L6967) · [liquid.h:6994](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L6994)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5e83cd36f765b2c5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: bpresync_cccf_print](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L6994)

- [`audio\dsp\bpresync_cccf_push`](../../docs/core_catalog/bindings/audio.lm2#L11386)

  Push input sample into pre-demod synchronizer

  **Call shape [`bpresync_cccf_push`](../../docs/core_catalog/bindings/audio.lm2#L11386):**

  ```lm2
  audio\dsp\liquid_dsp\bpresync_cccf_push(input__q input__x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bpresync.proto.c:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fbpresync.proto.c&lang=en#line-166)

  Source: [liquid.h:6973](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L6973) · [liquid.h:6994](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L6994)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_507a345f6a4d9f57).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: bpresync_cccf_push](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L6994)

- [`audio\dsp\bpresync_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L5289)

  Reset pre-demod synchronizer internal state

  **Call shape [`bpresync_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L5289):**

  ```lm2
  audio\dsp\liquid_dsp\bpresync_cccf_reset(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bpresync.proto.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fbpresync.proto.c&lang=en#line-153)

  Source: [liquid.h:6970](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L6970) · [liquid.h:6994](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L6994)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_06828fabe3bb92ed).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: bpresync_cccf_reset](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L6994)

- [`audio\dsp\bsync_cccf_correlate`](../../docs/core_catalog/bindings/audio.lm2#L11470)

  Correlate input signal against internal sequence

  **Call shape [`bsync_cccf_correlate`](../../docs/core_catalog/bindings/audio.lm2#L11470):**

  ```lm2
  audio\dsp\liquid_dsp\bsync_cccf_correlate(input__q input__x input__y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bsync.proto.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fbsync.proto.c&lang=en#line-152)

  Source: [liquid.h:6914](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L6914) · [liquid.h:6932](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L6932)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b973f5655fb7f6db).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: bsync_cccf_correlate](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L6932)

- [`audio\dsp\bsync_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L26798)

  Create bsync object given an input correlation sequence

  **Call shape [`bsync_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L26798):**

  ```lm2
  audio\dsp\liquid_dsp\bsync_cccf_create(input__n input__v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bsync.proto.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fbsync.proto.c&lang=en#line-49)

  Source: [liquid.h:6894](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L6894) · [liquid.h:6932](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L6932)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6018f0e4133a1474).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: bsync_cccf_create](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L6932)

- [`audio\dsp\bsync_cccf_create_msequence`](../../docs/core_catalog/bindings/audio.lm2#L32576)

  Create binary synchronizer from m-sequence

  **Call shape [`bsync_cccf_create_msequence`](../../docs/core_catalog/bindings/audio.lm2#L32576):**

  ```lm2
  audio\dsp\liquid_dsp\bsync_cccf_create_msequence(input__g input__k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bsync.proto.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fbsync.proto.c&lang=en#line-76)

  Source: [liquid.h:6900](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L6900) · [liquid.h:6932](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L6932)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e5a10e9af5f4b717).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: bsync_cccf_create_msequence](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L6932)

- [`audio\dsp\bsync_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5425)

  Destroy binary synchronizer object, freeing all internal memory

  **Call shape [`bsync_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5425):**

  ```lm2
  audio\dsp\liquid_dsp\bsync_cccf_destroy(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bsync.proto.c:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fbsync.proto.c&lang=en#line-131)

  Source: [liquid.h:6906](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L6906) · [liquid.h:6932](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L6932)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_57945e8805010aef).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: bsync_cccf_destroy](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L6932)

- [`audio\dsp\bsync_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L5431)

  Print object internals to stdout

  **Call shape [`bsync_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L5431):**

  ```lm2
  audio\dsp\liquid_dsp\bsync_cccf_print(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bsync.proto.c:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fbsync.proto.c&lang=en#line-146)

  Source: [liquid.h:6910](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L6910) · [liquid.h:6932](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L6932)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_cb3d60da35f2dd92).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: bsync_cccf_print](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L6932)

- [`audio\dsp\bsync_crcf_correlate`](../../docs/core_catalog/bindings/audio.lm2#L11485)

  Correlate input signal against internal sequence

  **Call shape [`bsync_crcf_correlate`](../../docs/core_catalog/bindings/audio.lm2#L11485):**

  ```lm2
  audio\dsp\liquid_dsp\bsync_crcf_correlate(input__q input__x input__y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bsync.proto.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fbsync.proto.c&lang=en#line-152)

  Source: [liquid.h:6914](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L6914) · [liquid.h:6927](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L6927)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0ff6be8c1fb60d54).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: bsync_crcf_correlate](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L6927)

- [`audio\dsp\bsync_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L26517)

  Create bsync object given an input correlation sequence

  **Call shape [`bsync_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L26517):**

  ```lm2
  audio\dsp\liquid_dsp\bsync_crcf_create(input__n input__v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bsync.proto.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fbsync.proto.c&lang=en#line-49)

  Source: [liquid.h:6894](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L6894) · [liquid.h:6927](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L6927)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f3e07d049b77da36).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: bsync_crcf_create](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L6927)

- [`audio\dsp\bsync_crcf_create_msequence`](../../docs/core_catalog/bindings/audio.lm2#L32588)

  Create binary synchronizer from m-sequence

  **Call shape [`bsync_crcf_create_msequence`](../../docs/core_catalog/bindings/audio.lm2#L32588):**

  ```lm2
  audio\dsp\liquid_dsp\bsync_crcf_create_msequence(input__g input__k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bsync.proto.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fbsync.proto.c&lang=en#line-76)

  Source: [liquid.h:6900](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L6900) · [liquid.h:6927](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L6927)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_203d5a5b8ed5d3e8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: bsync_crcf_create_msequence](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L6927)

- [`audio\dsp\bsync_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5452)

  Destroy binary synchronizer object, freeing all internal memory

  **Call shape [`bsync_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5452):**

  ```lm2
  audio\dsp\liquid_dsp\bsync_crcf_destroy(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bsync.proto.c:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fbsync.proto.c&lang=en#line-131)

  Source: [liquid.h:6906](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L6906) · [liquid.h:6927](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L6927)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_8c415cc41eecaa37).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: bsync_crcf_destroy](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L6927)

- [`audio\dsp\bsync_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L5458)

  Print object internals to stdout

  **Call shape [`bsync_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L5458):**

  ```lm2
  audio\dsp\liquid_dsp\bsync_crcf_print(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bsync.proto.c:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fbsync.proto.c&lang=en#line-146)

  Source: [liquid.h:6910](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L6910) · [liquid.h:6927](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L6927)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9f303c5d0a1db0d3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: bsync_crcf_print](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L6927)

- [`audio\dsp\bsync_rrrf_correlate`](../../docs/core_catalog/bindings/audio.lm2#L11500)

  Correlate input signal against internal sequence

  **Call shape [`bsync_rrrf_correlate`](../../docs/core_catalog/bindings/audio.lm2#L11500):**

  ```lm2
  audio\dsp\liquid_dsp\bsync_rrrf_correlate(input__q input__x input__y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bsync.proto.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fbsync.proto.c&lang=en#line-152)

  Source: [liquid.h:6914](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L6914) · [liquid.h:6922](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L6922)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c2cc6ec4d3306b5c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: bsync_rrrf_correlate](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L6922)

- [`audio\dsp\bsync_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L26529)

  Create bsync object given an input correlation sequence

  **Call shape [`bsync_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L26529):**

  ```lm2
  audio\dsp\liquid_dsp\bsync_rrrf_create(input__n input__v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bsync.proto.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fbsync.proto.c&lang=en#line-49)

  Source: [liquid.h:6894](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L6894) · [liquid.h:6922](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L6922)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_39063e5ff6a5396b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: bsync_rrrf_create](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L6922)

- [`audio\dsp\bsync_rrrf_create_msequence`](../../docs/core_catalog/bindings/audio.lm2#L32600)

  Create binary synchronizer from m-sequence

  **Call shape [`bsync_rrrf_create_msequence`](../../docs/core_catalog/bindings/audio.lm2#L32600):**

  ```lm2
  audio\dsp\liquid_dsp\bsync_rrrf_create_msequence(input__g input__k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bsync.proto.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fbsync.proto.c&lang=en#line-76)

  Source: [liquid.h:6900](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L6900) · [liquid.h:6922](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L6922)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_902389296fac4691).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: bsync_rrrf_create_msequence](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L6922)

- [`audio\dsp\bsync_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5479)

  Destroy binary synchronizer object, freeing all internal memory

  **Call shape [`bsync_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5479):**

  ```lm2
  audio\dsp\liquid_dsp\bsync_rrrf_destroy(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bsync.proto.c:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fbsync.proto.c&lang=en#line-131)

  Source: [liquid.h:6906](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L6906) · [liquid.h:6922](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L6922)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_7f4c93fb0309ade5).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: bsync_rrrf_destroy](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L6922)

- [`audio\dsp\bsync_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L5485)

  Print object internals to stdout

  **Call shape [`bsync_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L5485):**

  ```lm2
  audio\dsp\liquid_dsp\bsync_rrrf_print(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bsync.proto.c:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fbsync.proto.c&lang=en#line-146)

  Source: [liquid.h:6910](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L6910) · [liquid.h:6922](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L6922)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_64f09c3a744d57f7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: bsync_rrrf_print](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L6922)

- [`audio\dsp\detector_cccf_correlate`](../../docs/core_catalog/bindings/audio.lm2#L12028)

  Run sample through pre-demod detector's correlator. Returns '1' if signal was detected, '0' otherwise

  **Call shape [`detector_cccf_correlate`](../../docs/core_catalog/bindings/audio.lm2#L12028):**

  ```lm2
  audio\dsp\liquid_dsp\detector_cccf_correlate(input__q input__x input__tau_hat input__dphi_hat input__gamma_hat)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [detector_cccf.c:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fdetector_cccf.c&lang=en#line-245)

  Source: [liquid.h:7300](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7300) · [liquid.h:7307](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7307)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_8213f8410808fa26).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: detector_cccf_correlate](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7307)

- [`audio\dsp\detector_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L22426)

  create pre-demod detector

  **Call shape [`detector_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L22426):**

  ```lm2
  audio\dsp\liquid_dsp\detector_cccf_create(input__s input__n input__threshold input__dphi_max)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [detector_cccf.c:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fdetector_cccf.c&lang=en#line-108)

  Source: [liquid.h:7281](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7281) · [liquid.h:7286](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7286)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_321948f21bfcb401).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: detector_cccf_create](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7286)

- [`audio\dsp\detector_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6170)

  destroy pre-demod detector object

  **Call shape [`detector_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6170):**

  ```lm2
  audio\dsp\liquid_dsp\detector_cccf_destroy(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [detector_cccf.c:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fdetector_cccf.c&lang=en#line-178)

  Source: [liquid.h:7291](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7291) · [liquid.h:7292](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7292)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f8d9721db756dff7).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: detector_cccf_destroy](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7292)

- [`audio\dsp\detector_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L6176)

  print pre-demod detector internal state

  **Call shape [`detector_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L6176):**

  ```lm2
  audio\dsp\liquid_dsp\detector_cccf_print(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [detector_cccf.c:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fdetector_cccf.c&lang=en#line-209)

  Source: [liquid.h:7294](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7294) · [liquid.h:7295](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7295)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9336e38f2b43437c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: detector_cccf_print](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7295)

- [`audio\dsp\detector_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L6182)

  reset pre-demod detector internal state

  **Call shape [`detector_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L6182):**

  ```lm2
  audio\dsp\liquid_dsp\detector_cccf_reset(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [detector_cccf.c:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fdetector_cccf.c&lang=en#line-219)

  Source: [liquid.h:7297](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7297) · [liquid.h:7298](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7298)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a3f7f96e32232d7d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: detector_cccf_reset](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7298)

- [`audio\dsp\presync_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L22476)

  Create pre-demod synchronizer from external sequence

  **Call shape [`presync_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L22476):**

  ```lm2
  audio\dsp\liquid_dsp\presync_cccf_create(input__v input__n input__dphi_max input__m)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [presync.proto.c:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fpresync.proto.c&lang=en#line-65)

  Source: [liquid.h:6954](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L6954) · [liquid.h:6988](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L6988)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c5e5a9705bd2a591).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: presync_cccf_create](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L6988)

- [`audio\dsp\presync_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L29590)

  Destroy pre-demod synchronizer, freeing all internal memory

  **Call shape [`presync_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L29590):**

  ```lm2
  audio\dsp\liquid_dsp\presync_cccf_destroy(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [presync.proto.c:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fpresync.proto.c&lang=en#line-122)

  Source: [liquid.h:6964](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L6964) · [liquid.h:6988](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L6988)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_49d1e75577c95638).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: presync_cccf_destroy](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L6988)

- [`audio\dsp\presync_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L19013)

  Correlate original sequence with internal input buffer

  **Call shape [`presync_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L19013):**

  ```lm2
  audio\dsp\liquid_dsp\presync_cccf_execute(input__q input__rxy input__dphi_hat)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [presync.proto.c:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fpresync.proto.c&lang=en#line-178)

  Source: [liquid.h:6979](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L6979) · [liquid.h:6988](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L6988)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_575feaef4283d497).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: presync_cccf_execute](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L6988)

- [`audio\dsp\presync_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L29596)

  Print pre-demod synchronizer internal state

  **Call shape [`presync_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L29596):**

  ```lm2
  audio\dsp\liquid_dsp\presync_cccf_print(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [presync.proto.c:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fpresync.proto.c&lang=en#line-149)

  Source: [liquid.h:6967](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L6967) · [liquid.h:6988](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L6988)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c871d0aa43433448).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: presync_cccf_print](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L6988)

- [`audio\dsp\presync_cccf_push`](../../docs/core_catalog/bindings/audio.lm2#L18998)

  Push input sample into pre-demod synchronizer

  **Call shape [`presync_cccf_push`](../../docs/core_catalog/bindings/audio.lm2#L18998):**

  ```lm2
  audio\dsp\liquid_dsp\presync_cccf_push(input__q input__x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [presync.proto.c:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fpresync.proto.c&lang=en#line-165)

  Source: [liquid.h:6973](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L6973) · [liquid.h:6988](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L6988)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0286fb99bbe588c9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: presync_cccf_push](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L6988)

- [`audio\dsp\presync_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L29602)

  Reset pre-demod synchronizer internal state

  **Call shape [`presync_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L29602):**

  ```lm2
  audio\dsp\liquid_dsp\presync_cccf_reset(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [presync.proto.c:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fpresync.proto.c&lang=en#line-155)

  Source: [liquid.h:6970](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L6970) · [liquid.h:6988](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L6988)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5cec560319d9be8a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: presync_cccf_reset](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L6988)

- [`audio\dsp\qdetector_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L29624)

  Copy object including all internal objects and state

  **Call shape [`qdetector_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L29624):**

  ```lm2
  audio\dsp\liquid_dsp\qdetector_cccf_copy(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qdetector.proto.c:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdetector.proto.c&lang=en#line-267)

  Source: [liquid.h:7065](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7065) · [liquid.h:7132](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7132)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_329cff5881e56f92).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: qdetector_cccf_copy](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7132)

- [`audio\dsp\qdetector_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L22322)

  Create detector with generic sequence

  **Call shape [`qdetector_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L22322):**

  ```lm2
  audio\dsp\liquid_dsp\qdetector_cccf_create(input__s input__s_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qdetector.proto.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdetector.proto.c&lang=en#line-83)

  Source: [liquid.h:7013](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7013) · [liquid.h:7132](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7132)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c52f92d2ade75c8c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: qdetector_cccf_create](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7132)

- [`audio\dsp\qdetector_cccf_create_linear`](../../docs/core_catalog/bindings/audio.lm2#L22497)

  Create detector from sequence of symbols using internal linear interpolator

  **Call shape [`qdetector_cccf_create_linear`](../../docs/core_catalog/bindings/audio.lm2#L22497):**

  ```lm2
  audio\dsp\liquid_dsp\qdetector_cccf_create_linear(input__sequence input__sequence_len input__ftype input__k input__m input__beta)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qdetector.proto.c:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdetector.proto.c&lang=en#line-142)

  Source: [liquid.h:7019](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7019) · [liquid.h:7132](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7132)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_89c9c8e5079ef4dd).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: qdetector_cccf_create_linear](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7132)

- [`audio\dsp\qdetector_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L29699)

  Destroy synchronizer object and free all internal memory

  **Call shape [`qdetector_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L29699):**

  ```lm2
  audio\dsp\liquid_dsp\qdetector_cccf_destroy(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qdetector.proto.c:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdetector.proto.c&lang=en#line-306)

  Source: [liquid.h:7068](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7068) · [liquid.h:7132](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7132)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_fa0e7262efc165e3).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: qdetector_cccf_destroy](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7132)

- [`audio\dsp\qdetector_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L19068)

  run detector, looking for sequence; return pointer to aligned, buffered samples

  **Call shape [`qdetector_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L19068):**

  ```lm2
  audio\dsp\liquid_dsp\qdetector_cccf_execute(input__q input__x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qdetector.proto.c:352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdetector.proto.c&lang=en#line-352)

  Source: [liquid.h:7077](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7077) · [liquid.h:7132](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7132)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0a1d56b57e8d92ea).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: qdetector_cccf_execute](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7132)

- [`audio\dsp\qdetector_cccf_get_buf_len`](../../docs/core_catalog/bindings/audio.lm2#L29724)

  Get length of output buffer once detection occurs

  **Call shape [`qdetector_cccf_get_buf_len`](../../docs/core_catalog/bindings/audio.lm2#L29724):**

  ```lm2
  audio\dsp\liquid_dsp\qdetector_cccf_get_buf_len(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qdetector.proto.c:449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdetector.proto.c&lang=en#line-449)

  Source: [liquid.h:7114](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7114) · [liquid.h:7132](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7132)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b4ab626edf6462b6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: qdetector_cccf_get_buf_len](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7132)

- [`audio\dsp\qdetector_cccf_get_dphi`](../../docs/core_catalog/bindings/audio.lm2#L29646)

  Get carrier frequency offset estimate of detected frame

  **Call shape [`qdetector_cccf_get_dphi`](../../docs/core_catalog/bindings/audio.lm2#L29646):**

  ```lm2
  audio\dsp\liquid_dsp\qdetector_cccf_get_dphi(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qdetector.proto.c:473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdetector.proto.c&lang=en#line-473)

  Source: [liquid.h:7126](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7126) · [liquid.h:7132](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7132)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_448c06d7a5d0cd4e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: qdetector_cccf_get_dphi](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7132)

- [`audio\dsp\qdetector_cccf_get_gamma`](../../docs/core_catalog/bindings/audio.lm2#L29653)

  Get channel gain of detected frame

  **Call shape [`qdetector_cccf_get_gamma`](../../docs/core_catalog/bindings/audio.lm2#L29653):**

  ```lm2
  audio\dsp\liquid_dsp\qdetector_cccf_get_gamma(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qdetector.proto.c:467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdetector.proto.c&lang=en#line-467)

  Source: [liquid.h:7123](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7123) · [liquid.h:7132](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7132)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a0caef7aab2e14ba).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: qdetector_cccf_get_gamma](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7132)

- [`audio\dsp\qdetector_cccf_get_phi`](../../docs/core_catalog/bindings/audio.lm2#L29660)

  Get carrier phase offset estimate of detected frame

  **Call shape [`qdetector_cccf_get_phi`](../../docs/core_catalog/bindings/audio.lm2#L29660):**

  ```lm2
  audio\dsp\liquid_dsp\qdetector_cccf_get_phi(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qdetector.proto.c:479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdetector.proto.c&lang=en#line-479)

  Source: [liquid.h:7129](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7129) · [liquid.h:7132](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7132)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_36519120f26b0abe).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: qdetector_cccf_get_phi](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7132)

- [`audio\dsp\qdetector_cccf_get_range`](../../docs/core_catalog/bindings/audio.lm2#L29667)

  Get carrier offset search range

  **Call shape [`qdetector_cccf_get_range`](../../docs/core_catalog/bindings/audio.lm2#L29667):**

  ```lm2
  audio\dsp\liquid_dsp\qdetector_cccf_get_range(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qdetector.proto.c:398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdetector.proto.c&lang=en#line-398)

  Source: [liquid.h:7089](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7089) · [liquid.h:7132](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7132)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2b13fe197638a4a4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: qdetector_cccf_get_range](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7132)

- [`audio\dsp\qdetector_cccf_get_rxy`](../../docs/core_catalog/bindings/audio.lm2#L29674)

  Get correlator output of detected frame

  **Call shape [`qdetector_cccf_get_rxy`](../../docs/core_catalog/bindings/audio.lm2#L29674):**

  ```lm2
  audio\dsp\liquid_dsp\qdetector_cccf_get_rxy(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qdetector.proto.c:455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdetector.proto.c&lang=en#line-455)

  Source: [liquid.h:7117](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7117) · [liquid.h:7132](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7132)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_023a6cec69512fa3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: qdetector_cccf_get_rxy](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7132)

- [`audio\dsp\qdetector_cccf_get_seq_len`](../../docs/core_catalog/bindings/audio.lm2#L29731)

  Get length of original sequence

  **Call shape [`qdetector_cccf_get_seq_len`](../../docs/core_catalog/bindings/audio.lm2#L29731):**

  ```lm2
  audio\dsp\liquid_dsp\qdetector_cccf_get_seq_len(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qdetector.proto.c:437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdetector.proto.c&lang=en#line-437)

  Source: [liquid.h:7108](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7108) · [liquid.h:7132](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7132)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_562efd4a9c1ab5e0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: qdetector_cccf_get_seq_len](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7132)

- [`audio\dsp\qdetector_cccf_get_sequence`](../../docs/core_catalog/bindings/audio.lm2#L29635)

  Get pointer to original sequence

  **Call shape [`qdetector_cccf_get_sequence`](../../docs/core_catalog/bindings/audio.lm2#L29635):**

  ```lm2
  audio\dsp\liquid_dsp\qdetector_cccf_get_sequence(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qdetector.proto.c:443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdetector.proto.c&lang=en#line-443)

  Source: [liquid.h:7111](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7111) · [liquid.h:7132](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7132)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9e4d98a10d35cbfc).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: qdetector_cccf_get_sequence](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7132)

- [`audio\dsp\qdetector_cccf_get_tau`](../../docs/core_catalog/bindings/audio.lm2#L29681)

  Get fractional timing offset estimate of detected frame

  **Call shape [`qdetector_cccf_get_tau`](../../docs/core_catalog/bindings/audio.lm2#L29681):**

  ```lm2
  audio\dsp\liquid_dsp\qdetector_cccf_get_tau(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qdetector.proto.c:461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdetector.proto.c&lang=en#line-461)

  Source: [liquid.h:7120](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7120) · [liquid.h:7132](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7132)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_66aab2f14ba3ca9e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: qdetector_cccf_get_tau](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7132)

- [`audio\dsp\qdetector_cccf_get_threshold`](../../docs/core_catalog/bindings/audio.lm2#L29688)

  get detection threshold

  **Call shape [`qdetector_cccf_get_threshold`](../../docs/core_catalog/bindings/audio.lm2#L29688):**

  ```lm2
  audio\dsp\liquid_dsp\qdetector_cccf_get_threshold(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qdetector.proto.c:380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdetector.proto.c&lang=en#line-380)

  Source: [liquid.h:7081](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7081) · [liquid.h:7132](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7132)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0d16cccacdcb137a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: qdetector_cccf_get_threshold](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7132)

- [`audio\dsp\qdetector_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L29706)

  Print synchronizer object information to stdout

  **Call shape [`qdetector_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L29706):**

  ```lm2
  audio\dsp\liquid_dsp\qdetector_cccf_print(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qdetector.proto.c:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdetector.proto.c&lang=en#line-325)

  Source: [liquid.h:7074](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7074) · [liquid.h:7132](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7132)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_82601babd4ec3e42).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: qdetector_cccf_print](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7132)

- [`audio\dsp\qdetector_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L29713)

  Reset synchronizer object's internal buffer

  **Call shape [`qdetector_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L29713):**

  ```lm2
  audio\dsp\liquid_dsp\qdetector_cccf_reset(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qdetector.proto.c:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdetector.proto.c&lang=en#line-338)

  Source: [liquid.h:7071](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7071) · [liquid.h:7132](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7132)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_30421fd1015e7ddf).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: qdetector_cccf_reset](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7132)

- [`audio\dsp\qdetector_cccf_set_range`](../../docs/core_catalog/bindings/audio.lm2#L19028)

  Set carrier offset search range; note that the larger this value is, the more clock cycles execute() will require. This value is actually a percentage of the input sample rate: fmax = 2 * pi * _dphi_max/Fs relative to sample rate [radians/sample]

  **Call shape [`qdetector_cccf_set_range`](../../docs/core_catalog/bindings/audio.lm2#L19028):**

  ```lm2
  audio\dsp\liquid_dsp\qdetector_cccf_set_range(input__q input__dphi_max)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qdetector.proto.c:404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdetector.proto.c&lang=en#line-404)

  Source: [liquid.h:7092](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7092) · [liquid.h:7132](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7132)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c5eb626418125c19).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: qdetector_cccf_set_range](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7132)

- [`audio\dsp\qdetector_cccf_set_range_index`](../../docs/core_catalog/bindings/audio.lm2#L19054)

  Set carrier offset search range based on the FFT offset index 0 <= _index_max < sequence_len

  **Call shape [`qdetector_cccf_set_range_index`](../../docs/core_catalog/bindings/audio.lm2#L19054):**

  ```lm2
  audio\dsp\liquid_dsp\qdetector_cccf_set_range_index(input__q input__index_max)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qdetector.proto.c:419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdetector.proto.c&lang=en#line-419)

  Source: [liquid.h:7101](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7101) · [liquid.h:7132](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7132)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_8ce278c1bb49bb45).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: qdetector_cccf_set_range_index](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7132)

- [`audio\dsp\qdetector_cccf_set_threshold`](../../docs/core_catalog/bindings/audio.lm2#L19041)

  Set detection threshold (should be between 0 and 1, good starting point is 0.5)

  **Call shape [`qdetector_cccf_set_threshold`](../../docs/core_catalog/bindings/audio.lm2#L19041):**

  ```lm2
  audio\dsp\liquid_dsp\qdetector_cccf_set_threshold(input__q input__threshold)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qdetector.proto.c:386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdetector.proto.c&lang=en#line-386)

  Source: [liquid.h:7084](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7084) · [liquid.h:7132](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7132)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_144cdf83e0b23ef0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: qdetector_cccf_set_threshold](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7132)

- [`audio\dsp\qdsync_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L29753)

  Copy object recursively including all internal objects and state

  **Call shape [`qdsync_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L29753):**

  ```lm2
  audio\dsp\liquid_dsp\qdsync_cccf_copy(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qdsync.proto.c:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdsync.proto.c&lang=en#line-158)

  Source: [liquid.h:7201](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7201) · [liquid.h:7270](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7270)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e55ed936a38cd1e7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: qdsync_cccf_copy](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7270)

- [`audio\dsp\qdsync_cccf_create_linear`](../../docs/core_catalog/bindings/audio.lm2#L22522)

  create detector with generic sequence

  **Call shape [`qdsync_cccf_create_linear`](../../docs/core_catalog/bindings/audio.lm2#L22522):**

  ```lm2
  audio\dsp\liquid_dsp\qdsync_cccf_create_linear(input__s input__s_len input__ftype input__k input__m input__beta input__callback input__context)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qdsync.proto.c:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdsync.proto.c&lang=en#line-116)

  Source: [liquid.h:7159](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7159) · [liquid.h:7270](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7270)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_570dad119e72ff93).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: qdsync_cccf_create_linear](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7270)

- [`audio\dsp\qdsync_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L29828)

  Destroy synchronizer object and free all internal memory

  **Call shape [`qdsync_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L29828):**

  ```lm2
  audio\dsp\liquid_dsp\qdsync_cccf_destroy(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qdsync.proto.c:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdsync.proto.c&lang=en#line-184)

  Source: [liquid.h:7204](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7204) · [liquid.h:7270](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7270)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f472d0f98c4874b9).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: qdsync_cccf_destroy](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7270)

- [`audio\dsp\qdsync_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L19139)

  execute block of samples

  **Call shape [`qdsync_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L19139):**

  ```lm2
  audio\dsp\liquid_dsp\qdsync_cccf_execute(input__q input__buf input__buf_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qdsync.proto.c:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdsync.proto.c&lang=en#line-303)

  Source: [liquid.h:7241](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7241) · [liquid.h:7270](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7270)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_67afc407811c1721).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: qdsync_cccf_execute](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7270)

- [`audio\dsp\qdsync_cccf_get_dphi`](../../docs/core_catalog/bindings/audio.lm2#L29775)

  Get synchronizer frequency offset estimate after frame was detected

  **Call shape [`qdsync_cccf_get_dphi`](../../docs/core_catalog/bindings/audio.lm2#L29775):**

  ```lm2
  audio\dsp\liquid_dsp\qdsync_cccf_get_dphi(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qdsync.proto.c:361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdsync.proto.c&lang=en#line-361)

  Source: [liquid.h:7264](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7264) · [liquid.h:7270](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7270)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_75c6ffe48c7d7373).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: qdsync_cccf_get_dphi](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7270)

- [`audio\dsp\qdsync_cccf_get_gamma`](../../docs/core_catalog/bindings/audio.lm2#L29782)

  Get synchronizer channel gain after frame was detected

  **Call shape [`qdsync_cccf_get_gamma`](../../docs/core_catalog/bindings/audio.lm2#L29782):**

  ```lm2
  audio\dsp\liquid_dsp\qdsync_cccf_get_gamma(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qdsync.proto.c:355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdsync.proto.c&lang=en#line-355)

  Source: [liquid.h:7261](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7261) · [liquid.h:7270](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7270)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6cfcbb4cd6549adb).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: qdsync_cccf_get_gamma](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7270)

- [`audio\dsp\qdsync_cccf_get_phi`](../../docs/core_catalog/bindings/audio.lm2#L29789)

  Get synchronizer phase offset estimate after frame was detected

  **Call shape [`qdsync_cccf_get_phi`](../../docs/core_catalog/bindings/audio.lm2#L29789):**

  ```lm2
  audio\dsp\liquid_dsp\qdsync_cccf_get_phi(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qdsync.proto.c:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdsync.proto.c&lang=en#line-367)

  Source: [liquid.h:7267](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7267) · [liquid.h:7270](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7270)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_fb8d04912662de16).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: qdsync_cccf_get_phi](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7270)

- [`audio\dsp\qdsync_cccf_get_range`](../../docs/core_catalog/bindings/audio.lm2#L29796)

  Get carrier offset search range

  **Call shape [`qdsync_cccf_get_range`](../../docs/core_catalog/bindings/audio.lm2#L29796):**

  ```lm2
  audio\dsp\liquid_dsp\qdsync_cccf_get_range(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qdsync.proto.c:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdsync.proto.c&lang=en#line-235)

  Source: [liquid.h:7223](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7223) · [liquid.h:7270](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7270)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_70bef32bd911f750).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: qdsync_cccf_get_range](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7270)

- [`audio\dsp\qdsync_cccf_get_rxy`](../../docs/core_catalog/bindings/audio.lm2#L29803)

  Get synchronizer correlator output after frame was detected

  **Call shape [`qdsync_cccf_get_rxy`](../../docs/core_catalog/bindings/audio.lm2#L29803):**

  ```lm2
  audio\dsp\liquid_dsp\qdsync_cccf_get_rxy(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qdsync.proto.c:343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdsync.proto.c&lang=en#line-343)

  Source: [liquid.h:7255](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7255) · [liquid.h:7270](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7270)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_423bbf2bbbd4cb67).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: qdsync_cccf_get_rxy](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7270)

- [`audio\dsp\qdsync_cccf_get_seq_len`](../../docs/core_catalog/bindings/audio.lm2#L29867)

  Get length of original sequence

  **Call shape [`qdsync_cccf_get_seq_len`](../../docs/core_catalog/bindings/audio.lm2#L29867):**

  ```lm2
  audio\dsp\liquid_dsp\qdsync_cccf_get_seq_len(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qdsync.proto.c:331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdsync.proto.c&lang=en#line-331)

  Source: [liquid.h:7249](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7249) · [liquid.h:7270](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7270)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b8d7d3c32e0f6b9e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: qdsync_cccf_get_seq_len](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7270)

- [`audio\dsp\qdsync_cccf_get_sequence`](../../docs/core_catalog/bindings/audio.lm2#L29764)

  Get pointer to original sequence

  **Call shape [`qdsync_cccf_get_sequence`](../../docs/core_catalog/bindings/audio.lm2#L29764):**

  ```lm2
  audio\dsp\liquid_dsp\qdsync_cccf_get_sequence(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qdsync.proto.c:337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdsync.proto.c&lang=en#line-337)

  Source: [liquid.h:7252](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7252) · [liquid.h:7270](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7270)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b1dfbf4fbe177359).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: qdsync_cccf_get_sequence](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7270)

- [`audio\dsp\qdsync_cccf_get_tau`](../../docs/core_catalog/bindings/audio.lm2#L29810)

  Get synchronizer fractional timing offset after frame was detected

  **Call shape [`qdsync_cccf_get_tau`](../../docs/core_catalog/bindings/audio.lm2#L29810):**

  ```lm2
  audio\dsp\liquid_dsp\qdsync_cccf_get_tau(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qdsync.proto.c:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdsync.proto.c&lang=en#line-349)

  Source: [liquid.h:7258](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7258) · [liquid.h:7270](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7270)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_aa15db59a97ffce5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: qdsync_cccf_get_tau](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7270)

- [`audio\dsp\qdsync_cccf_get_threshold`](../../docs/core_catalog/bindings/audio.lm2#L29817)

  Get detection threshold

  **Call shape [`qdsync_cccf_get_threshold`](../../docs/core_catalog/bindings/audio.lm2#L29817):**

  ```lm2
  audio\dsp\liquid_dsp\qdsync_cccf_get_threshold(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qdsync.proto.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdsync.proto.c&lang=en#line-223)

  Source: [liquid.h:7216](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7216) · [liquid.h:7270](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7270)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d6bab1f3d2e9a33b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: qdsync_cccf_get_threshold](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7270)

- [`audio\dsp\qdsync_cccf_is_detected`](../../docs/core_catalog/bindings/audio.lm2#L29835)

  Return flag indicating if sequence has been detected or not

  **Call shape [`qdsync_cccf_is_detected`](../../docs/core_catalog/bindings/audio.lm2#L29835):**

  ```lm2
  audio\dsp\liquid_dsp\qdsync_cccf_is_detected(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qdsync.proto.c:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdsync.proto.c&lang=en#line-217)

  Source: [liquid.h:7213](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7213) · [liquid.h:7270](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7270)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9c2230f69cc49fde).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: qdsync_cccf_is_detected](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7270)

- [`audio\dsp\qdsync_cccf_is_open`](../../docs/core_catalog/bindings/audio.lm2#L29842)

  Return flag indicating if synchronizer actively running.

  **Call shape [`qdsync_cccf_is_open`](../../docs/core_catalog/bindings/audio.lm2#L29842):**

  ```lm2
  audio\dsp\liquid_dsp\qdsync_cccf_is_open(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qdsync.proto.c:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdsync.proto.c&lang=en#line-325)

  Source: [liquid.h:7246](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7246) · [liquid.h:7270](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7270)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f2f5a3c454e69ecb).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: qdsync_cccf_is_open](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7270)

- [`audio\dsp\qdsync_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L29849)

  Print synchronizer object information to stdout

  **Call shape [`qdsync_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L29849):**

  ```lm2
  audio\dsp\liquid_dsp\qdsync_cccf_print(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qdsync.proto.c:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdsync.proto.c&lang=en#line-209)

  Source: [liquid.h:7210](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7210) · [liquid.h:7270](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7270)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f43d6e8ff03c640d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: qdsync_cccf_print](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7270)

- [`audio\dsp\qdsync_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L29856)

  Reset synchronizer object's internal buffer

  **Call shape [`qdsync_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L29856):**

  ```lm2
  audio\dsp\liquid_dsp\qdsync_cccf_reset(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qdsync.proto.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdsync.proto.c&lang=en#line-199)

  Source: [liquid.h:7207](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7207) · [liquid.h:7270](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7270)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1201cb515c4fa5f5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: qdsync_cccf_reset](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7270)

- [`audio\dsp\qdsync_cccf_set_buf_len`](../../docs/core_catalog/bindings/audio.lm2#L19153)

  Set callback buffer size (the number of symbol provided to the callback whenever it is invoked).

  **Call shape [`qdsync_cccf_set_buf_len`](../../docs/core_catalog/bindings/audio.lm2#L19153):**

  ```lm2
  audio\dsp\liquid_dsp\qdsync_cccf_set_buf_len(input__q input__buf_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qdsync.proto.c:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdsync.proto.c&lang=en#line-262)

  Source: [liquid.h:7237](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7237) · [liquid.h:7270](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7270)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_7d0bac9a3bfbac4d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: qdsync_cccf_set_buf_len](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7270)

- [`audio\dsp\qdsync_cccf_set_callback`](../../docs/core_catalog/bindings/audio.lm2#L19109)

  Set user-defined callback method

  **Call shape [`qdsync_cccf_set_callback`](../../docs/core_catalog/bindings/audio.lm2#L19109):**

  ```lm2
  audio\dsp\liquid_dsp\qdsync_cccf_set_callback(input__q input__callback)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qdsync.proto.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdsync.proto.c&lang=en#line-247)

  Source: [liquid.h:7230](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7230) · [liquid.h:7270](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7270)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_47f6141016fd22f0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: qdsync_cccf_set_callback](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7270)

- [`audio\dsp\qdsync_cccf_set_context`](../../docs/core_catalog/bindings/audio.lm2#L19123)

  Set user-defined context value

  **Call shape [`qdsync_cccf_set_context`](../../docs/core_catalog/bindings/audio.lm2#L19123):**

  ```lm2
  audio\dsp\liquid_dsp\qdsync_cccf_set_context(input__q input__context)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qdsync.proto.c:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdsync.proto.c&lang=en#line-254)

  Source: [liquid.h:7234](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7234) · [liquid.h:7270](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7270)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3ee3940cfbad0f1b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: qdsync_cccf_set_context](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7270)

- [`audio\dsp\qdsync_cccf_set_range`](../../docs/core_catalog/bindings/audio.lm2#L19082)

  Set carrier offset search range

  **Call shape [`qdsync_cccf_set_range`](../../docs/core_catalog/bindings/audio.lm2#L19082):**

  ```lm2
  audio\dsp\liquid_dsp\qdsync_cccf_set_range(input__q input__dphi_max)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qdsync.proto.c:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdsync.proto.c&lang=en#line-241)

  Source: [liquid.h:7226](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7226) · [liquid.h:7270](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7270)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0173283a895d9822).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: qdsync_cccf_set_range](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7270)

- [`audio\dsp\qdsync_cccf_set_threshold`](../../docs/core_catalog/bindings/audio.lm2#L19095)

  Set detection threshold

  **Call shape [`qdsync_cccf_set_threshold`](../../docs/core_catalog/bindings/audio.lm2#L19095):**

  ```lm2
  audio\dsp\liquid_dsp\qdsync_cccf_set_threshold(input__q input__threshold)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qdsync.proto.c:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdsync.proto.c&lang=en#line-229)

  Source: [liquid.h:7219](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7219) · [liquid.h:7270](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7270)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_62402598f98ef6af).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: qdsync_cccf_set_threshold](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7270)

<a id="family-dsp-channel"></a>
### Channel models

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_x`, `_y`, `_n` | Input `_x` and output `_y` samples; block forms process `_n` elements. |
| `_frequency`, `_phase` | Carrier offset in radians per sample and initial phase in radians. |
| `_h`, `_h_len` | Filter coefficients and their count. |
| `_sigma`, `_fd` | Fading parameters: standard deviation and normalized Doppler frequency. |
| `_std`, `_tau` | For a time-varying multipath channel: coefficient standard deviation and normalized coherence time (0 < `_tau` < 1). |

- [`audio\dsp\channel_cccf_add_carrier_offset`](../../docs/core_catalog/bindings/audio.lm2#L11659)

  Include carrier offset impairment

  **Call shape [`channel_cccf_add_carrier_offset`](../../docs/core_catalog/bindings/audio.lm2#L11659):**

  ```lm2
  audio\dsp\liquid_dsp\channel_cccf_add_carrier_offset(input__q input__frequency input__phase)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [channel.proto.c:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fchannel%2Fsrc%2Fchannel.proto.c&lang=en#line-160)

  Source: [liquid.h:1177](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1177) · [liquid.h:1219](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1219)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f2190b78f82b0496).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: channel_cccf_add_carrier_offset](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1219)

- [`audio\dsp\channel_cccf_add_multipath`](../../docs/core_catalog/bindings/audio.lm2#L11717)

  Include multi-path channel impairment

  **Call shape [`channel_cccf_add_multipath`](../../docs/core_catalog/bindings/audio.lm2#L11717):**

  ```lm2
  audio\dsp\liquid_dsp\channel_cccf_add_multipath(input__q input__h input__h_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [channel.proto.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fchannel%2Fsrc%2Fchannel.proto.c&lang=en#line-181)

  Source: [liquid.h:1185](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1185) · [liquid.h:1219](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1219)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_988161c142581230).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: channel_cccf_add_multipath](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1219)

- [`audio\dsp\channel_cccf_add_shadowing`](../../docs/core_catalog/bindings/audio.lm2#L11687)

  Include slowly-varying shadowing impairment

  **Call shape [`channel_cccf_add_shadowing`](../../docs/core_catalog/bindings/audio.lm2#L11687):**

  ```lm2
  audio\dsp\liquid_dsp\channel_cccf_add_shadowing(input__q input__sigma input__fd)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [channel.proto.c:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fchannel%2Fsrc%2Fchannel.proto.c&lang=en#line-228)

  Source: [liquid.h:1193](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1193) · [liquid.h:1219](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1219)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9d0c29442434f9de).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: channel_cccf_add_shadowing](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1219)

- [`audio\dsp\channel_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L5672)

  Copy object including all internal objects and state

  **Call shape [`channel_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L5672):**

  ```lm2
  audio\dsp\liquid_dsp\channel_cccf_copy(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [channel.proto.c:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fchannel%2Fsrc%2Fchannel.proto.c&lang=en#line-84)

  Source: [liquid.h:1160](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1160) · [liquid.h:1219](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1219)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b886a1e9c09e3126).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: channel_cccf_copy](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1219)

- [`audio\dsp\channel_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L29082)

  Create channel object with default parameters

  **Call shape [`channel_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L29082):**

  ```lm2
  audio\dsp\liquid_dsp\channel_cccf_create()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [channel.proto.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fchannel%2Fsrc%2Fchannel.proto.c&lang=en#line-61)

  Source: [liquid.h:1157](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1157) · [liquid.h:1219](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1219)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_337005c3888af451).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: channel_cccf_create](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1219)

- [`audio\dsp\channel_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5682)

  Destroy channel object, freeing all internal memory

  **Call shape [`channel_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5682):**

  ```lm2
  audio\dsp\liquid_dsp\channel_cccf_destroy(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [channel.proto.c:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fchannel%2Fsrc%2Fchannel.proto.c&lang=en#line-110)

  Source: [liquid.h:1163](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1163) · [liquid.h:1219](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1219)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f162f45ea768aaf3).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: channel_cccf_destroy](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1219)

- [`audio\dsp\channel_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L11702)

  Apply channel impairments on single input sample

  **Call shape [`channel_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L11702):**

  ```lm2
  audio\dsp\liquid_dsp\channel_cccf_execute(input__q input__x input__y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [channel.proto.c:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fchannel%2Fsrc%2Fchannel.proto.c&lang=en#line-260)

  Source: [liquid.h:1201](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1201) · [liquid.h:1219](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1219)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_be6eaeb34ce1c5a8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: channel_cccf_execute](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1219)

- [`audio\dsp\channel_cccf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L11734)

  Apply channel impairments on block of samples

  **Call shape [`channel_cccf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L11734):**

  ```lm2
  audio\dsp\liquid_dsp\channel_cccf_execute_block(input__q input__x input__n input__y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [channel.proto.c:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fchannel%2Fsrc%2Fchannel.proto.c&lang=en#line-305)

  Source: [liquid.h:1209](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1209) · [liquid.h:1219](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1219)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_60900a55f0680b98).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: channel_cccf_execute_block](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1219)

- [`audio\dsp\channel_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L5688)

  Print channel object internals to standard output

  **Call shape [`channel_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L5688):**

  ```lm2
  audio\dsp\liquid_dsp\channel_cccf_print(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [channel.proto.c:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fchannel%2Fsrc%2Fchannel.proto.c&lang=en#line-125)

  Source: [liquid.h:1166](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1166) · [liquid.h:1219](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1219)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_62772c12fb83d4e7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: channel_cccf_print](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1219)

- [`audio\dsp\tvmpch_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L32414)

  Copy object including all internal objects and state

  **Call shape [`tvmpch_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L32414):**

  ```lm2
  audio\dsp\liquid_dsp\tvmpch_cccf_copy(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tvmpch.proto.c:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fchannel%2Fsrc%2Ftvmpch.proto.c&lang=en#line-86)

  Source: [liquid.h:1252](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1252) · [liquid.h:1294](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1294)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_89a6bcdeba4e30c0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: tvmpch_cccf_copy](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1294)

- [`audio\dsp\tvmpch_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L25888)

  Create time-varying multi-path channel emulator object, specifying the number of coefficients, the standard deviation of coefficients, and the coherence time. The larger the standard deviation, the more dramatic the frequency response of the channel. The shorter the coherent time, the faster the channel effects.

  **Call shape [`tvmpch_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L25888):**

  ```lm2
  audio\dsp\liquid_dsp\tvmpch_cccf_create(input__n input__std input__tau)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tvmpch.proto.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fchannel%2Fsrc%2Ftvmpch.proto.c&lang=en#line-49)

  Source: [liquid.h:1240](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1240) · [liquid.h:1294](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1294)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_fe871e3700e63ea0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: tvmpch_cccf_create](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1294)

- [`audio\dsp\tvmpch_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L32424)

  Destroy channel object, freeing all internal memory

  **Call shape [`tvmpch_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L32424):**

  ```lm2
  audio\dsp\liquid_dsp\tvmpch_cccf_destroy(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tvmpch.proto.c:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fchannel%2Fsrc%2Ftvmpch.proto.c&lang=en#line-107)

  Source: [liquid.h:1255](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1255) · [liquid.h:1294](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1294)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_21ec7f6af842854f).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: tvmpch_cccf_destroy](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1294)

- [`audio\dsp\tvmpch_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L25602)

  Compute output sample

  **Call shape [`tvmpch_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L25602):**

  ```lm2
  audio\dsp\liquid_dsp\tvmpch_cccf_execute(input__q input__y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tvmpch.proto.c:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fchannel%2Fsrc%2Ftvmpch.proto.c&lang=en#line-156)

  Source: [liquid.h:1270](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1270) · [liquid.h:1294](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1294)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f20e4046871cad18).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: tvmpch_cccf_execute](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1294)

- [`audio\dsp\tvmpch_cccf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L25619)

  Apply channel impairments on a block of samples

  **Call shape [`tvmpch_cccf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L25619):**

  ```lm2
  audio\dsp\liquid_dsp\tvmpch_cccf_execute_block(input__q input__x input__n input__y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tvmpch.proto.c:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fchannel%2Fsrc%2Ftvmpch.proto.c&lang=en#line-183)

  Source: [liquid.h:1284](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1284) · [liquid.h:1294](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1294)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_bccc9206e926b160).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: tvmpch_cccf_execute_block](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1294)

- [`audio\dsp\tvmpch_cccf_execute_one`](../../docs/core_catalog/bindings/audio.lm2#L25589)

  Execute filter on one sample, equivalent to push() and execute()

  **Call shape [`tvmpch_cccf_execute_one`](../../docs/core_catalog/bindings/audio.lm2#L25589):**

  ```lm2
  audio\dsp\liquid_dsp\tvmpch_cccf_execute_one(input__q input__x input__y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tvmpch.proto.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fchannel%2Fsrc%2Ftvmpch.proto.c&lang=en#line-169)

  Source: [liquid.h:1276](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1276) · [liquid.h:1294](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1294)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3f22ee6ac517a5be).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: tvmpch_cccf_execute_one](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1294)

- [`audio\dsp\tvmpch_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L32430)

  Print channel object internals to standard output

  **Call shape [`tvmpch_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L32430):**

  ```lm2
  audio\dsp\liquid_dsp\tvmpch_cccf_print(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tvmpch.proto.c:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fchannel%2Fsrc%2Ftvmpch.proto.c&lang=en#line-123)

  Source: [liquid.h:1261](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1261) · [liquid.h:1294](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1294)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b53f10b3b544bef7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: tvmpch_cccf_print](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1294)

- [`audio\dsp\tvmpch_cccf_push`](../../docs/core_catalog/bindings/audio.lm2#L25574)

  Push sample into emulator

  **Call shape [`tvmpch_cccf_push`](../../docs/core_catalog/bindings/audio.lm2#L25574):**

  ```lm2
  audio\dsp\liquid_dsp\tvmpch_cccf_push(input__q input__x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tvmpch.proto.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fchannel%2Fsrc%2Ftvmpch.proto.c&lang=en#line-139)

  Source: [liquid.h:1264](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1264) · [liquid.h:1294](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1294)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1338cf98c8e9d126).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: tvmpch_cccf_push](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1294)

- [`audio\dsp\tvmpch_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L32436)

  Reset channel object's state, clearing internal buffers

  **Call shape [`tvmpch_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L32436):**

  ```lm2
  audio\dsp\liquid_dsp\tvmpch_cccf_reset(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tvmpch.proto.c:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fchannel%2Fsrc%2Ftvmpch.proto.c&lang=en#line-116)

  Source: [liquid.h:1258](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1258) · [liquid.h:1294](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1294)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_22eaf685f3130ccd).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: tvmpch_cccf_reset](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1294)

<a id="family-dsp-equalizer"></a>
### Adaptive equalizers

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_h`, `_w`, `_n` | Equalizer coefficients and their count; training updates the state’s coefficients. |
| `_x`, `_y`, `_d`, `_d_hat` | Input, filtered output, desired training symbol and estimated symbol. |
| `_k` | Samples per symbol when processing a training sequence. |
| `_mu`, `_lambda` | LMS learning step and RLS forgetting factor. |
| `_type`, `_k`, `_m`, `_beta`, `_dt`, `_mu` | Prototype type; for pulse-shaping filters, `_k` is samples per symbol, `_m` delay in symbols, `_beta` roll-off, and `_dt`/`_mu` a fractional-sample offset. |

- [`audio\dsp\eqlms_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L6549)

  Copy object including all internal objects and state

  **Call shape [`eqlms_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L6549):**

  ```lm2
  audio\dsp\liquid_dsp\eqlms_cccf_copy(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [eqlms.proto.c:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=en#line-182)

  Source: [liquid.h:1483](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1483) · [liquid.h:1597](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1597)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f501d0f28ce7c5d2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: eqlms_cccf_copy](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1597)

- [`audio\dsp\eqlms_cccf_copy_coefficients`](../../docs/core_catalog/bindings/audio.lm2#L12477)

  Copy internal coefficients to external buffer

  **Call shape [`eqlms_cccf_copy_coefficients`](../../docs/core_catalog/bindings/audio.lm2#L12477):**

  ```lm2
  audio\dsp\liquid_dsp\eqlms_cccf_copy_coefficients(input__q input__w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [eqlms.proto.c:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=en#line-286)

  Source: [liquid.h:1510](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1510) · [liquid.h:1597](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1597)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0bb6125a6237586c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: eqlms_cccf_copy_coefficients](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1597)

- [`audio\dsp\eqlms_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L22285)

  Create LMS EQ initialized with external coefficients

  **Call shape [`eqlms_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L22285):**

  ```lm2
  audio\dsp\liquid_dsp\eqlms_cccf_create(input__h input__n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [eqlms.proto.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=en#line-54)

  Source: [liquid.h:1446](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1446) · [liquid.h:1597](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1597)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_af5053002b6ff9a2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: eqlms_cccf_create](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1597)

- [`audio\dsp\eqlms_cccf_create_lowpass`](../../docs/core_catalog/bindings/audio.lm2#L25697)

  Create LMS EQ initialized with low-pass filter

  **Call shape [`eqlms_cccf_create_lowpass`](../../docs/core_catalog/bindings/audio.lm2#L25697):**

  ```lm2
  audio\dsp\liquid_dsp\eqlms_cccf_create_lowpass(input__n input__fc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [eqlms.proto.c:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=en#line-129)

  Source: [liquid.h:1469](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1469) · [liquid.h:1597](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1597)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0a0cc9b8eedfc4de).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: eqlms_cccf_create_lowpass](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1597)

- [`audio\dsp\eqlms_cccf_create_rnyquist`](../../docs/core_catalog/bindings/audio.lm2#L17000)

  Create LMS EQ initialized with square-root Nyquist prototype filter as initial set of coefficients. This is useful for applications where the baseline matched filter is a good starting point, but where equalization is needed to properly remove inter-symbol interference. The filter length is \(2 k m + 1\)

  **Call shape [`eqlms_cccf_create_rnyquist`](../../docs/core_catalog/bindings/audio.lm2#L17000):**

  ```lm2
  audio\dsp\liquid_dsp\eqlms_cccf_create_rnyquist(input__type input__k input__m input__beta input__dt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [eqlms.proto.c:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=en#line-94)

  Source: [liquid.h:1452](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1452) · [liquid.h:1597](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1597)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_446924f22dd7eff6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: eqlms_cccf_create_rnyquist](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1597)

- [`audio\dsp\eqlms_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6569)

  Destroy equalizer object, freeing all internal memory

  **Call shape [`eqlms_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6569):**

  ```lm2
  audio\dsp\liquid_dsp\eqlms_cccf_destroy(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [eqlms.proto.c:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=en#line-208)

  Source: [liquid.h:1486](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1486) · [liquid.h:1597](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1597)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_67eef4e5d11b92e2).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: eqlms_cccf_destroy](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1597)

- [`audio\dsp\eqlms_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L12499)

  Execute internal dot product and return result

  **Call shape [`eqlms_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L12499):**

  ```lm2
  audio\dsp\liquid_dsp\eqlms_cccf_execute(input__q input__y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [eqlms.proto.c:329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=en#line-329)

  Source: [liquid.h:1538](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1538) · [liquid.h:1597](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1597)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_354649e3639e1986).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: eqlms_cccf_execute](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1597)

- [`audio\dsp\eqlms_cccf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L12583)

  Execute equalizer with block of samples using constant modulus algorithm, operating on a decimation rate of _k samples.

  **Call shape [`eqlms_cccf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L12583):**

  ```lm2
  audio\dsp\liquid_dsp\eqlms_cccf_execute_block(input__q input__k input__x input__n input__y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [eqlms.proto.c:378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=en#line-378)

  Source: [liquid.h:1554](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1554) · [liquid.h:1597](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1597)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_329803bbd68752d9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: eqlms_cccf_execute_block](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1597)

- [`audio\dsp\eqlms_cccf_get_bw`](../../docs/core_catalog/bindings/audio.lm2#L6559)

  Get equalizer learning rate

  **Call shape [`eqlms_cccf_get_bw`](../../docs/core_catalog/bindings/audio.lm2#L6559):**

  ```lm2
  audio\dsp\liquid_dsp\eqlms_cccf_get_bw(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [eqlms.proto.c:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=en#line-246)

  Source: [liquid.h:1495](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1495) · [liquid.h:1597](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1597)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0f881cd246a0e0f2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: eqlms_cccf_get_bw](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1597)

- [`audio\dsp\eqlms_cccf_get_coefficients`](../../docs/core_catalog/bindings/audio.lm2#L6591)

  Get pointer to coefficients array

  **Call shape [`eqlms_cccf_get_coefficients`](../../docs/core_catalog/bindings/audio.lm2#L6591):**

  ```lm2
  audio\dsp\liquid_dsp\eqlms_cccf_get_coefficients(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [eqlms.proto.c:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=en#line-271)

  Source: [liquid.h:1507](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1507) · [liquid.h:1597](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1597)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_930b6202c7dee0f7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: eqlms_cccf_get_coefficients](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1597)

- [`audio\dsp\eqlms_cccf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L6601)

  Get length of equalizer object (number of internal coefficients)

  **Call shape [`eqlms_cccf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L6601):**

  ```lm2
  audio\dsp\liquid_dsp\eqlms_cccf_get_length(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [eqlms.proto.c:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=en#line-265)

  Source: [liquid.h:1504](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1504) · [liquid.h:1597](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1597)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c1e46b98bf73d443).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: eqlms_cccf_get_length](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1597)

- [`audio\dsp\eqlms_cccf_get_weights`](../../docs/core_catalog/bindings/audio.lm2#L12487)

  **Call shape [`eqlms_cccf_get_weights`](../../docs/core_catalog/bindings/audio.lm2#L12487):**

  ```lm2
  audio\dsp\liquid_dsp\eqlms_cccf_get_weights(input__q input__w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [eqlms.proto.c:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=en#line-277)

  Source: [liquid.h:1597](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1597)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6f3f917aeca4bf47).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: eqlms_cccf_get_weights](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1597)

- [`audio\dsp\eqlms_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L6575)

  Print equalizer internal state

  **Call shape [`eqlms_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L6575):**

  ```lm2
  audio\dsp\liquid_dsp\eqlms_cccf_print(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [eqlms.proto.c:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=en#line-239)

  Source: [liquid.h:1492](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1492) · [liquid.h:1597](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1597)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a1d5268cb586b7d9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: eqlms_cccf_print](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1597)

- [`audio\dsp\eqlms_cccf_push`](../../docs/core_catalog/bindings/audio.lm2#L12449)

  Push sample into equalizer internal buffer

  **Call shape [`eqlms_cccf_push`](../../docs/core_catalog/bindings/audio.lm2#L12449):**

  ```lm2
  audio\dsp\liquid_dsp\eqlms_cccf_push(input__q input__x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [eqlms.proto.c:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=en#line-298)

  Source: [liquid.h:1524](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1524) · [liquid.h:1597](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1597)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d03aeb2c66f997d1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: eqlms_cccf_push](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1597)

- [`audio\dsp\eqlms_cccf_push_block`](../../docs/core_catalog/bindings/audio.lm2#L12563)

  Push block of samples into internal buffer of equalizer object

  **Call shape [`eqlms_cccf_push_block`](../../docs/core_catalog/bindings/audio.lm2#L12563):**

  ```lm2
  audio\dsp\liquid_dsp\eqlms_cccf_push_block(input__q input__x input__n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [eqlms.proto.c:316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=en#line-316)

  Source: [liquid.h:1530](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1530) · [liquid.h:1597](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1597)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2d87f7a6e204841d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: eqlms_cccf_push_block](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1597)

- [`audio\dsp\eqlms_cccf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L12549)

  Recreate LMS EQ initialized with external coefficients

  **Call shape [`eqlms_cccf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L12549):**

  ```lm2
  audio\dsp\liquid_dsp\eqlms_cccf_recreate(input__q input__h input__n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [eqlms.proto.c:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=en#line-156)

  Source: [liquid.h:1475](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1475) · [liquid.h:1597](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1597)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3b43b63c26da5800).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: eqlms_cccf_recreate](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1597)

- [`audio\dsp\eqlms_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L6581)

  Reset equalizer object, clearing internal state

  **Call shape [`eqlms_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L6581):**

  ```lm2
  audio\dsp\liquid_dsp\eqlms_cccf_reset(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [eqlms.proto.c:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=en#line-221)

  Source: [liquid.h:1489](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1489) · [liquid.h:1597](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1597)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_77c7a5860807d1a4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: eqlms_cccf_reset](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1597)

- [`audio\dsp\eqlms_cccf_set_bw`](../../docs/core_catalog/bindings/audio.lm2#L12424)

  Set equalizer learning rate

  **Call shape [`eqlms_cccf_set_bw`](../../docs/core_catalog/bindings/audio.lm2#L12424):**

  ```lm2
  audio\dsp\liquid_dsp\eqlms_cccf_set_bw(input__q input__lambda)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [eqlms.proto.c:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=en#line-254)

  Source: [liquid.h:1498](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1498) · [liquid.h:1597](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1597)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6af1d4706904b293).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: eqlms_cccf_set_bw](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1597)

- [`audio\dsp\eqlms_cccf_step`](../../docs/core_catalog/bindings/audio.lm2#L12464)

  Step through one cycle of equalizer training

  **Call shape [`eqlms_cccf_step`](../../docs/core_catalog/bindings/audio.lm2#L12464):**

  ```lm2
  audio\dsp\liquid_dsp\eqlms_cccf_step(input__q input__d input__d_hat)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [eqlms.proto.c:413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=en#line-413)

  Source: [liquid.h:1568](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1568) · [liquid.h:1597](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1597)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5812188efaac50a7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: eqlms_cccf_step](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1597)

- [`audio\dsp\eqlms_cccf_step_blind`](../../docs/core_catalog/bindings/audio.lm2#L12437)

  Step through one cycle of equalizer training (blind)

  **Call shape [`eqlms_cccf_step_blind`](../../docs/core_catalog/bindings/audio.lm2#L12437):**

  ```lm2
  audio\dsp\liquid_dsp\eqlms_cccf_step_blind(input__q input__d_hat)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [eqlms.proto.c:465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=en#line-465)

  Source: [liquid.h:1576](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1576) · [liquid.h:1597](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1597)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6360e11dcfa32f32).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: eqlms_cccf_step_blind](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1597)

- [`audio\dsp\eqlms_cccf_train`](../../docs/core_catalog/bindings/audio.lm2#L12517)

  **Call shape [`eqlms_cccf_train`](../../docs/core_catalog/bindings/audio.lm2#L12517):**

  ```lm2
  audio\dsp\liquid_dsp\eqlms_cccf_train(input__q input__w input__x input__d input__n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [eqlms.proto.c:483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=en#line-483)

  Source: [liquid.h:1597](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1597)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4c216a6f231ffbca).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: eqlms_cccf_train](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1597)

- [`audio\dsp\eqlms_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L6622)

  Copy object including all internal objects and state

  **Call shape [`eqlms_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L6622):**

  ```lm2
  audio\dsp\liquid_dsp\eqlms_rrrf_copy(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [eqlms.proto.c:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=en#line-182)

  Source: [liquid.h:1483](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1483) · [liquid.h:1596](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1596)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c03dc2640d69bed6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: eqlms_rrrf_copy](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1596)

- [`audio\dsp\eqlms_rrrf_copy_coefficients`](../../docs/core_catalog/bindings/audio.lm2#L12648)

  Copy internal coefficients to external buffer

  **Call shape [`eqlms_rrrf_copy_coefficients`](../../docs/core_catalog/bindings/audio.lm2#L12648):**

  ```lm2
  audio\dsp\liquid_dsp\eqlms_rrrf_copy_coefficients(input__q input__w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [eqlms.proto.c:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=en#line-286)

  Source: [liquid.h:1510](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1510) · [liquid.h:1596](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1596)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9cec3770a5b8dd71).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: eqlms_rrrf_copy_coefficients](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1596)

- [`audio\dsp\eqlms_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L20503)

  Create LMS EQ initialized with external coefficients

  **Call shape [`eqlms_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L20503):**

  ```lm2
  audio\dsp\liquid_dsp\eqlms_rrrf_create(input__h input__n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [eqlms.proto.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=en#line-54)

  Source: [liquid.h:1446](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1446) · [liquid.h:1596](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1596)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d3769134ed93f92a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: eqlms_rrrf_create](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1596)

- [`audio\dsp\eqlms_rrrf_create_lowpass`](../../docs/core_catalog/bindings/audio.lm2#L25709)

  Create LMS EQ initialized with low-pass filter

  **Call shape [`eqlms_rrrf_create_lowpass`](../../docs/core_catalog/bindings/audio.lm2#L25709):**

  ```lm2
  audio\dsp\liquid_dsp\eqlms_rrrf_create_lowpass(input__n input__fc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [eqlms.proto.c:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=en#line-129)

  Source: [liquid.h:1469](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1469) · [liquid.h:1596](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1596)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_69d1b5ba8590a818).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: eqlms_rrrf_create_lowpass](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1596)

- [`audio\dsp\eqlms_rrrf_create_rnyquist`](../../docs/core_catalog/bindings/audio.lm2#L17020)

  Create LMS EQ initialized with square-root Nyquist prototype filter as initial set of coefficients. This is useful for applications where the baseline matched filter is a good starting point, but where equalization is needed to properly remove inter-symbol interference. The filter length is \(2 k m + 1\)

  **Call shape [`eqlms_rrrf_create_rnyquist`](../../docs/core_catalog/bindings/audio.lm2#L17020):**

  ```lm2
  audio\dsp\liquid_dsp\eqlms_rrrf_create_rnyquist(input__type input__k input__m input__beta input__dt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [eqlms.proto.c:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=en#line-94)

  Source: [liquid.h:1452](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1452) · [liquid.h:1596](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1596)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_df082cb0be0c3097).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: eqlms_rrrf_create_rnyquist](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1596)

- [`audio\dsp\eqlms_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6652)

  Destroy equalizer object, freeing all internal memory

  **Call shape [`eqlms_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6652):**

  ```lm2
  audio\dsp\liquid_dsp\eqlms_rrrf_destroy(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [eqlms.proto.c:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=en#line-208)

  Source: [liquid.h:1486](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1486) · [liquid.h:1596](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1596)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_fa6f89b69cd0bc7d).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: eqlms_rrrf_destroy](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1596)

- [`audio\dsp\eqlms_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L12670)

  Execute internal dot product and return result

  **Call shape [`eqlms_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L12670):**

  ```lm2
  audio\dsp\liquid_dsp\eqlms_rrrf_execute(input__q input__y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [eqlms.proto.c:329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=en#line-329)

  Source: [liquid.h:1538](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1538) · [liquid.h:1596](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1596)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_74edfabcb0a4e956).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: eqlms_rrrf_execute](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1596)

- [`audio\dsp\eqlms_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L12754)

  Execute equalizer with block of samples using constant modulus algorithm, operating on a decimation rate of _k samples.

  **Call shape [`eqlms_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L12754):**

  ```lm2
  audio\dsp\liquid_dsp\eqlms_rrrf_execute_block(input__q input__k input__x input__n input__y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [eqlms.proto.c:378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=en#line-378)

  Source: [liquid.h:1554](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1554) · [liquid.h:1596](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1596)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b09e44743da408f5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: eqlms_rrrf_execute_block](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1596)

- [`audio\dsp\eqlms_rrrf_get_bw`](../../docs/core_catalog/bindings/audio.lm2#L6642)

  Get equalizer learning rate

  **Call shape [`eqlms_rrrf_get_bw`](../../docs/core_catalog/bindings/audio.lm2#L6642):**

  ```lm2
  audio\dsp\liquid_dsp\eqlms_rrrf_get_bw(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [eqlms.proto.c:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=en#line-246)

  Source: [liquid.h:1495](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1495) · [liquid.h:1596](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1596)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_8041ed3ec34992ba).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: eqlms_rrrf_get_bw](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1596)

- [`audio\dsp\eqlms_rrrf_get_coefficients`](../../docs/core_catalog/bindings/audio.lm2#L6632)

  Get pointer to coefficients array

  **Call shape [`eqlms_rrrf_get_coefficients`](../../docs/core_catalog/bindings/audio.lm2#L6632):**

  ```lm2
  audio\dsp\liquid_dsp\eqlms_rrrf_get_coefficients(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [eqlms.proto.c:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=en#line-271)

  Source: [liquid.h:1507](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1507) · [liquid.h:1596](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1596)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6b5de5d815aa3271).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: eqlms_rrrf_get_coefficients](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1596)

- [`audio\dsp\eqlms_rrrf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L6674)

  Get length of equalizer object (number of internal coefficients)

  **Call shape [`eqlms_rrrf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L6674):**

  ```lm2
  audio\dsp\liquid_dsp\eqlms_rrrf_get_length(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [eqlms.proto.c:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=en#line-265)

  Source: [liquid.h:1504](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1504) · [liquid.h:1596](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1596)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_75126d338d4b41fa).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: eqlms_rrrf_get_length](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1596)

- [`audio\dsp\eqlms_rrrf_get_weights`](../../docs/core_catalog/bindings/audio.lm2#L12658)

  **Call shape [`eqlms_rrrf_get_weights`](../../docs/core_catalog/bindings/audio.lm2#L12658):**

  ```lm2
  audio\dsp\liquid_dsp\eqlms_rrrf_get_weights(input__q input__w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [eqlms.proto.c:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=en#line-277)

  Source: [liquid.h:1596](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1596)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_286fd150f8045d4d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: eqlms_rrrf_get_weights](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1596)

- [`audio\dsp\eqlms_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L6658)

  Print equalizer internal state

  **Call shape [`eqlms_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L6658):**

  ```lm2
  audio\dsp\liquid_dsp\eqlms_rrrf_print(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [eqlms.proto.c:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=en#line-239)

  Source: [liquid.h:1492](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1492) · [liquid.h:1596](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1596)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_480cc310dade619c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: eqlms_rrrf_print](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1596)

- [`audio\dsp\eqlms_rrrf_push`](../../docs/core_catalog/bindings/audio.lm2#L12620)

  Push sample into equalizer internal buffer

  **Call shape [`eqlms_rrrf_push`](../../docs/core_catalog/bindings/audio.lm2#L12620):**

  ```lm2
  audio\dsp\liquid_dsp\eqlms_rrrf_push(input__q input__x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [eqlms.proto.c:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=en#line-298)

  Source: [liquid.h:1524](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1524) · [liquid.h:1596](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1596)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3327822c2d21bb02).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: eqlms_rrrf_push](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1596)

- [`audio\dsp\eqlms_rrrf_push_block`](../../docs/core_catalog/bindings/audio.lm2#L12734)

  Push block of samples into internal buffer of equalizer object

  **Call shape [`eqlms_rrrf_push_block`](../../docs/core_catalog/bindings/audio.lm2#L12734):**

  ```lm2
  audio\dsp\liquid_dsp\eqlms_rrrf_push_block(input__q input__x input__n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [eqlms.proto.c:316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=en#line-316)

  Source: [liquid.h:1530](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1530) · [liquid.h:1596](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1596)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_617002db2bdc5626).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: eqlms_rrrf_push_block](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1596)

- [`audio\dsp\eqlms_rrrf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L12720)

  Recreate LMS EQ initialized with external coefficients

  **Call shape [`eqlms_rrrf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L12720):**

  ```lm2
  audio\dsp\liquid_dsp\eqlms_rrrf_recreate(input__q input__h input__n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [eqlms.proto.c:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=en#line-156)

  Source: [liquid.h:1475](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1475) · [liquid.h:1596](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1596)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_74d2e8e8b252d728).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: eqlms_rrrf_recreate](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1596)

- [`audio\dsp\eqlms_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L6664)

  Reset equalizer object, clearing internal state

  **Call shape [`eqlms_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L6664):**

  ```lm2
  audio\dsp\liquid_dsp\eqlms_rrrf_reset(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [eqlms.proto.c:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=en#line-221)

  Source: [liquid.h:1489](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1489) · [liquid.h:1596](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1596)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_71897b3e9ab1273a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: eqlms_rrrf_reset](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1596)

- [`audio\dsp\eqlms_rrrf_set_bw`](../../docs/core_catalog/bindings/audio.lm2#L12608)

  Set equalizer learning rate

  **Call shape [`eqlms_rrrf_set_bw`](../../docs/core_catalog/bindings/audio.lm2#L12608):**

  ```lm2
  audio\dsp\liquid_dsp\eqlms_rrrf_set_bw(input__q input__lambda)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [eqlms.proto.c:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=en#line-254)

  Source: [liquid.h:1498](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1498) · [liquid.h:1596](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1596)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_cc18cd10ffe93fd2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: eqlms_rrrf_set_bw](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1596)

- [`audio\dsp\eqlms_rrrf_step`](../../docs/core_catalog/bindings/audio.lm2#L12635)

  Step through one cycle of equalizer training

  **Call shape [`eqlms_rrrf_step`](../../docs/core_catalog/bindings/audio.lm2#L12635):**

  ```lm2
  audio\dsp\liquid_dsp\eqlms_rrrf_step(input__q input__d input__d_hat)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [eqlms.proto.c:413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=en#line-413)

  Source: [liquid.h:1568](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1568) · [liquid.h:1596](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1596)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a612cfd58c118f03).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: eqlms_rrrf_step](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1596)

- [`audio\dsp\eqlms_rrrf_step_blind`](../../docs/core_catalog/bindings/audio.lm2#L12596)

  Step through one cycle of equalizer training (blind)

  **Call shape [`eqlms_rrrf_step_blind`](../../docs/core_catalog/bindings/audio.lm2#L12596):**

  ```lm2
  audio\dsp\liquid_dsp\eqlms_rrrf_step_blind(input__q input__d_hat)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [eqlms.proto.c:465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=en#line-465)

  Source: [liquid.h:1576](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1576) · [liquid.h:1596](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1596)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6ad8e416c7e02b1d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: eqlms_rrrf_step_blind](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1596)

- [`audio\dsp\eqlms_rrrf_train`](../../docs/core_catalog/bindings/audio.lm2#L12688)

  **Call shape [`eqlms_rrrf_train`](../../docs/core_catalog/bindings/audio.lm2#L12688):**

  ```lm2
  audio\dsp\liquid_dsp\eqlms_rrrf_train(input__q input__w input__x input__d input__n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [eqlms.proto.c:483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=en#line-483)

  Source: [liquid.h:1596](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1596)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_42602e0e9b0b52a4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: eqlms_rrrf_train](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1596)

- [`audio\dsp\eqrls_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L6695)

  Copy object including all internal objects and state

  **Call shape [`eqrls_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L6695):**

  ```lm2
  audio\dsp\liquid_dsp\eqrls_cccf_copy(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [eqrls.proto.c:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqrls.proto.c&lang=en#line-131)

  Source: [liquid.h:1626](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1626) · [liquid.h:1682](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1682)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4971111ccb24fdbe).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: eqrls_cccf_copy](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1682)

- [`audio\dsp\eqrls_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L22297)

  Create RLS EQ initialized with external coefficients

  **Call shape [`eqrls_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L22297):**

  ```lm2
  audio\dsp\liquid_dsp\eqrls_cccf_create(input__h input__n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [eqrls.proto.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqrls.proto.c&lang=en#line-55)

  Source: [liquid.h:1612](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1612) · [liquid.h:1682](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1682)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d65e0f1cd1b88713).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: eqrls_cccf_create](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1682)

- [`audio\dsp\eqrls_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6715)

  Destroy equalizer object, freeing all internal memory

  **Call shape [`eqrls_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6715):**

  ```lm2
  audio\dsp\liquid_dsp\eqrls_cccf_destroy(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [eqrls.proto.c:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqrls.proto.c&lang=en#line-160)

  Source: [liquid.h:1629](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1629) · [liquid.h:1682](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1682)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_dd000d87a6ee27ab).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: eqrls_cccf_destroy](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1682)

- [`audio\dsp\eqrls_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L12820)

  Execute internal dot product and return result

  **Call shape [`eqrls_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L12820):**

  ```lm2
  audio\dsp\liquid_dsp\eqrls_cccf_execute(input__q input__y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [eqrls.proto.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqrls.proto.c&lang=en#line-247)

  Source: [liquid.h:1652](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1652) · [liquid.h:1682](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1682)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c1d804eec48d383c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: eqrls_cccf_execute](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1682)

- [`audio\dsp\eqrls_cccf_get_bw`](../../docs/core_catalog/bindings/audio.lm2#L6705)

  Get equalizer learning rate

  **Call shape [`eqrls_cccf_get_bw`](../../docs/core_catalog/bindings/audio.lm2#L6705):**

  ```lm2
  audio\dsp\liquid_dsp\eqrls_cccf_get_bw(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [eqrls.proto.c:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqrls.proto.c&lang=en#line-214)

  Source: [liquid.h:1638](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1638) · [liquid.h:1682](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1682)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_961147c0dda5f33a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: eqrls_cccf_get_bw](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1682)

- [`audio\dsp\eqrls_cccf_get_weights`](../../docs/core_catalog/bindings/audio.lm2#L12808)

  Get equalizer's internal coefficients

  **Call shape [`eqrls_cccf_get_weights`](../../docs/core_catalog/bindings/audio.lm2#L12808):**

  ```lm2
  audio\dsp\liquid_dsp\eqrls_cccf_get_weights(input__q input__w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [eqrls.proto.c:329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqrls.proto.c&lang=en#line-329)

  Source: [liquid.h:1663](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1663) · [liquid.h:1682](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1682)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_80be9f5459eb94b4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: eqrls_cccf_get_weights](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1682)

- [`audio\dsp\eqrls_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L6721)

  Print equalizer internal state

  **Call shape [`eqrls_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L6721):**

  ```lm2
  audio\dsp\liquid_dsp\eqrls_cccf_print(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [eqrls.proto.c:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqrls.proto.c&lang=en#line-183)

  Source: [liquid.h:1635](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1635) · [liquid.h:1682](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1682)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b0f5f58ae4cb5c62).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: eqrls_cccf_print](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1682)

- [`audio\dsp\eqrls_cccf_push`](../../docs/core_catalog/bindings/audio.lm2#L12780)

  Push sample into equalizer internal buffer

  **Call shape [`eqrls_cccf_push`](../../docs/core_catalog/bindings/audio.lm2#L12780):**

  ```lm2
  audio\dsp\liquid_dsp\eqrls_cccf_push(input__q input__x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [eqrls.proto.c:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqrls.proto.c&lang=en#line-236)

  Source: [liquid.h:1647](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1647) · [liquid.h:1682](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1682)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_cc7f6956362af21a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: eqrls_cccf_push](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1682)

- [`audio\dsp\eqrls_cccf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L12854)

  Re-create EQ initialized with external coefficients

  **Call shape [`eqrls_cccf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L12854):**

  ```lm2
  audio\dsp\liquid_dsp\eqrls_cccf_recreate(input__q input__h input__n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [eqrls.proto.c:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqrls.proto.c&lang=en#line-105)

  Source: [liquid.h:1618](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1618) · [liquid.h:1682](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1682)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6d3ed6fd1fe018b1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: eqrls_cccf_recreate](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1682)

- [`audio\dsp\eqrls_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L6727)

  Reset equalizer object, clearing internal state

  **Call shape [`eqrls_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L6727):**

  ```lm2
  audio\dsp\liquid_dsp\eqrls_cccf_reset(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [eqrls.proto.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqrls.proto.c&lang=en#line-191)

  Source: [liquid.h:1632](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1632) · [liquid.h:1682](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1682)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f8a2b22703ea8824).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: eqrls_cccf_reset](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1682)

- [`audio\dsp\eqrls_cccf_set_bw`](../../docs/core_catalog/bindings/audio.lm2#L12767)

  Set equalizer learning rate

  **Call shape [`eqrls_cccf_set_bw`](../../docs/core_catalog/bindings/audio.lm2#L12767):**

  ```lm2
  audio\dsp\liquid_dsp\eqrls_cccf_set_bw(input__q input__mu)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [eqrls.proto.c:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqrls.proto.c&lang=en#line-222)

  Source: [liquid.h:1641](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1641) · [liquid.h:1682](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1682)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_70f652686adc6da2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: eqrls_cccf_set_bw](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1682)

- [`audio\dsp\eqrls_cccf_step`](../../docs/core_catalog/bindings/audio.lm2#L12795)

  Step through one cycle of equalizer training

  **Call shape [`eqrls_cccf_step`](../../docs/core_catalog/bindings/audio.lm2#L12795):**

  ```lm2
  audio\dsp\liquid_dsp\eqrls_cccf_step(input__q input__d input__d_hat)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [eqrls.proto.c:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqrls.proto.c&lang=en#line-262)

  Source: [liquid.h:1657](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1657) · [liquid.h:1682](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1682)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_386f730c8809f923).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: eqrls_cccf_step](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1682)

- [`audio\dsp\eqrls_cccf_train`](../../docs/core_catalog/bindings/audio.lm2#L12839)

  Train equalizer object on group of samples

  **Call shape [`eqrls_cccf_train`](../../docs/core_catalog/bindings/audio.lm2#L12839):**

  ```lm2
  audio\dsp\liquid_dsp\eqrls_cccf_train(input__q input__w input__x input__d input__n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [eqrls.proto.c:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqrls.proto.c&lang=en#line-345)

  Source: [liquid.h:1669](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1669) · [liquid.h:1682](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1682)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_02e7313ab1671ab3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: eqrls_cccf_train](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1682)

- [`audio\dsp\eqrls_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L6748)

  Copy object including all internal objects and state

  **Call shape [`eqrls_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L6748):**

  ```lm2
  audio\dsp\liquid_dsp\eqrls_rrrf_copy(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [eqrls.proto.c:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqrls.proto.c&lang=en#line-131)

  Source: [liquid.h:1626](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1626) · [liquid.h:1681](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1681)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_19bb26f5cf77495c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: eqrls_rrrf_copy](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1681)

- [`audio\dsp\eqrls_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L20515)

  Create RLS EQ initialized with external coefficients

  **Call shape [`eqrls_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L20515):**

  ```lm2
  audio\dsp\liquid_dsp\eqrls_rrrf_create(input__h input__n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [eqrls.proto.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqrls.proto.c&lang=en#line-55)

  Source: [liquid.h:1612](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1612) · [liquid.h:1681](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1681)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_79415f0aa264534d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: eqrls_rrrf_create](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1681)

- [`audio\dsp\eqrls_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6768)

  Destroy equalizer object, freeing all internal memory

  **Call shape [`eqrls_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6768):**

  ```lm2
  audio\dsp\liquid_dsp\eqrls_rrrf_destroy(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [eqrls.proto.c:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqrls.proto.c&lang=en#line-160)

  Source: [liquid.h:1629](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1629) · [liquid.h:1681](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1681)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_819cce0f8e6d47ce).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: eqrls_rrrf_destroy](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1681)

- [`audio\dsp\eqrls_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L12919)

  Execute internal dot product and return result

  **Call shape [`eqrls_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L12919):**

  ```lm2
  audio\dsp\liquid_dsp\eqrls_rrrf_execute(input__q input__y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [eqrls.proto.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqrls.proto.c&lang=en#line-247)

  Source: [liquid.h:1652](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1652) · [liquid.h:1681](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1681)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a2ae5da8bc761748).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: eqrls_rrrf_execute](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1681)

- [`audio\dsp\eqrls_rrrf_get_bw`](../../docs/core_catalog/bindings/audio.lm2#L6758)

  Get equalizer learning rate

  **Call shape [`eqrls_rrrf_get_bw`](../../docs/core_catalog/bindings/audio.lm2#L6758):**

  ```lm2
  audio\dsp\liquid_dsp\eqrls_rrrf_get_bw(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [eqrls.proto.c:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqrls.proto.c&lang=en#line-214)

  Source: [liquid.h:1638](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1638) · [liquid.h:1681](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1681)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b61e517c2bec2be8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: eqrls_rrrf_get_bw](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1681)

- [`audio\dsp\eqrls_rrrf_get_weights`](../../docs/core_catalog/bindings/audio.lm2#L12907)

  Get equalizer's internal coefficients

  **Call shape [`eqrls_rrrf_get_weights`](../../docs/core_catalog/bindings/audio.lm2#L12907):**

  ```lm2
  audio\dsp\liquid_dsp\eqrls_rrrf_get_weights(input__q input__w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [eqrls.proto.c:329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqrls.proto.c&lang=en#line-329)

  Source: [liquid.h:1663](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1663) · [liquid.h:1681](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1681)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_995146e29544380d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: eqrls_rrrf_get_weights](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1681)

- [`audio\dsp\eqrls_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L6774)

  Print equalizer internal state

  **Call shape [`eqrls_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L6774):**

  ```lm2
  audio\dsp\liquid_dsp\eqrls_rrrf_print(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [eqrls.proto.c:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqrls.proto.c&lang=en#line-183)

  Source: [liquid.h:1635](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1635) · [liquid.h:1681](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1681)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d00bac2af0818e21).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: eqrls_rrrf_print](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1681)

- [`audio\dsp\eqrls_rrrf_push`](../../docs/core_catalog/bindings/audio.lm2#L12879)

  Push sample into equalizer internal buffer

  **Call shape [`eqrls_rrrf_push`](../../docs/core_catalog/bindings/audio.lm2#L12879):**

  ```lm2
  audio\dsp\liquid_dsp\eqrls_rrrf_push(input__q input__x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [eqrls.proto.c:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqrls.proto.c&lang=en#line-236)

  Source: [liquid.h:1647](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1647) · [liquid.h:1681](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1681)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_14e730e4d1c4020e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: eqrls_rrrf_push](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1681)

- [`audio\dsp\eqrls_rrrf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L12953)

  Re-create EQ initialized with external coefficients

  **Call shape [`eqrls_rrrf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L12953):**

  ```lm2
  audio\dsp\liquid_dsp\eqrls_rrrf_recreate(input__q input__h input__n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [eqrls.proto.c:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqrls.proto.c&lang=en#line-105)

  Source: [liquid.h:1618](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1618) · [liquid.h:1681](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1681)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d7f769670288b0c8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: eqrls_rrrf_recreate](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1681)

- [`audio\dsp\eqrls_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L6780)

  Reset equalizer object, clearing internal state

  **Call shape [`eqrls_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L6780):**

  ```lm2
  audio\dsp\liquid_dsp\eqrls_rrrf_reset(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [eqrls.proto.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqrls.proto.c&lang=en#line-191)

  Source: [liquid.h:1632](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1632) · [liquid.h:1681](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1681)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1d9a1d305a9da943).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: eqrls_rrrf_reset](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1681)

- [`audio\dsp\eqrls_rrrf_set_bw`](../../docs/core_catalog/bindings/audio.lm2#L12867)

  Set equalizer learning rate

  **Call shape [`eqrls_rrrf_set_bw`](../../docs/core_catalog/bindings/audio.lm2#L12867):**

  ```lm2
  audio\dsp\liquid_dsp\eqrls_rrrf_set_bw(input__q input__mu)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [eqrls.proto.c:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqrls.proto.c&lang=en#line-222)

  Source: [liquid.h:1641](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1641) · [liquid.h:1681](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1681)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_12b657db7cd2ea65).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: eqrls_rrrf_set_bw](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1681)

- [`audio\dsp\eqrls_rrrf_step`](../../docs/core_catalog/bindings/audio.lm2#L12894)

  Step through one cycle of equalizer training

  **Call shape [`eqrls_rrrf_step`](../../docs/core_catalog/bindings/audio.lm2#L12894):**

  ```lm2
  audio\dsp\liquid_dsp\eqrls_rrrf_step(input__q input__d input__d_hat)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [eqrls.proto.c:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqrls.proto.c&lang=en#line-262)

  Source: [liquid.h:1657](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1657) · [liquid.h:1681](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1681)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_42b9b7dbac6011e8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: eqrls_rrrf_step](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1681)

- [`audio\dsp\eqrls_rrrf_train`](../../docs/core_catalog/bindings/audio.lm2#L12938)

  Train equalizer object on group of samples

  **Call shape [`eqrls_rrrf_train`](../../docs/core_catalog/bindings/audio.lm2#L12938):**

  ```lm2
  audio\dsp\liquid_dsp\eqrls_rrrf_train(input__q input__w input__x input__d input__n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [eqrls.proto.c:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqrls.proto.c&lang=en#line-345)

  Source: [liquid.h:1669](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1669) · [liquid.h:1681](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1681)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f894de95f9f69f4d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: eqrls_rrrf_train](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1681)

<a id="family-dsp-pilot"></a>
### Pilot symbols

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_payload_len`, `_pilot_spacing` | Payload symbol count and pilot spacing. |
| `_payload`, `_frame` | Payload symbols and pilot-bearing frame; the generator inserts pilots, the synchronizer recovers payload symbols. |

- [`audio\dsp\qpilot_num_pilots`](../../docs/core_catalog/bindings/audio.lm2#L33319)

  pilot generator/synchronizer for packet burst recovery

  **Call shape [`qpilot_num_pilots`](../../docs/core_catalog/bindings/audio.lm2#L33319):**

  ```lm2
  audio\dsp\liquid_dsp\qpilot_num_pilots(input__payload_len input__pilot_spacing)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qpilotgen.c:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpilotgen.c&lang=en#line-34)

  Source: [qpilotgen.c:33](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/framing/src/qpilotgen.c#L33) · [liquid.h:5955](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5955)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a10607e0bdf2f85c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: qpilot_num_pilots](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5960)

- [`audio\dsp\qpilotgen_copy`](../../docs/core_catalog/bindings/audio.lm2#L30036)

  Copy object including all internal objects and state

  **Call shape [`qpilotgen_copy`](../../docs/core_catalog/bindings/audio.lm2#L30036):**

  ```lm2
  audio\dsp\liquid_dsp\qpilotgen_copy(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qpilotgen.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpilotgen.c&lang=en#line-121)

  Source: [qpilotgen.c:120](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/framing/src/qpilotgen.c#L120) · [liquid.h:5981](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5981)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9fefb8f68bcdf842).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: qpilotgen_copy](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5982)

- [`audio\dsp\qpilotgen_create`](../../docs/core_catalog/bindings/audio.lm2#L33331)

  Create packet encoder object

  **Call shape [`qpilotgen_create`](../../docs/core_catalog/bindings/audio.lm2#L33331):**

  ```lm2
  audio\dsp\liquid_dsp\qpilotgen_create(input__payload_len input__pilot_spacing)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qpilotgen.c:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpilotgen.c&lang=en#line-60)

  Source: [qpilotgen.c:59](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/framing/src/qpilotgen.c#L59) · [liquid.h:5972](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5972)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_14ca1b0a873ea700).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: qpilotgen_create](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5973)

- [`audio\dsp\qpilotgen_destroy`](../../docs/core_catalog/bindings/audio.lm2#L30046)

  Destroy object, freeing all internal memory

  **Call shape [`qpilotgen_destroy`](../../docs/core_catalog/bindings/audio.lm2#L30046):**

  ```lm2
  audio\dsp\liquid_dsp\qpilotgen_destroy(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qpilotgen.c:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpilotgen.c&lang=en#line-131)

  Source: [liquid.h:5984](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5984) · [liquid.h:5985](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5985)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3864201695c2b91c).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: qpilotgen_destroy](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5985)

- [`audio\dsp\qpilotgen_execute`](../../docs/core_catalog/bindings/audio.lm2#L19317)

  Insert pilot symbols on input sequence

  **Call shape [`qpilotgen_execute`](../../docs/core_catalog/bindings/audio.lm2#L19317):**

  ```lm2
  audio\dsp\liquid_dsp\qpilotgen_execute(input__q input__payload input__frame)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qpilotgen.c:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpilotgen.c&lang=en#line-159)

  Source: [liquid.h:5996](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5996) · [liquid.h:6000](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L6000)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_26b5a663d8de8961).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: qpilotgen_execute](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L6000)

- [`audio\dsp\qpilotgen_print`](../../docs/core_catalog/bindings/audio.lm2#L30052)

  Print packet generator to stdout

  **Call shape [`qpilotgen_print`](../../docs/core_catalog/bindings/audio.lm2#L30052):**

  ```lm2
  audio\dsp\liquid_dsp\qpilotgen_print(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qpilotgen.c:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpilotgen.c&lang=en#line-143)

  Source: [liquid.h:5990](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5990) · [liquid.h:5991](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5991)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_24fb32d15ad93cde).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: qpilotgen_print](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5991)

- [`audio\dsp\qpilotgen_recreate`](../../docs/core_catalog/bindings/audio.lm2#L19332)

  Re-create packet encoder object

  **Call shape [`qpilotgen_recreate`](../../docs/core_catalog/bindings/audio.lm2#L19332):**

  ```lm2
  audio\dsp\liquid_dsp\qpilotgen_recreate(input__q input__payload_len input__pilot_spacing)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qpilotgen.c:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpilotgen.c&lang=en#line-106)

  Source: [qpilotgen.c:105](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/framing/src/qpilotgen.c#L105) · [liquid.h:5976](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5976)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_24c8820539cf7679).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: qpilotgen_recreate](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5977)

- [`audio\dsp\qpilotgen_reset`](../../docs/core_catalog/bindings/audio.lm2#L30058)

  Reset packet generator to original state

  **Call shape [`qpilotgen_reset`](../../docs/core_catalog/bindings/audio.lm2#L30058):**

  ```lm2
  audio\dsp\liquid_dsp\qpilotgen_reset(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qpilotgen.c:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpilotgen.c&lang=en#line-138)

  Source: [liquid.h:5987](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5987) · [liquid.h:5988](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5988)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3557e0dd01abfdf3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: qpilotgen_reset](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5988)

- [`audio\dsp\qpilotsync_copy`](../../docs/core_catalog/bindings/audio.lm2#L30089)

  Copy object including all internal objects and state

  **Call shape [`qpilotsync_copy`](../../docs/core_catalog/bindings/audio.lm2#L30089):**

  ```lm2
  audio\dsp\liquid_dsp\qpilotsync_copy(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qpilotsync.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpilotsync.c&lang=en#line-121)

  Source: [qpilotsync.c:120](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/framing/src/qpilotsync.c#L120) · [liquid.h:6017](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L6017)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2228b7fb965f03f7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: qpilotsync_copy](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L6018)

- [`audio\dsp\qpilotsync_create`](../../docs/core_catalog/bindings/audio.lm2#L33343)

  Create packet synchronizer

  **Call shape [`qpilotsync_create`](../../docs/core_catalog/bindings/audio.lm2#L33343):**

  ```lm2
  audio\dsp\liquid_dsp\qpilotsync_create(input__payload_len input__pilot_spacing)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qpilotsync.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpilotsync.c&lang=en#line-55)

  Source: [qpilotsync.c:54](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/framing/src/qpilotsync.c#L54) · [liquid.h:6008](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L6008)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_81549f1e3872716e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: qpilotsync_create](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L6009)

- [`audio\dsp\qpilotsync_destroy`](../../docs/core_catalog/bindings/audio.lm2#L30127)

  Destroy object, freeing all internal memory

  **Call shape [`qpilotsync_destroy`](../../docs/core_catalog/bindings/audio.lm2#L30127):**

  ```lm2
  audio\dsp\liquid_dsp\qpilotsync_destroy(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qpilotsync.c:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpilotsync.c&lang=en#line-131)

  Source: [liquid.h:6020](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L6020) · [liquid.h:6021](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L6021)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e215fe1580c62a70).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: qpilotsync_destroy](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L6021)

- [`audio\dsp\qpilotsync_execute`](../../docs/core_catalog/bindings/audio.lm2#L19347)

  Recover frame symbols from received frame

  **Call shape [`qpilotsync_execute`](../../docs/core_catalog/bindings/audio.lm2#L19347):**

  ```lm2
  audio\dsp\liquid_dsp\qpilotsync_execute(input__q input__frame input__payload)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qpilotsync.c:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpilotsync.c&lang=en#line-176)

  Source: [liquid.h:6032](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L6032) · [liquid.h:6036](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L6036)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a657aa47a9fa7182).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: qpilotsync_execute](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L6036)

- [`audio\dsp\qpilotsync_get_dphi`](../../docs/core_catalog/bindings/audio.lm2#L30099)

  Get estimate of carrier frequency offset [radians/sample]

  **Call shape [`qpilotsync_get_dphi`](../../docs/core_catalog/bindings/audio.lm2#L30099):**

  ```lm2
  audio\dsp\liquid_dsp\qpilotsync_get_dphi(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qpilotsync.c:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpilotsync.c&lang=en#line-293)

  Source: [qpilotsync.c:292](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/framing/src/qpilotsync.c#L292) · [liquid.h:6040](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L6040)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_bfeea50a6807e336).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: qpilotsync_get_dphi](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L6041)

- [`audio\dsp\qpilotsync_get_evm`](../../docs/core_catalog/bindings/audio.lm2#L30105)

  get estimate of error vector magnitude [dB]

  **Call shape [`qpilotsync_get_evm`](../../docs/core_catalog/bindings/audio.lm2#L30105):**

  ```lm2
  audio\dsp\liquid_dsp\qpilotsync_get_evm(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qpilotsync.c:308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpilotsync.c&lang=en#line-308)

  Source: [liquid.h:6049](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L6049) · [liquid.h:6050](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L6050)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a71352b8ed358aa5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: qpilotsync_get_evm](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L6050)

- [`audio\dsp\qpilotsync_get_gain`](../../docs/core_catalog/bindings/audio.lm2#L30111)

  get estimate of signal gain (linear)

  **Call shape [`qpilotsync_get_gain`](../../docs/core_catalog/bindings/audio.lm2#L30111):**

  ```lm2
  audio\dsp\liquid_dsp\qpilotsync_get_gain(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qpilotsync.c:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpilotsync.c&lang=en#line-303)

  Source: [liquid.h:6046](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L6046) · [liquid.h:6047](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L6047)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_76f6bd2c8e2ff9e8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: qpilotsync_get_gain](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L6047)

- [`audio\dsp\qpilotsync_get_phi`](../../docs/core_catalog/bindings/audio.lm2#L30117)

  Get estimate of carrier phase offset [radians]

  **Call shape [`qpilotsync_get_phi`](../../docs/core_catalog/bindings/audio.lm2#L30117):**

  ```lm2
  audio\dsp\liquid_dsp\qpilotsync_get_phi(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qpilotsync.c:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpilotsync.c&lang=en#line-298)

  Source: [liquid.h:6043](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L6043) · [liquid.h:6044](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L6044)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f92bb3f426db2998).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: qpilotsync_get_phi](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L6044)

- [`audio\dsp\qpilotsync_print`](../../docs/core_catalog/bindings/audio.lm2#L30133)

  Print packet generator to stdout

  **Call shape [`qpilotsync_print`](../../docs/core_catalog/bindings/audio.lm2#L30133):**

  ```lm2
  audio\dsp\liquid_dsp\qpilotsync_print(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qpilotsync.c:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpilotsync.c&lang=en#line-160)

  Source: [liquid.h:6026](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L6026) · [liquid.h:6027](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L6027)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_af66e62077e21e08).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: qpilotsync_print](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L6027)

- [`audio\dsp\qpilotsync_recreate`](../../docs/core_catalog/bindings/audio.lm2#L19362)

  Re-create packet synchronizer

  **Call shape [`qpilotsync_recreate`](../../docs/core_catalog/bindings/audio.lm2#L19362):**

  ```lm2
  audio\dsp\liquid_dsp\qpilotsync_recreate(input__q input__payload_len input__pilot_spacing)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qpilotsync.c:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpilotsync.c&lang=en#line-106)

  Source: [qpilotsync.c:105](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/framing/src/qpilotsync.c#L105) · [liquid.h:6012](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L6012)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_95d25b7c07bcd435).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: qpilotsync_recreate](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L6013)

- [`audio\dsp\qpilotsync_reset`](../../docs/core_catalog/bindings/audio.lm2#L30139)

  Reset packet synchronizer to original state

  **Call shape [`qpilotsync_reset`](../../docs/core_catalog/bindings/audio.lm2#L30139):**

  ```lm2
  audio\dsp\liquid_dsp\qpilotsync_reset(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [qpilotsync.c:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpilotsync.c&lang=en#line-146)

  Source: [liquid.h:6023](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L6023) · [liquid.h:6024](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L6024)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_71973c890bb372a1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: qpilotsync_reset](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L6024)

<a id="family-dsp-symsync"></a>
### Symbol timing

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_k`, `_k_out`, `_M` | Input/output samples per symbol and synchronization-bank phase count. |
| `_h`, `_h_len` | Filter coefficients and their count. |
| `_x`, `_nx`, `_y`, `_ny` | Input block of `_nx` samples, output buffer and destination for actual output count. |
| `_bt`, `_rate`, `_del` | Loop bandwidth, rate ratio and symbol-timing correction. |
| `_type`, `_k`, `_m`, `_beta` | Prototype type; for pulse-shaping filters, `_k` is samples per symbol, `_m` delay in symbols, `_beta` roll-off, and `_dt`/`_mu` a fractional-sample offset. |

- [`audio\dsp\symsync_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L32029)

  Copy object including all internal objects and state

  **Call shape [`symsync_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L32029):**

  ```lm2
  audio\dsp\liquid_dsp\symsync_crcf_copy(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [symsync.proto.c:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fsymsync.proto.c&lang=en#line-252)

  Source: [liquid.h:5487](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5487) · [liquid.h:5553](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5553)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5fd6328507ee31fd).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: symsync_crcf_copy](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5553)

- [`audio\dsp\symsync_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L27661)

  Create synchronizer object from external coefficients

  **Call shape [`symsync_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L27661):**

  ```lm2
  audio\dsp\liquid_dsp\symsync_crcf_create(input__k input__M input__h input__h_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [symsync.proto.c:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fsymsync.proto.c&lang=en#line-101)

  Source: [liquid.h:5454](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5454) · [liquid.h:5553](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5553)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f0df90e2ec458f80).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: symsync_crcf_create](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5553)

- [`audio\dsp\symsync_crcf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L27507)

  Create symsync using Kaiser filter interpolator. This is useful when the input signal has its matched filter applied already.

  **Call shape [`symsync_crcf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L27507):**

  ```lm2
  audio\dsp\liquid_dsp\symsync_crcf_create_kaiser(input__k input__m input__beta input__M)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [symsync.proto.c:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fsymsync.proto.c&lang=en#line-214)

  Source: [liquid.h:5476](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5476) · [liquid.h:5553](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5553)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_bc426ede09d44997).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Window function](https://en.wikipedia.org/wiki/Window_function) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: symsync_crcf_create_kaiser](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5553)

- [`audio\dsp\symsync_crcf_create_rnyquist`](../../docs/core_catalog/bindings/audio.lm2#L17169)

  Create square-root Nyquist symbol synchronizer from prototype

  **Call shape [`symsync_crcf_create_rnyquist`](../../docs/core_catalog/bindings/audio.lm2#L17169):**

  ```lm2
  audio\dsp\liquid_dsp\symsync_crcf_create_rnyquist(input__type input__k input__m input__beta input__M)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [symsync.proto.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fsymsync.proto.c&lang=en#line-175)

  Source: [liquid.h:5464](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5464) · [liquid.h:5553](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5553)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_04aceeb1f5c79230).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: symsync_crcf_create_rnyquist](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5553)

- [`audio\dsp\symsync_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L32065)

  Destroy symsync object, freeing all internal memory

  **Call shape [`symsync_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L32065):**

  ```lm2
  audio\dsp\liquid_dsp\symsync_crcf_destroy(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [symsync.proto.c:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fsymsync.proto.c&lang=en#line-274)

  Source: [liquid.h:5490](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5490) · [liquid.h:5553](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5553)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1c9c2ffa940577eb).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: symsync_crcf_destroy](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5553)

- [`audio\dsp\symsync_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L25236)

  Execute synchronizer on input data array

  **Call shape [`symsync_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L25236):**

  ```lm2
  audio\dsp\liquid_dsp\symsync_crcf_execute(input__q input__x input__nx input__y input__ny)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [symsync.proto.c:429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fsymsync.proto.c&lang=en#line-429)

  Source: [liquid.h:5536](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5536) · [liquid.h:5553](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5553)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a915c8e9e96f516c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: symsync_crcf_execute](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5553)

- [`audio\dsp\symsync_crcf_get_del`](../../docs/core_catalog/bindings/audio.lm2#L32040)

  Get synchronizer internal delta step size

  **Call shape [`symsync_crcf_get_del`](../../docs/core_catalog/bindings/audio.lm2#L32040):**

  ```lm2
  audio\dsp\liquid_dsp\symsync_crcf_get_del(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [symsync.proto.c:409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fsymsync.proto.c&lang=en#line-409)

  Source: [liquid.h:5530](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5530) · [liquid.h:5553](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5553)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4f5b816d9dd9bb61).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: symsync_crcf_get_del](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5553)

- [`audio\dsp\symsync_crcf_get_rate`](../../docs/core_catalog/bindings/audio.lm2#L32047)

  Get synchronizer internal resampling rate

  **Call shape [`symsync_crcf_get_rate`](../../docs/core_catalog/bindings/audio.lm2#L32047):**

  ```lm2
  audio\dsp\liquid_dsp\symsync_crcf_get_rate(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [symsync.proto.c:394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fsymsync.proto.c&lang=en#line-394)

  Source: [liquid.h:5524](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5524) · [liquid.h:5553](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5553)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d277b765b94fd27b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: symsync_crcf_get_rate](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5553)

- [`audio\dsp\symsync_crcf_get_tau`](../../docs/core_catalog/bindings/audio.lm2#L32054)

  Return instantaneous fractional timing offset estimate

  **Call shape [`symsync_crcf_get_tau`](../../docs/core_catalog/bindings/audio.lm2#L32054):**

  ```lm2
  audio\dsp\liquid_dsp\symsync_crcf_get_tau(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [symsync.proto.c:388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fsymsync.proto.c&lang=en#line-388)

  Source: [liquid.h:5521](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5521) · [liquid.h:5553](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5553)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4a496f7b8460380b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: symsync_crcf_get_tau](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5553)

- [`audio\dsp\symsync_crcf_is_locked`](../../docs/core_catalog/bindings/audio.lm2#L32073)

  Check the lock state of the symbol synchronizer's loop control, returning 1 if the object is locked, 0 if unlocked.

  **Call shape [`symsync_crcf_is_locked`](../../docs/core_catalog/bindings/audio.lm2#L32073):**

  ```lm2
  audio\dsp\liquid_dsp\symsync_crcf_is_locked(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [symsync.proto.c:332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fsymsync.proto.c&lang=en#line-332)

  Source: [liquid.h:5505](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5505) · [liquid.h:5553](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5553)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c0846bd16cf44146).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: symsync_crcf_is_locked](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5553)

- [`audio\dsp\symsync_crcf_lock`](../../docs/core_catalog/bindings/audio.lm2#L32080)

  Lock the symbol synchronizer's loop control

  **Call shape [`symsync_crcf_lock`](../../docs/core_catalog/bindings/audio.lm2#L32080):**

  ```lm2
  audio\dsp\liquid_dsp\symsync_crcf_lock(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [symsync.proto.c:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fsymsync.proto.c&lang=en#line-318)

  Source: [liquid.h:5499](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5499) · [liquid.h:5553](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5553)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_fd4cf0da7c633dec).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: symsync_crcf_lock](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5553)

- [`audio\dsp\symsync_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L32087)

  Print symsync object's parameters to stdout

  **Call shape [`symsync_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L32087):**

  ```lm2
  audio\dsp\liquid_dsp\symsync_crcf_print(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [symsync.proto.c:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fsymsync.proto.c&lang=en#line-289)

  Source: [liquid.h:5493](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5493) · [liquid.h:5553](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5553)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_17dd0dd29a308893).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: symsync_crcf_print](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5553)

- [`audio\dsp\symsync_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L32094)

  Reset symsync internal state

  **Call shape [`symsync_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L32094):**

  ```lm2
  audio\dsp\liquid_dsp\symsync_crcf_reset(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [symsync.proto.c:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fsymsync.proto.c&lang=en#line-297)

  Source: [liquid.h:5496](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5496) · [liquid.h:5553](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5553)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6e920f615ce2e466).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: symsync_crcf_reset](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5553)

- [`audio\dsp\symsync_crcf_set_del`](../../docs/core_catalog/bindings/audio.lm2#L25204)

  Set synchronizer internal delta step size

  **Call shape [`symsync_crcf_set_del`](../../docs/core_catalog/bindings/audio.lm2#L25204):**

  ```lm2
  audio\dsp\liquid_dsp\symsync_crcf_set_del(input__q input__del)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [symsync.proto.c:415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fsymsync.proto.c&lang=en#line-415)

  Source: [liquid.h:5533](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5533) · [liquid.h:5553](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5553)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_725d2ed2417b0e33).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: symsync_crcf_set_del](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5553)

- [`audio\dsp\symsync_crcf_set_lf_bw`](../../docs/core_catalog/bindings/audio.lm2#L25191)

  Set loop-filter bandwidth

  **Call shape [`symsync_crcf_set_lf_bw`](../../docs/core_catalog/bindings/audio.lm2#L25191):**

  ```lm2
  audio\dsp\liquid_dsp\symsync_crcf_set_lf_bw(input__q input__bt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [symsync.proto.c:358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fsymsync.proto.c&lang=en#line-358)

  Source: [liquid.h:5515](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5515) · [liquid.h:5553](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5553)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b0cf4221e684a0f5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: symsync_crcf_set_lf_bw](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5553)

- [`audio\dsp\symsync_crcf_set_output_rate`](../../docs/core_catalog/bindings/audio.lm2#L25249)

  Set synchronizer output rate (samples/symbol)

  **Call shape [`symsync_crcf_set_output_rate`](../../docs/core_catalog/bindings/audio.lm2#L25249):**

  ```lm2
  audio\dsp\liquid_dsp\symsync_crcf_set_output_rate(input__q input__k_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [symsync.proto.c:340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fsymsync.proto.c&lang=en#line-340)

  Source: [liquid.h:5509](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5509) · [liquid.h:5553](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5553)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ac9df4d120f1253f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: symsync_crcf_set_output_rate](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5553)

- [`audio\dsp\symsync_crcf_set_rate`](../../docs/core_catalog/bindings/audio.lm2#L25217)

  Set synchronizer internal resampling rate

  **Call shape [`symsync_crcf_set_rate`](../../docs/core_catalog/bindings/audio.lm2#L25217):**

  ```lm2
  audio\dsp\liquid_dsp\symsync_crcf_set_rate(input__q input__rate)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [symsync.proto.c:400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fsymsync.proto.c&lang=en#line-400)

  Source: [liquid.h:5527](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5527) · [liquid.h:5553](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5553)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_643e4c482219b823).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: symsync_crcf_set_rate](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5553)

- [`audio\dsp\symsync_crcf_unlock`](../../docs/core_catalog/bindings/audio.lm2#L32101)

  Unlock the symbol synchronizer's loop control

  **Call shape [`symsync_crcf_unlock`](../../docs/core_catalog/bindings/audio.lm2#L32101):**

  ```lm2
  audio\dsp\liquid_dsp\symsync_crcf_unlock(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [symsync.proto.c:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fsymsync.proto.c&lang=en#line-325)

  Source: [liquid.h:5502](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5502) · [liquid.h:5553](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5553)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c3bfc2e3d4af6cc2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: symsync_crcf_unlock](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5553)

- [`audio\dsp\symsync_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L32123)

  Copy object including all internal objects and state

  **Call shape [`symsync_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L32123):**

  ```lm2
  audio\dsp\liquid_dsp\symsync_rrrf_copy(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [symsync.proto.c:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fsymsync.proto.c&lang=en#line-252)

  Source: [liquid.h:5487](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5487) · [liquid.h:5548](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5548)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e9da5046ebf1744a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: symsync_rrrf_copy](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5548)

- [`audio\dsp\symsync_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L27677)

  Create synchronizer object from external coefficients

  **Call shape [`symsync_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L27677):**

  ```lm2
  audio\dsp\liquid_dsp\symsync_rrrf_create(input__k input__M input__h input__h_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [symsync.proto.c:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fsymsync.proto.c&lang=en#line-101)

  Source: [liquid.h:5454](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5454) · [liquid.h:5548](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5548)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d379217572531598).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: symsync_rrrf_create](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5548)

- [`audio\dsp\symsync_rrrf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L27524)

  Create symsync using Kaiser filter interpolator. This is useful when the input signal has its matched filter applied already.

  **Call shape [`symsync_rrrf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L27524):**

  ```lm2
  audio\dsp\liquid_dsp\symsync_rrrf_create_kaiser(input__k input__m input__beta input__M)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [symsync.proto.c:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fsymsync.proto.c&lang=en#line-214)

  Source: [liquid.h:5476](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5476) · [liquid.h:5548](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5548)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_13759400bdb6d1dc).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Window function](https://en.wikipedia.org/wiki/Window_function) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: symsync_rrrf_create_kaiser](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5548)

- [`audio\dsp\symsync_rrrf_create_rnyquist`](../../docs/core_catalog/bindings/audio.lm2#L17187)

  Create square-root Nyquist symbol synchronizer from prototype

  **Call shape [`symsync_rrrf_create_rnyquist`](../../docs/core_catalog/bindings/audio.lm2#L17187):**

  ```lm2
  audio\dsp\liquid_dsp\symsync_rrrf_create_rnyquist(input__type input__k input__m input__beta input__M)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [symsync.proto.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fsymsync.proto.c&lang=en#line-175)

  Source: [liquid.h:5464](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5464) · [liquid.h:5548](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5548)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2cea63d6dc62e00a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: symsync_rrrf_create_rnyquist](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5548)

- [`audio\dsp\symsync_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L32159)

  Destroy symsync object, freeing all internal memory

  **Call shape [`symsync_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L32159):**

  ```lm2
  audio\dsp\liquid_dsp\symsync_rrrf_destroy(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [symsync.proto.c:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fsymsync.proto.c&lang=en#line-274)

  Source: [liquid.h:5490](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5490) · [liquid.h:5548](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5548)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_aa86f3d0b7b20206).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: symsync_rrrf_destroy](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5548)

- [`audio\dsp\symsync_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L25307)

  Execute synchronizer on input data array

  **Call shape [`symsync_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L25307):**

  ```lm2
  audio\dsp\liquid_dsp\symsync_rrrf_execute(input__q input__x input__nx input__y input__ny)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [symsync.proto.c:429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fsymsync.proto.c&lang=en#line-429)

  Source: [liquid.h:5536](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5536) · [liquid.h:5548](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5548)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_7cff88f9637eea4d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: symsync_rrrf_execute](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5548)

- [`audio\dsp\symsync_rrrf_get_del`](../../docs/core_catalog/bindings/audio.lm2#L32134)

  Get synchronizer internal delta step size

  **Call shape [`symsync_rrrf_get_del`](../../docs/core_catalog/bindings/audio.lm2#L32134):**

  ```lm2
  audio\dsp\liquid_dsp\symsync_rrrf_get_del(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [symsync.proto.c:409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fsymsync.proto.c&lang=en#line-409)

  Source: [liquid.h:5530](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5530) · [liquid.h:5548](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5548)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f0e5fd411f0cbb0e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: symsync_rrrf_get_del](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5548)

- [`audio\dsp\symsync_rrrf_get_rate`](../../docs/core_catalog/bindings/audio.lm2#L32141)

  Get synchronizer internal resampling rate

  **Call shape [`symsync_rrrf_get_rate`](../../docs/core_catalog/bindings/audio.lm2#L32141):**

  ```lm2
  audio\dsp\liquid_dsp\symsync_rrrf_get_rate(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [symsync.proto.c:394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fsymsync.proto.c&lang=en#line-394)

  Source: [liquid.h:5524](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5524) · [liquid.h:5548](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5548)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e26323ca1c52e97b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: symsync_rrrf_get_rate](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5548)

- [`audio\dsp\symsync_rrrf_get_tau`](../../docs/core_catalog/bindings/audio.lm2#L32148)

  Return instantaneous fractional timing offset estimate

  **Call shape [`symsync_rrrf_get_tau`](../../docs/core_catalog/bindings/audio.lm2#L32148):**

  ```lm2
  audio\dsp\liquid_dsp\symsync_rrrf_get_tau(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [symsync.proto.c:388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fsymsync.proto.c&lang=en#line-388)

  Source: [liquid.h:5521](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5521) · [liquid.h:5548](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5548)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_029c58a2ab4063cb).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: symsync_rrrf_get_tau](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5548)

- [`audio\dsp\symsync_rrrf_is_locked`](../../docs/core_catalog/bindings/audio.lm2#L32167)

  Check the lock state of the symbol synchronizer's loop control, returning 1 if the object is locked, 0 if unlocked.

  **Call shape [`symsync_rrrf_is_locked`](../../docs/core_catalog/bindings/audio.lm2#L32167):**

  ```lm2
  audio\dsp\liquid_dsp\symsync_rrrf_is_locked(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [symsync.proto.c:332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fsymsync.proto.c&lang=en#line-332)

  Source: [liquid.h:5505](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5505) · [liquid.h:5548](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5548)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0ce4bb49de10eb2d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: symsync_rrrf_is_locked](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5548)

- [`audio\dsp\symsync_rrrf_lock`](../../docs/core_catalog/bindings/audio.lm2#L32174)

  Lock the symbol synchronizer's loop control

  **Call shape [`symsync_rrrf_lock`](../../docs/core_catalog/bindings/audio.lm2#L32174):**

  ```lm2
  audio\dsp\liquid_dsp\symsync_rrrf_lock(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [symsync.proto.c:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fsymsync.proto.c&lang=en#line-318)

  Source: [liquid.h:5499](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5499) · [liquid.h:5548](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5548)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0527c5bbbf301f92).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: symsync_rrrf_lock](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5548)

- [`audio\dsp\symsync_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L32181)

  Print symsync object's parameters to stdout

  **Call shape [`symsync_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L32181):**

  ```lm2
  audio\dsp\liquid_dsp\symsync_rrrf_print(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [symsync.proto.c:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fsymsync.proto.c&lang=en#line-289)

  Source: [liquid.h:5493](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5493) · [liquid.h:5548](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5548)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_093a7be7cc1c06fe).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: symsync_rrrf_print](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5548)

- [`audio\dsp\symsync_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L32188)

  Reset symsync internal state

  **Call shape [`symsync_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L32188):**

  ```lm2
  audio\dsp\liquid_dsp\symsync_rrrf_reset(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [symsync.proto.c:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fsymsync.proto.c&lang=en#line-297)

  Source: [liquid.h:5496](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5496) · [liquid.h:5548](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5548)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c728062f1862426d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: symsync_rrrf_reset](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5548)

- [`audio\dsp\symsync_rrrf_set_del`](../../docs/core_catalog/bindings/audio.lm2#L25275)

  Set synchronizer internal delta step size

  **Call shape [`symsync_rrrf_set_del`](../../docs/core_catalog/bindings/audio.lm2#L25275):**

  ```lm2
  audio\dsp\liquid_dsp\symsync_rrrf_set_del(input__q input__del)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [symsync.proto.c:415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fsymsync.proto.c&lang=en#line-415)

  Source: [liquid.h:5533](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5533) · [liquid.h:5548](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5548)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_72a4344ee8c98729).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: symsync_rrrf_set_del](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5548)

- [`audio\dsp\symsync_rrrf_set_lf_bw`](../../docs/core_catalog/bindings/audio.lm2#L25262)

  Set loop-filter bandwidth

  **Call shape [`symsync_rrrf_set_lf_bw`](../../docs/core_catalog/bindings/audio.lm2#L25262):**

  ```lm2
  audio\dsp\liquid_dsp\symsync_rrrf_set_lf_bw(input__q input__bt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [symsync.proto.c:358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fsymsync.proto.c&lang=en#line-358)

  Source: [liquid.h:5515](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5515) · [liquid.h:5548](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5548)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3932aa71c7d996b8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: symsync_rrrf_set_lf_bw](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5548)

- [`audio\dsp\symsync_rrrf_set_output_rate`](../../docs/core_catalog/bindings/audio.lm2#L25320)

  Set synchronizer output rate (samples/symbol)

  **Call shape [`symsync_rrrf_set_output_rate`](../../docs/core_catalog/bindings/audio.lm2#L25320):**

  ```lm2
  audio\dsp\liquid_dsp\symsync_rrrf_set_output_rate(input__q input__k_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [symsync.proto.c:340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fsymsync.proto.c&lang=en#line-340)

  Source: [liquid.h:5509](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5509) · [liquid.h:5548](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5548)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_14616d772e837ff8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: symsync_rrrf_set_output_rate](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5548)

- [`audio\dsp\symsync_rrrf_set_rate`](../../docs/core_catalog/bindings/audio.lm2#L25288)

  Set synchronizer internal resampling rate

  **Call shape [`symsync_rrrf_set_rate`](../../docs/core_catalog/bindings/audio.lm2#L25288):**

  ```lm2
  audio\dsp\liquid_dsp\symsync_rrrf_set_rate(input__q input__rate)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [symsync.proto.c:400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fsymsync.proto.c&lang=en#line-400)

  Source: [liquid.h:5527](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5527) · [liquid.h:5548](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5548)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d15905b96cc6e856).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: symsync_rrrf_set_rate](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5548)

- [`audio\dsp\symsync_rrrf_unlock`](../../docs/core_catalog/bindings/audio.lm2#L32195)

  Unlock the symbol synchronizer's loop control

  **Call shape [`symsync_rrrf_unlock`](../../docs/core_catalog/bindings/audio.lm2#L32195):**

  ```lm2
  audio\dsp\liquid_dsp\symsync_rrrf_unlock(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [symsync.proto.c:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fsymsync.proto.c&lang=en#line-325)

  Source: [liquid.h:5502](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5502) · [liquid.h:5548](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5548)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_55bd595eb52eaa11).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: symsync_rrrf_unlock](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5548)

<a id="family-dsp-symtrack"></a>
### Symbol tracking

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_ftype`, `_k`, `_m`, `_beta` | Prototype type; for pulse-shaping filters, `_k` is samples per symbol, `_m` delay in symbols, `_beta` roll-off, and `_dt`/`_mu` a fractional-sample offset. |
| `_ms` | Modulation scheme used for symbol tracking. |
| `_x`, `_nx`, `_y`, `_ny` | Input signal, length, output symbols and actual output count. |
| `_dphi`, `_phi`, `_bw` | Frequency/phase-error estimates and tracking-loop bandwidth. |

- [`audio\dsp\symtrack_cccf_adjust_frequency`](../../docs/core_catalog/bindings/audio.lm2#L25345)

  Adjust internal NCO by requested frequency

  **Call shape [`symtrack_cccf_adjust_frequency`](../../docs/core_catalog/bindings/audio.lm2#L25345):**

  ```lm2
  audio\dsp\liquid_dsp\symtrack_cccf_adjust_frequency(input__q input__dphi)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [symtrack.proto.c:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymtrack.proto.c&lang=en#line-292)

  Source: [liquid.h:7743](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7743) · [liquid.h:7792](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7792)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_51e988408dfa49cd).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: symtrack_cccf_adjust_frequency](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7792)

- [`audio\dsp\symtrack_cccf_adjust_phase`](../../docs/core_catalog/bindings/audio.lm2#L25357)

  Adjust internal NCO by requested phase

  **Call shape [`symtrack_cccf_adjust_phase`](../../docs/core_catalog/bindings/audio.lm2#L25357):**

  ```lm2
  audio\dsp\liquid_dsp\symtrack_cccf_adjust_phase(input__q input__phi)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [symtrack.proto.c:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymtrack.proto.c&lang=en#line-299)

  Source: [liquid.h:7749](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7749) · [liquid.h:7792](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7792)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d9344a52da7aeac5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: symtrack_cccf_adjust_phase](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7792)

- [`audio\dsp\symtrack_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L17114)

  Create symtrack object, specifying parameters for operation

  **Call shape [`symtrack_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L17114):**

  ```lm2
  audio\dsp\liquid_dsp\symtrack_cccf_create(input__ftype input__k input__m input__beta input__ms)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [symtrack.proto.c:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymtrack.proto.c&lang=en#line-88)

  Source: [liquid.h:7683](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7683) · [liquid.h:7792](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7792)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d58af8489784f09a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: symtrack_cccf_create](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7792)

- [`audio\dsp\symtrack_cccf_create_default`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b7992053410e7438)

  **Call form `symtrack_cccf_create_default`:** C99 f() does not establish the argument contract

  **C implementation:** [symtrack.proto.c:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymtrack.proto.c&lang=en#line-144)

  Source: [liquid.h:7792](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7792)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b7992053410e7438).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: symtrack_cccf_create_default](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7792)

- [`audio\dsp\symtrack_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L32235)

  Destroy symtrack object, freeing all internal memory

  **Call shape [`symtrack_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L32235):**

  ```lm2
  audio\dsp\liquid_dsp\symtrack_cccf_destroy(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [symtrack.proto.c:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymtrack.proto.c&lang=en#line-155)

  Source: [liquid.h:7704](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7704) · [liquid.h:7792](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7792)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_210edc8f91629e7e).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: symtrack_cccf_destroy](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7792)

- [`audio\dsp\symtrack_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L25387)

  Execute synchronizer on single input sample

  **Call shape [`symtrack_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L25387):**

  ```lm2
  audio\dsp\liquid_dsp\symtrack_cccf_execute(input__q input__x input__y input__ny)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [symtrack.proto.c:331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymtrack.proto.c&lang=en#line-331)

  Source: [liquid.h:7764](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7764) · [liquid.h:7792](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7792)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_18b5f9f9e3fdf486).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: symtrack_cccf_execute](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7792)

- [`audio\dsp\symtrack_cccf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L25406)

  execute synchronizer on input data array

  **Call shape [`symtrack_cccf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L25406):**

  ```lm2
  audio\dsp\liquid_dsp\symtrack_cccf_execute_block(input__q input__x input__nx input__y input__ny)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [symtrack.proto.c:409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymtrack.proto.c&lang=en#line-409)

  Source: [liquid.h:7774](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7774) · [liquid.h:7792](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7792)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_537aa08235911273).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: symtrack_cccf_execute_block](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7792)

- [`audio\dsp\symtrack_cccf_get_bandwidth`](../../docs/core_catalog/bindings/audio.lm2#L32217)

  Get symtrack internal bandwidth

  **Call shape [`symtrack_cccf_get_bandwidth`](../../docs/core_catalog/bindings/audio.lm2#L32217):**

  ```lm2
  audio\dsp\liquid_dsp\symtrack_cccf_get_bandwidth(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [symtrack.proto.c:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymtrack.proto.c&lang=en#line-286)

  Source: [liquid.h:7734](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7734) · [liquid.h:7792](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7792)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_30f0ce05a599554a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: symtrack_cccf_get_bandwidth](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7792)

- [`audio\dsp\symtrack_cccf_get_beta`](../../docs/core_catalog/bindings/audio.lm2#L32224)

  Get symtrack filter excess bandwidth factor

  **Call shape [`symtrack_cccf_get_beta`](../../docs/core_catalog/bindings/audio.lm2#L32224):**

  ```lm2
  audio\dsp\liquid_dsp\symtrack_cccf_get_beta(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [symtrack.proto.c:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymtrack.proto.c&lang=en#line-228)

  Source: [liquid.h:7722](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7722) · [liquid.h:7792](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7792)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_54eee20d4aeb28bd).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: symtrack_cccf_get_beta](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7792)

- [`audio\dsp\symtrack_cccf_get_ftype`](../../docs/core_catalog/bindings/audio.lm2#L32242)

  Get symtrack filter type

  **Call shape [`symtrack_cccf_get_ftype`](../../docs/core_catalog/bindings/audio.lm2#L32242):**

  ```lm2
  audio\dsp\liquid_dsp\symtrack_cccf_get_ftype(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [symtrack.proto.c:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymtrack.proto.c&lang=en#line-210)

  Source: [liquid.h:7713](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7713) · [liquid.h:7792](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7792)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_cb4d0e625ac7cd54).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: symtrack_cccf_get_ftype](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7792)

- [`audio\dsp\symtrack_cccf_get_k`](../../docs/core_catalog/bindings/audio.lm2#L32295)

  Get symtrack samples per symbol

  **Call shape [`symtrack_cccf_get_k`](../../docs/core_catalog/bindings/audio.lm2#L32295):**

  ```lm2
  audio\dsp\liquid_dsp\symtrack_cccf_get_k(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [symtrack.proto.c:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymtrack.proto.c&lang=en#line-216)

  Source: [liquid.h:7716](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7716) · [liquid.h:7792](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7792)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2c2734fc9d6bf3c6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: symtrack_cccf_get_k](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7792)

- [`audio\dsp\symtrack_cccf_get_m`](../../docs/core_catalog/bindings/audio.lm2#L32302)

  Get symtrack filter semi-length [symbols]

  **Call shape [`symtrack_cccf_get_m`](../../docs/core_catalog/bindings/audio.lm2#L32302):**

  ```lm2
  audio\dsp\liquid_dsp\symtrack_cccf_get_m(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [symtrack.proto.c:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymtrack.proto.c&lang=en#line-222)

  Source: [liquid.h:7719](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7719) · [liquid.h:7792](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7792)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_eaac7b157095ed4c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: symtrack_cccf_get_m](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7792)

- [`audio\dsp\symtrack_cccf_get_modscheme`](../../docs/core_catalog/bindings/audio.lm2#L32249)

  Get symtrack modulation scheme

  **Call shape [`symtrack_cccf_get_modscheme`](../../docs/core_catalog/bindings/audio.lm2#L32249):**

  ```lm2
  audio\dsp\liquid_dsp\symtrack_cccf_get_modscheme(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [symtrack.proto.c:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymtrack.proto.c&lang=en#line-234)

  Source: [liquid.h:7725](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7725) · [liquid.h:7792](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7792)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_86ed11983e9a95f2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: symtrack_cccf_get_modscheme](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7792)

- [`audio\dsp\symtrack_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L32256)

  Print symtrack object's parameters

  **Call shape [`symtrack_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L32256):**

  ```lm2
  audio\dsp\liquid_dsp\symtrack_cccf_print(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [symtrack.proto.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymtrack.proto.c&lang=en#line-170)

  Source: [liquid.h:7707](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7707) · [liquid.h:7792](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7792)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5e25144eab215c52).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: symtrack_cccf_print](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7792)

- [`audio\dsp\symtrack_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L32263)

  Reset symtrack internal state

  **Call shape [`symtrack_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L32263):**

  ```lm2
  audio\dsp\liquid_dsp\symtrack_cccf_reset(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [symtrack.proto.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymtrack.proto.c&lang=en#line-194)

  Source: [liquid.h:7710](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7710) · [liquid.h:7792](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7792)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6e84ea6524921331).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: symtrack_cccf_reset](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7792)

- [`audio\dsp\symtrack_cccf_set_bandwidth`](../../docs/core_catalog/bindings/audio.lm2#L25333)

  Set symtrack internal bandwidth

  **Call shape [`symtrack_cccf_set_bandwidth`](../../docs/core_catalog/bindings/audio.lm2#L25333):**

  ```lm2
  audio\dsp\liquid_dsp\symtrack_cccf_set_bandwidth(input__q input__bw)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [symtrack.proto.c:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymtrack.proto.c&lang=en#line-256)

  Source: [liquid.h:7737](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7737) · [liquid.h:7792](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7792)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_239d926b047aecdf).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: symtrack_cccf_set_bandwidth](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7792)

- [`audio\dsp\symtrack_cccf_set_eq_cm`](../../docs/core_catalog/bindings/audio.lm2#L32270)

  Set symtrack equalization strategy to constant modulus (default)

  **Call shape [`symtrack_cccf_set_eq_cm`](../../docs/core_catalog/bindings/audio.lm2#L32270):**

  ```lm2
  audio\dsp\liquid_dsp\symtrack_cccf_set_eq_cm(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [symtrack.proto.c:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymtrack.proto.c&lang=en#line-306)

  Source: [liquid.h:7755](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7755) · [liquid.h:7792](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7792)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b308517de9d115ab).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: symtrack_cccf_set_eq_cm](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7792)

- [`audio\dsp\symtrack_cccf_set_eq_dd`](../../docs/core_catalog/bindings/audio.lm2#L32277)

  Set symtrack equalization strategy to decision directed

  **Call shape [`symtrack_cccf_set_eq_dd`](../../docs/core_catalog/bindings/audio.lm2#L32277):**

  ```lm2
  audio\dsp\liquid_dsp\symtrack_cccf_set_eq_dd(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [symtrack.proto.c:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymtrack.proto.c&lang=en#line-313)

  Source: [liquid.h:7758](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7758) · [liquid.h:7792](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7792)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_8f454fc2eda98aaf).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: symtrack_cccf_set_eq_dd](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7792)

- [`audio\dsp\symtrack_cccf_set_eq_off`](../../docs/core_catalog/bindings/audio.lm2#L32284)

  Disable symtrack equalization

  **Call shape [`symtrack_cccf_set_eq_off`](../../docs/core_catalog/bindings/audio.lm2#L32284):**

  ```lm2
  audio\dsp\liquid_dsp\symtrack_cccf_set_eq_off(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [symtrack.proto.c:320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymtrack.proto.c&lang=en#line-320)

  Source: [liquid.h:7761](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7761) · [liquid.h:7792](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7792)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6d016bce7e8bf763).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: symtrack_cccf_set_eq_off](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7792)

- [`audio\dsp\symtrack_cccf_set_modscheme`](../../docs/core_catalog/bindings/audio.lm2#L25370)

  Set symtrack modulation scheme

  **Call shape [`symtrack_cccf_set_modscheme`](../../docs/core_catalog/bindings/audio.lm2#L25370):**

  ```lm2
  audio\dsp\liquid_dsp\symtrack_cccf_set_modscheme(input__q input__ms)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [symtrack.proto.c:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymtrack.proto.c&lang=en#line-240)

  Source: [liquid.h:7728](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7728) · [liquid.h:7792](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7792)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9c235ae11dd7bdf6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: symtrack_cccf_set_modscheme](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7792)

- [`audio\dsp\symtrack_rrrf_adjust_frequency`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_013eedb0f79a86bb)

  Adjust internal NCO by requested frequency

  **Call form `symtrack_rrrf_adjust_frequency`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

  Source: [liquid.h:7743](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7743) · [liquid.h:7786](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7786)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_013eedb0f79a86bb).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: symtrack_rrrf_adjust_frequency](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7786)

- [`audio\dsp\symtrack_rrrf_adjust_phase`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2c540e890fb3a738)

  Adjust internal NCO by requested phase

  **Call form `symtrack_rrrf_adjust_phase`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

  Source: [liquid.h:7749](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7749) · [liquid.h:7786](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7786)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2c540e890fb3a738).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: symtrack_rrrf_adjust_phase](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7786)

- [`audio\dsp\symtrack_rrrf_create`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b1b5ec780ece677c)

  Create symtrack object, specifying parameters for operation

  **Call form `symtrack_rrrf_create`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

  Source: [liquid.h:7683](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7683) · [liquid.h:7786](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7786)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b1b5ec780ece677c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: symtrack_rrrf_create](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7786)

- [`audio\dsp\symtrack_rrrf_create_default`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f190add9301b3fa2)

  **Call form `symtrack_rrrf_create_default`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build; C99 f() does not establish the argument contract

  Source: [liquid.h:7786](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7786)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f190add9301b3fa2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: symtrack_rrrf_create_default](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7786)

- [`audio\dsp\symtrack_rrrf_destroy`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_03c689bd644b2f4e)

  Destroy symtrack object, freeing all internal memory

  **Call form `symtrack_rrrf_destroy`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

  Source: [liquid.h:7704](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7704) · [liquid.h:7786](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7786)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_03c689bd644b2f4e).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: symtrack_rrrf_destroy](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7786)

- [`audio\dsp\symtrack_rrrf_execute`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f228807633edba96)

  Execute synchronizer on single input sample

  **Call form `symtrack_rrrf_execute`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

  Source: [liquid.h:7764](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7764) · [liquid.h:7786](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7786)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f228807633edba96).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: symtrack_rrrf_execute](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7786)

- [`audio\dsp\symtrack_rrrf_execute_block`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_32d68101cf100a11)

  execute synchronizer on input data array

  **Call form `symtrack_rrrf_execute_block`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

  Source: [liquid.h:7774](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7774) · [liquid.h:7786](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7786)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_32d68101cf100a11).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: symtrack_rrrf_execute_block](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7786)

- [`audio\dsp\symtrack_rrrf_get_bandwidth`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_dfa33606af8d558f)

  Get symtrack internal bandwidth

  **Call form `symtrack_rrrf_get_bandwidth`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

  Source: [liquid.h:7734](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7734) · [liquid.h:7786](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7786)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_dfa33606af8d558f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: symtrack_rrrf_get_bandwidth](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7786)

- [`audio\dsp\symtrack_rrrf_get_beta`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_eec915961345aa5c)

  Get symtrack filter excess bandwidth factor

  **Call form `symtrack_rrrf_get_beta`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

  Source: [liquid.h:7722](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7722) · [liquid.h:7786](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7786)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_eec915961345aa5c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: symtrack_rrrf_get_beta](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7786)

- [`audio\dsp\symtrack_rrrf_get_ftype`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c035ff596806c80f)

  Get symtrack filter type

  **Call form `symtrack_rrrf_get_ftype`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

  Source: [liquid.h:7713](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7713) · [liquid.h:7786](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7786)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c035ff596806c80f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: symtrack_rrrf_get_ftype](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7786)

- [`audio\dsp\symtrack_rrrf_get_k`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0aaf2048b5696631)

  Get symtrack samples per symbol

  **Call form `symtrack_rrrf_get_k`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

  Source: [liquid.h:7716](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7716) · [liquid.h:7786](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7786)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0aaf2048b5696631).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: symtrack_rrrf_get_k](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7786)

- [`audio\dsp\symtrack_rrrf_get_m`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_645f6a76d355f107)

  Get symtrack filter semi-length [symbols]

  **Call form `symtrack_rrrf_get_m`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

  Source: [liquid.h:7719](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7719) · [liquid.h:7786](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7786)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_645f6a76d355f107).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: symtrack_rrrf_get_m](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7786)

- [`audio\dsp\symtrack_rrrf_get_modscheme`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_460c4778e9c95902)

  Get symtrack modulation scheme

  **Call form `symtrack_rrrf_get_modscheme`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

  Source: [liquid.h:7725](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7725) · [liquid.h:7786](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7786)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_460c4778e9c95902).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: symtrack_rrrf_get_modscheme](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7786)

- [`audio\dsp\symtrack_rrrf_print`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e889bd8411cbb7a0)

  Print symtrack object's parameters

  **Call form `symtrack_rrrf_print`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

  Source: [liquid.h:7707](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7707) · [liquid.h:7786](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7786)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e889bd8411cbb7a0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: symtrack_rrrf_print](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7786)

- [`audio\dsp\symtrack_rrrf_reset`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f3baf8bfc919497e)

  Reset symtrack internal state

  **Call form `symtrack_rrrf_reset`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

  Source: [liquid.h:7710](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7710) · [liquid.h:7786](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7786)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f3baf8bfc919497e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: symtrack_rrrf_reset](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7786)

- [`audio\dsp\symtrack_rrrf_set_bandwidth`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4744ad802839fb0b)

  Set symtrack internal bandwidth

  **Call form `symtrack_rrrf_set_bandwidth`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

  Source: [liquid.h:7737](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7737) · [liquid.h:7786](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7786)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4744ad802839fb0b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: symtrack_rrrf_set_bandwidth](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7786)

- [`audio\dsp\symtrack_rrrf_set_eq_cm`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5f9fe4faab3eb300)

  Set symtrack equalization strategy to constant modulus (default)

  **Call form `symtrack_rrrf_set_eq_cm`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

  Source: [liquid.h:7755](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7755) · [liquid.h:7786](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7786)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5f9fe4faab3eb300).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: symtrack_rrrf_set_eq_cm](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7786)

- [`audio\dsp\symtrack_rrrf_set_eq_dd`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_04187354ecb3ee8a)

  Set symtrack equalization strategy to decision directed

  **Call form `symtrack_rrrf_set_eq_dd`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

  Source: [liquid.h:7758](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7758) · [liquid.h:7786](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7786)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_04187354ecb3ee8a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: symtrack_rrrf_set_eq_dd](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7786)

- [`audio\dsp\symtrack_rrrf_set_eq_off`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3d53b22cc449aad5)

  Disable symtrack equalization

  **Call form `symtrack_rrrf_set_eq_off`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

  Source: [liquid.h:7761](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7761) · [liquid.h:7786](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7786)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3d53b22cc449aad5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: symtrack_rrrf_set_eq_off](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7786)

- [`audio\dsp\symtrack_rrrf_set_modscheme`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2bf56faadc73a478)

  Set symtrack modulation scheme

  **Call form `symtrack_rrrf_set_modscheme`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

  Source: [liquid.h:7728](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7728) · [liquid.h:7786](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7786)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2bf56faadc73a478).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: symtrack_rrrf_set_modscheme](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7786)

[All operator groups](../operators.en.md) · [Signal processing](audio-dsp.en.md)
