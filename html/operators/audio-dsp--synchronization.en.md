# Synchronization and channel estimation

Synchronization and channel estimation — the liquid-dsp library.

[All operator groups](../operators.en.md) · [Signal processing](audio-dsp.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `audio\dsp`.

Synchronization recovers symbol timing, frequency and phase from a received stream. Detectors locate a known sequence, equalizers compensate for a channel, and tracking objects update estimates as samples arrive.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| liquid-dsp | [Help](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lm2) · [Example](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#example) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L4768) | Streaming filters, modulation, resampling and signal-processing primitives. |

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

- [`audio\dsp\bpresync_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L22630)

  Create pre-demod synchronizer from external sequence

  **Call shape [`bpresync_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L22630):**

  ```lm2
  audio\dsp\liquid_dsp\bpresync_cccf_create(input__v input__n input__dphi_max input__m)
  ```

  **C implementation:** [bpresync.proto.c:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fbpresync.proto.c&lang=en#line-65)

  Source: [liquid.h:6954](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6954) · [LMX adapter: audio.lm2:22618](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22618) · [liquid.h:6994](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6994) · [LMX adapter: audio.lm2:22618](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22618)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b72b9486b19f72b7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6994 (liquid_dsp: bpresync_cccf_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6994) · [LMX adapter: audio.lm2:22618](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22618)

- [`audio\dsp\bpresync_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5429)

  Destroy pre-demod synchronizer, freeing all internal memory

  **Call shape [`bpresync_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5429):**

  ```lm2
  audio\dsp\liquid_dsp\bpresync_cccf_destroy(input__q)
  ```

  **C implementation:** [bpresync.proto.c:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fbpresync.proto.c&lang=en#line-120)

  Source: [liquid.h:6964](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6964) · [LMX adapter: audio.lm2:5423](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5423) · [liquid.h:6994](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6994) · [LMX adapter: audio.lm2:5423](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5423)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2630c8336d6e79b8).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6994 (liquid_dsp: bpresync_cccf_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6994) · [LMX adapter: audio.lm2:5423](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5423)

- [`audio\dsp\bpresync_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L11548)

  Correlate original sequence with internal input buffer

  **Call shape [`bpresync_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L11548):**

  ```lm2
  audio\dsp\liquid_dsp\bpresync_cccf_execute(input__q input__rxy input__dphi_hat)
  ```

  **C implementation:** [bpresync.proto.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fbpresync.proto.c&lang=en#line-179)

  Source: [liquid.h:6979](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6979) · [LMX adapter: audio.lm2:11538](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11538) · [liquid.h:6994](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6994) · [LMX adapter: audio.lm2:11538](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11538)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3859d2e19d7e1a17).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6994 (liquid_dsp: bpresync_cccf_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6994) · [LMX adapter: audio.lm2:11538](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11538)

- [`audio\dsp\bpresync_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L5435)

  Print pre-demod synchronizer internal state

  **Call shape [`bpresync_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L5435):**

  ```lm2
  audio\dsp\liquid_dsp\bpresync_cccf_print(input__q)
  ```

  **C implementation:** [bpresync.proto.c:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fbpresync.proto.c&lang=en#line-147)

  Source: [liquid.h:6967](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6967) · [LMX adapter: audio.lm2:5423](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5423) · [liquid.h:6994](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6994) · [LMX adapter: audio.lm2:5423](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5423)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5e83cd36f765b2c5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6994 (liquid_dsp: bpresync_cccf_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6994) · [LMX adapter: audio.lm2:5423](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5423)

- [`audio\dsp\bpresync_cccf_push`](../../docs/core_catalog/bindings/audio.lm2#L11533)

  Push input sample into pre-demod synchronizer

  **Call shape [`bpresync_cccf_push`](../../docs/core_catalog/bindings/audio.lm2#L11533):**

  ```lm2
  audio\dsp\liquid_dsp\bpresync_cccf_push(input__q input__x)
  ```

  **C implementation:** [bpresync.proto.c:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fbpresync.proto.c&lang=en#line-166)

  Source: [liquid.h:6973](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6973) · [LMX adapter: audio.lm2:11525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11525) · [liquid.h:6994](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6994) · [LMX adapter: audio.lm2:11525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11525)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_507a345f6a4d9f57).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6994 (liquid_dsp: bpresync_cccf_push)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6994) · [LMX adapter: audio.lm2:11525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11525)

- [`audio\dsp\bpresync_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L5441)

  Reset pre-demod synchronizer internal state

  **Call shape [`bpresync_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L5441):**

  ```lm2
  audio\dsp\liquid_dsp\bpresync_cccf_reset(input__q)
  ```

  **C implementation:** [bpresync.proto.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fbpresync.proto.c&lang=en#line-153)

  Source: [liquid.h:6970](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6970) · [LMX adapter: audio.lm2:5423](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5423) · [liquid.h:6994](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6994) · [LMX adapter: audio.lm2:5423](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5423)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_06828fabe3bb92ed).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6994 (liquid_dsp: bpresync_cccf_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6994) · [LMX adapter: audio.lm2:5423](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5423)

- [`audio\dsp\bsync_cccf_correlate`](../../docs/core_catalog/bindings/audio.lm2#L11617)

  Correlate input signal against internal sequence

  **Call shape [`bsync_cccf_correlate`](../../docs/core_catalog/bindings/audio.lm2#L11617):**

  ```lm2
  audio\dsp\liquid_dsp\bsync_cccf_correlate(input__q input__x input__y)
  ```

  **C implementation:** [bsync.proto.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fbsync.proto.c&lang=en#line-152)

  Source: [liquid.h:6914](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6914) · [LMX adapter: audio.lm2:11607](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11607) · [liquid.h:6932](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6932) · [LMX adapter: audio.lm2:11607](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11607)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b973f5655fb7f6db).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6932 (liquid_dsp: bsync_cccf_correlate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6932) · [LMX adapter: audio.lm2:11607](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11607)

- [`audio\dsp\bsync_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L26979)

  Create bsync object given an input correlation sequence

  **Call shape [`bsync_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L26979):**

  ```lm2
  audio\dsp\liquid_dsp\bsync_cccf_create(input__n input__v)
  ```

  **C implementation:** [bsync.proto.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fbsync.proto.c&lang=en#line-49)

  Source: [liquid.h:6894](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6894) · [LMX adapter: audio.lm2:26971](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26971) · [liquid.h:6932](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6932) · [LMX adapter: audio.lm2:26971](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26971)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6018f0e4133a1474).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6932 (liquid_dsp: bsync_cccf_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6932) · [LMX adapter: audio.lm2:26971](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26971)

- [`audio\dsp\bsync_cccf_create_msequence`](../../docs/core_catalog/bindings/audio.lm2#L32763)

  Create binary synchronizer from m-sequence

  **Call shape [`bsync_cccf_create_msequence`](../../docs/core_catalog/bindings/audio.lm2#L32763):**

  ```lm2
  audio\dsp\liquid_dsp\bsync_cccf_create_msequence(input__g input__k)
  ```

  **C implementation:** [bsync.proto.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fbsync.proto.c&lang=en#line-76)

  Source: [liquid.h:6900](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6900) · [LMX adapter: audio.lm2:32755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32755) · [liquid.h:6932](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6932) · [LMX adapter: audio.lm2:32755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32755)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e5a10e9af5f4b717).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6932 (liquid_dsp: bsync_cccf_create_msequence)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6932) · [LMX adapter: audio.lm2:32755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32755)

- [`audio\dsp\bsync_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5577)

  Destroy binary synchronizer object, freeing all internal memory

  **Call shape [`bsync_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5577):**

  ```lm2
  audio\dsp\liquid_dsp\bsync_cccf_destroy(input__q)
  ```

  **C implementation:** [bsync.proto.c:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fbsync.proto.c&lang=en#line-131)

  Source: [liquid.h:6906](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6906) · [LMX adapter: audio.lm2:5571](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5571) · [liquid.h:6932](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6932) · [LMX adapter: audio.lm2:5571](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5571)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_57945e8805010aef).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6932 (liquid_dsp: bsync_cccf_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6932) · [LMX adapter: audio.lm2:5571](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5571)

- [`audio\dsp\bsync_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L5583)

  Print object internals to stdout

  **Call shape [`bsync_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L5583):**

  ```lm2
  audio\dsp\liquid_dsp\bsync_cccf_print(input__q)
  ```

  **C implementation:** [bsync.proto.c:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fbsync.proto.c&lang=en#line-146)

  Source: [liquid.h:6910](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6910) · [LMX adapter: audio.lm2:5571](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5571) · [liquid.h:6932](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6932) · [LMX adapter: audio.lm2:5571](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5571)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_cb3d60da35f2dd92).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6932 (liquid_dsp: bsync_cccf_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6932) · [LMX adapter: audio.lm2:5571](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5571)

- [`audio\dsp\bsync_crcf_correlate`](../../docs/core_catalog/bindings/audio.lm2#L11632)

  Correlate input signal against internal sequence

  **Call shape [`bsync_crcf_correlate`](../../docs/core_catalog/bindings/audio.lm2#L11632):**

  ```lm2
  audio\dsp\liquid_dsp\bsync_crcf_correlate(input__q input__x input__y)
  ```

  **C implementation:** [bsync.proto.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fbsync.proto.c&lang=en#line-152)

  Source: [liquid.h:6914](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6914) · [LMX adapter: audio.lm2:11622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11622) · [liquid.h:6927](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6927) · [LMX adapter: audio.lm2:11622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11622)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0ff6be8c1fb60d54).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6927 (liquid_dsp: bsync_crcf_correlate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6927) · [LMX adapter: audio.lm2:11622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11622)

- [`audio\dsp\bsync_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L26697)

  Create bsync object given an input correlation sequence

  **Call shape [`bsync_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L26697):**

  ```lm2
  audio\dsp\liquid_dsp\bsync_crcf_create(input__n input__v)
  ```

  **C implementation:** [bsync.proto.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fbsync.proto.c&lang=en#line-49)

  Source: [liquid.h:6894](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6894) · [LMX adapter: audio.lm2:26689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26689) · [liquid.h:6927](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6927) · [LMX adapter: audio.lm2:26689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26689)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f3e07d049b77da36).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6927 (liquid_dsp: bsync_crcf_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6927) · [LMX adapter: audio.lm2:26689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26689)

- [`audio\dsp\bsync_crcf_create_msequence`](../../docs/core_catalog/bindings/audio.lm2#L32775)

  Create binary synchronizer from m-sequence

  **Call shape [`bsync_crcf_create_msequence`](../../docs/core_catalog/bindings/audio.lm2#L32775):**

  ```lm2
  audio\dsp\liquid_dsp\bsync_crcf_create_msequence(input__g input__k)
  ```

  **C implementation:** [bsync.proto.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fbsync.proto.c&lang=en#line-76)

  Source: [liquid.h:6900](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6900) · [LMX adapter: audio.lm2:32767](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32767) · [liquid.h:6927](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6927) · [LMX adapter: audio.lm2:32767](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32767)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_203d5a5b8ed5d3e8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6927 (liquid_dsp: bsync_crcf_create_msequence)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6927) · [LMX adapter: audio.lm2:32767](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32767)

- [`audio\dsp\bsync_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5604)

  Destroy binary synchronizer object, freeing all internal memory

  **Call shape [`bsync_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5604):**

  ```lm2
  audio\dsp\liquid_dsp\bsync_crcf_destroy(input__q)
  ```

  **C implementation:** [bsync.proto.c:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fbsync.proto.c&lang=en#line-131)

  Source: [liquid.h:6906](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6906) · [LMX adapter: audio.lm2:5598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5598) · [liquid.h:6927](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6927) · [LMX adapter: audio.lm2:5598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5598)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_8c415cc41eecaa37).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6927 (liquid_dsp: bsync_crcf_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6927) · [LMX adapter: audio.lm2:5598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5598)

- [`audio\dsp\bsync_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L5610)

  Print object internals to stdout

  **Call shape [`bsync_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L5610):**

  ```lm2
  audio\dsp\liquid_dsp\bsync_crcf_print(input__q)
  ```

  **C implementation:** [bsync.proto.c:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fbsync.proto.c&lang=en#line-146)

  Source: [liquid.h:6910](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6910) · [LMX adapter: audio.lm2:5598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5598) · [liquid.h:6927](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6927) · [LMX adapter: audio.lm2:5598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5598)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9f303c5d0a1db0d3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6927 (liquid_dsp: bsync_crcf_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6927) · [LMX adapter: audio.lm2:5598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5598)

- [`audio\dsp\bsync_rrrf_correlate`](../../docs/core_catalog/bindings/audio.lm2#L11647)

  Correlate input signal against internal sequence

  **Call shape [`bsync_rrrf_correlate`](../../docs/core_catalog/bindings/audio.lm2#L11647):**

  ```lm2
  audio\dsp\liquid_dsp\bsync_rrrf_correlate(input__q input__x input__y)
  ```

  **C implementation:** [bsync.proto.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fbsync.proto.c&lang=en#line-152)

  Source: [liquid.h:6914](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6914) · [LMX adapter: audio.lm2:11637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11637) · [liquid.h:6922](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6922) · [LMX adapter: audio.lm2:11637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11637)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c2cc6ec4d3306b5c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6922 (liquid_dsp: bsync_rrrf_correlate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6922) · [LMX adapter: audio.lm2:11637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11637)

- [`audio\dsp\bsync_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L26709)

  Create bsync object given an input correlation sequence

  **Call shape [`bsync_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L26709):**

  ```lm2
  audio\dsp\liquid_dsp\bsync_rrrf_create(input__n input__v)
  ```

  **C implementation:** [bsync.proto.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fbsync.proto.c&lang=en#line-49)

  Source: [liquid.h:6894](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6894) · [LMX adapter: audio.lm2:26701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26701) · [liquid.h:6922](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6922) · [LMX adapter: audio.lm2:26701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26701)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_39063e5ff6a5396b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6922 (liquid_dsp: bsync_rrrf_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6922) · [LMX adapter: audio.lm2:26701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26701)

- [`audio\dsp\bsync_rrrf_create_msequence`](../../docs/core_catalog/bindings/audio.lm2#L32787)

  Create binary synchronizer from m-sequence

  **Call shape [`bsync_rrrf_create_msequence`](../../docs/core_catalog/bindings/audio.lm2#L32787):**

  ```lm2
  audio\dsp\liquid_dsp\bsync_rrrf_create_msequence(input__g input__k)
  ```

  **C implementation:** [bsync.proto.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fbsync.proto.c&lang=en#line-76)

  Source: [liquid.h:6900](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6900) · [LMX adapter: audio.lm2:32779](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32779) · [liquid.h:6922](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6922) · [LMX adapter: audio.lm2:32779](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32779)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_902389296fac4691).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6922 (liquid_dsp: bsync_rrrf_create_msequence)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6922) · [LMX adapter: audio.lm2:32779](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32779)

- [`audio\dsp\bsync_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5631)

  Destroy binary synchronizer object, freeing all internal memory

  **Call shape [`bsync_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5631):**

  ```lm2
  audio\dsp\liquid_dsp\bsync_rrrf_destroy(input__q)
  ```

  **C implementation:** [bsync.proto.c:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fbsync.proto.c&lang=en#line-131)

  Source: [liquid.h:6906](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6906) · [LMX adapter: audio.lm2:5625](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5625) · [liquid.h:6922](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6922) · [LMX adapter: audio.lm2:5625](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5625)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_7f4c93fb0309ade5).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6922 (liquid_dsp: bsync_rrrf_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6922) · [LMX adapter: audio.lm2:5625](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5625)

- [`audio\dsp\bsync_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L5637)

  Print object internals to stdout

  **Call shape [`bsync_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L5637):**

  ```lm2
  audio\dsp\liquid_dsp\bsync_rrrf_print(input__q)
  ```

  **C implementation:** [bsync.proto.c:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fbsync.proto.c&lang=en#line-146)

  Source: [liquid.h:6910](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6910) · [LMX adapter: audio.lm2:5625](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5625) · [liquid.h:6922](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6922) · [LMX adapter: audio.lm2:5625](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5625)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_64f09c3a744d57f7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6922 (liquid_dsp: bsync_rrrf_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6922) · [LMX adapter: audio.lm2:5625](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5625)

- [`audio\dsp\detector_cccf_correlate`](../../docs/core_catalog/bindings/audio.lm2#L12176)

  Run sample through pre-demod detector's correlator. Returns '1' if signal was detected, '0' otherwise

  **Call shape [`detector_cccf_correlate`](../../docs/core_catalog/bindings/audio.lm2#L12176):**

  ```lm2
  audio\dsp\liquid_dsp\detector_cccf_correlate(input__q input__x input__tau_hat input__dphi_hat input__gamma_hat)
  ```

  **C implementation:** [detector_cccf.c:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fdetector_cccf.c&lang=en#line-245)

  Source: [liquid.h:7300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7300) · [LMX adapter: audio.lm2:12162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12162) · [liquid.h:7307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7307) · [LMX adapter: audio.lm2:12162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12162)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_8213f8410808fa26).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7307 (liquid_dsp: detector_cccf_correlate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7307) · [LMX adapter: audio.lm2:12162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12162)

- [`audio\dsp\detector_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L22596)

  create pre-demod detector

  **Call shape [`detector_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L22596):**

  ```lm2
  audio\dsp\liquid_dsp\detector_cccf_create(input__s input__n input__threshold input__dphi_max)
  ```

  **C implementation:** [detector_cccf.c:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fdetector_cccf.c&lang=en#line-108)

  Source: [liquid.h:7281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7281) · [LMX adapter: audio.lm2:22584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22584) · [liquid.h:7286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7286) · [LMX adapter: audio.lm2:22584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22584)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_321948f21bfcb401).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7286 (liquid_dsp: detector_cccf_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7286) · [LMX adapter: audio.lm2:22584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22584)

- [`audio\dsp\detector_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6312)

  destroy pre-demod detector object

  **Call shape [`detector_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6312):**

  ```lm2
  audio\dsp\liquid_dsp\detector_cccf_destroy(input__q)
  ```

  **C implementation:** [detector_cccf.c:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fdetector_cccf.c&lang=en#line-178)

  Source: [liquid.h:7291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7291) · [LMX adapter: audio.lm2:6307](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6307) · [liquid.h:7292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7292) · [LMX adapter: audio.lm2:6307](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6307)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f8d9721db756dff7).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7292 (liquid_dsp: detector_cccf_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7292) · [LMX adapter: audio.lm2:6307](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6307)

- [`audio\dsp\detector_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L6318)

  print pre-demod detector internal state

  **Call shape [`detector_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L6318):**

  ```lm2
  audio\dsp\liquid_dsp\detector_cccf_print(input__q)
  ```

  **C implementation:** [detector_cccf.c:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fdetector_cccf.c&lang=en#line-209)

  Source: [liquid.h:7294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7294) · [LMX adapter: audio.lm2:6307](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6307) · [liquid.h:7295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7295) · [LMX adapter: audio.lm2:6307](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6307)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9336e38f2b43437c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7295 (liquid_dsp: detector_cccf_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7295) · [LMX adapter: audio.lm2:6307](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6307)

- [`audio\dsp\detector_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L6324)

  reset pre-demod detector internal state

  **Call shape [`detector_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L6324):**

  ```lm2
  audio\dsp\liquid_dsp\detector_cccf_reset(input__q)
  ```

  **C implementation:** [detector_cccf.c:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fdetector_cccf.c&lang=en#line-219)

  Source: [liquid.h:7297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7297) · [LMX adapter: audio.lm2:6307](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6307) · [liquid.h:7298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7298) · [LMX adapter: audio.lm2:6307](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6307)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a3f7f96e32232d7d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7298 (liquid_dsp: detector_cccf_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7298) · [LMX adapter: audio.lm2:6307](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6307)

- [`audio\dsp\presync_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L22646)

  Create pre-demod synchronizer from external sequence

  **Call shape [`presync_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L22646):**

  ```lm2
  audio\dsp\liquid_dsp\presync_cccf_create(input__v input__n input__dphi_max input__m)
  ```

  **C implementation:** [presync.proto.c:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fpresync.proto.c&lang=en#line-65)

  Source: [liquid.h:6954](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6954) · [LMX adapter: audio.lm2:22634](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22634) · [liquid.h:6988](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6988) · [LMX adapter: audio.lm2:22634](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22634)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c5e5a9705bd2a591).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6988 (liquid_dsp: presync_cccf_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6988) · [LMX adapter: audio.lm2:22634](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22634)

- [`audio\dsp\presync_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L29774)

  Destroy pre-demod synchronizer, freeing all internal memory

  **Call shape [`presync_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L29774):**

  ```lm2
  audio\dsp\liquid_dsp\presync_cccf_destroy(input__q)
  ```

  **C implementation:** [presync.proto.c:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fpresync.proto.c&lang=en#line-122)

  Source: [liquid.h:6964](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6964) · [LMX adapter: audio.lm2:29768](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29768) · [liquid.h:6988](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6988) · [LMX adapter: audio.lm2:29768](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29768)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_49d1e75577c95638).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6988 (liquid_dsp: presync_cccf_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6988) · [LMX adapter: audio.lm2:29768](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29768)

- [`audio\dsp\presync_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L19173)

  Correlate original sequence with internal input buffer

  **Call shape [`presync_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L19173):**

  ```lm2
  audio\dsp\liquid_dsp\presync_cccf_execute(input__q input__rxy input__dphi_hat)
  ```

  **C implementation:** [presync.proto.c:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fpresync.proto.c&lang=en#line-178)

  Source: [liquid.h:6979](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6979) · [LMX adapter: audio.lm2:19163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19163) · [liquid.h:6988](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6988) · [LMX adapter: audio.lm2:19163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19163)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_575feaef4283d497).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6988 (liquid_dsp: presync_cccf_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6988) · [LMX adapter: audio.lm2:19163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19163)

- [`audio\dsp\presync_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L29780)

  Print pre-demod synchronizer internal state

  **Call shape [`presync_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L29780):**

  ```lm2
  audio\dsp\liquid_dsp\presync_cccf_print(input__q)
  ```

  **C implementation:** [presync.proto.c:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fpresync.proto.c&lang=en#line-149)

  Source: [liquid.h:6967](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6967) · [LMX adapter: audio.lm2:29768](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29768) · [liquid.h:6988](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6988) · [LMX adapter: audio.lm2:29768](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29768)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c871d0aa43433448).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6988 (liquid_dsp: presync_cccf_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6988) · [LMX adapter: audio.lm2:29768](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29768)

- [`audio\dsp\presync_cccf_push`](../../docs/core_catalog/bindings/audio.lm2#L19158)

  Push input sample into pre-demod synchronizer

  **Call shape [`presync_cccf_push`](../../docs/core_catalog/bindings/audio.lm2#L19158):**

  ```lm2
  audio\dsp\liquid_dsp\presync_cccf_push(input__q input__x)
  ```

  **C implementation:** [presync.proto.c:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fpresync.proto.c&lang=en#line-165)

  Source: [liquid.h:6973](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6973) · [LMX adapter: audio.lm2:19150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19150) · [liquid.h:6988](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6988) · [LMX adapter: audio.lm2:19150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19150)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0286fb99bbe588c9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6988 (liquid_dsp: presync_cccf_push)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6988) · [LMX adapter: audio.lm2:19150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19150)

- [`audio\dsp\presync_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L29786)

  Reset pre-demod synchronizer internal state

  **Call shape [`presync_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L29786):**

  ```lm2
  audio\dsp\liquid_dsp\presync_cccf_reset(input__q)
  ```

  **C implementation:** [presync.proto.c:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fpresync.proto.c&lang=en#line-155)

  Source: [liquid.h:6970](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6970) · [LMX adapter: audio.lm2:29768](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29768) · [liquid.h:6988](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6988) · [LMX adapter: audio.lm2:29768](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29768)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5cec560319d9be8a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6988 (liquid_dsp: presync_cccf_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6988) · [LMX adapter: audio.lm2:29768](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29768)

- [`audio\dsp\qdetector_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L29808)

  Copy object including all internal objects and state

  **Call shape [`qdetector_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L29808):**

  ```lm2
  audio\dsp\liquid_dsp\qdetector_cccf_copy(input__q)
  ```

  **C implementation:** [qdetector.proto.c:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdetector.proto.c&lang=en#line-267)

  Source: [liquid.h:7065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7065) · [LMX adapter: audio.lm2:29801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29801) · [liquid.h:7132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7132) · [LMX adapter: audio.lm2:29801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29801)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_329cff5881e56f92).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7132 (liquid_dsp: qdetector_cccf_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7132) · [LMX adapter: audio.lm2:29801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29801)

- [`audio\dsp\qdetector_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L22491)

  Create detector with generic sequence

  **Call shape [`qdetector_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L22491):**

  ```lm2
  audio\dsp\liquid_dsp\qdetector_cccf_create(input__s input__s_len)
  ```

  **C implementation:** [qdetector.proto.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdetector.proto.c&lang=en#line-83)

  Source: [liquid.h:7013](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7013) · [LMX adapter: audio.lm2:22483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22483) · [liquid.h:7132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7132) · [LMX adapter: audio.lm2:22483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22483)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c52f92d2ade75c8c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7132 (liquid_dsp: qdetector_cccf_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7132) · [LMX adapter: audio.lm2:22483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22483)

- [`audio\dsp\qdetector_cccf_create_linear`](../../docs/core_catalog/bindings/audio.lm2#L22667)

  Create detector from sequence of symbols using internal linear interpolator

  **Call shape [`qdetector_cccf_create_linear`](../../docs/core_catalog/bindings/audio.lm2#L22667):**

  ```lm2
  audio\dsp\liquid_dsp\qdetector_cccf_create_linear(input__sequence input__sequence_len input__ftype input__k input__m input__beta)
  ```

  **C implementation:** [qdetector.proto.c:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdetector.proto.c&lang=en#line-142)

  Source: [liquid.h:7019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7019) · [LMX adapter: audio.lm2:22651](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22651) · [liquid.h:7132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7132) · [LMX adapter: audio.lm2:22651](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22651)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_89c9c8e5079ef4dd).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7132 (liquid_dsp: qdetector_cccf_create_linear)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7132) · [LMX adapter: audio.lm2:22651](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22651)

- [`audio\dsp\qdetector_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L29883)

  Destroy synchronizer object and free all internal memory

  **Call shape [`qdetector_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L29883):**

  ```lm2
  audio\dsp\liquid_dsp\qdetector_cccf_destroy(input__q)
  ```

  **C implementation:** [qdetector.proto.c:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdetector.proto.c&lang=en#line-306)

  Source: [liquid.h:7068](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7068) · [LMX adapter: audio.lm2:29876](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29876) · [liquid.h:7132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7132) · [LMX adapter: audio.lm2:29876](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29876)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_fa0e7262efc165e3).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7132 (liquid_dsp: qdetector_cccf_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7132) · [LMX adapter: audio.lm2:29876](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29876)

- [`audio\dsp\qdetector_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L19228)

  run detector, looking for sequence; return pointer to aligned, buffered samples

  **Call shape [`qdetector_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L19228):**

  ```lm2
  audio\dsp\liquid_dsp\qdetector_cccf_execute(input__q input__x)
  ```

  **C implementation:** [qdetector.proto.c:352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdetector.proto.c&lang=en#line-352)

  Source: [liquid.h:7077](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7077) · [LMX adapter: audio.lm2:19219](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19219) · [liquid.h:7132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7132) · [LMX adapter: audio.lm2:19219](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19219)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0a1d56b57e8d92ea).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7132 (liquid_dsp: qdetector_cccf_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7132) · [LMX adapter: audio.lm2:19219](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19219)

- [`audio\dsp\qdetector_cccf_get_buf_len`](../../docs/core_catalog/bindings/audio.lm2#L29908)

  Get length of output buffer once detection occurs

  **Call shape [`qdetector_cccf_get_buf_len`](../../docs/core_catalog/bindings/audio.lm2#L29908):**

  ```lm2
  audio\dsp\liquid_dsp\qdetector_cccf_get_buf_len(input__q)
  ```

  **C implementation:** [qdetector.proto.c:449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdetector.proto.c&lang=en#line-449)

  Source: [liquid.h:7114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7114) · [LMX adapter: audio.lm2:29901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29901) · [liquid.h:7132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7132) · [LMX adapter: audio.lm2:29901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29901)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b4ab626edf6462b6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7132 (liquid_dsp: qdetector_cccf_get_buf_len)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7132) · [LMX adapter: audio.lm2:29901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29901)

- [`audio\dsp\qdetector_cccf_get_dphi`](../../docs/core_catalog/bindings/audio.lm2#L29830)

  Get carrier frequency offset estimate of detected frame

  **Call shape [`qdetector_cccf_get_dphi`](../../docs/core_catalog/bindings/audio.lm2#L29830):**

  ```lm2
  audio\dsp\liquid_dsp\qdetector_cccf_get_dphi(input__q)
  ```

  **C implementation:** [qdetector.proto.c:473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdetector.proto.c&lang=en#line-473)

  Source: [liquid.h:7126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7126) · [LMX adapter: audio.lm2:29823](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29823) · [liquid.h:7132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7132) · [LMX adapter: audio.lm2:29823](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29823)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_448c06d7a5d0cd4e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7132 (liquid_dsp: qdetector_cccf_get_dphi)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7132) · [LMX adapter: audio.lm2:29823](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29823)

- [`audio\dsp\qdetector_cccf_get_gamma`](../../docs/core_catalog/bindings/audio.lm2#L29837)

  Get channel gain of detected frame

  **Call shape [`qdetector_cccf_get_gamma`](../../docs/core_catalog/bindings/audio.lm2#L29837):**

  ```lm2
  audio\dsp\liquid_dsp\qdetector_cccf_get_gamma(input__q)
  ```

  **C implementation:** [qdetector.proto.c:467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdetector.proto.c&lang=en#line-467)

  Source: [liquid.h:7123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7123) · [LMX adapter: audio.lm2:29823](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29823) · [liquid.h:7132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7132) · [LMX adapter: audio.lm2:29823](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29823)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a0caef7aab2e14ba).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7132 (liquid_dsp: qdetector_cccf_get_gamma)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7132) · [LMX adapter: audio.lm2:29823](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29823)

- [`audio\dsp\qdetector_cccf_get_phi`](../../docs/core_catalog/bindings/audio.lm2#L29844)

  Get carrier phase offset estimate of detected frame

  **Call shape [`qdetector_cccf_get_phi`](../../docs/core_catalog/bindings/audio.lm2#L29844):**

  ```lm2
  audio\dsp\liquid_dsp\qdetector_cccf_get_phi(input__q)
  ```

  **C implementation:** [qdetector.proto.c:479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdetector.proto.c&lang=en#line-479)

  Source: [liquid.h:7129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7129) · [LMX adapter: audio.lm2:29823](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29823) · [liquid.h:7132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7132) · [LMX adapter: audio.lm2:29823](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29823)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_36519120f26b0abe).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7132 (liquid_dsp: qdetector_cccf_get_phi)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7132) · [LMX adapter: audio.lm2:29823](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29823)

- [`audio\dsp\qdetector_cccf_get_range`](../../docs/core_catalog/bindings/audio.lm2#L29851)

  Get carrier offset search range

  **Call shape [`qdetector_cccf_get_range`](../../docs/core_catalog/bindings/audio.lm2#L29851):**

  ```lm2
  audio\dsp\liquid_dsp\qdetector_cccf_get_range(input__q)
  ```

  **C implementation:** [qdetector.proto.c:398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdetector.proto.c&lang=en#line-398)

  Source: [liquid.h:7089](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7089) · [LMX adapter: audio.lm2:29823](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29823) · [liquid.h:7132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7132) · [LMX adapter: audio.lm2:29823](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29823)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2b13fe197638a4a4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7132 (liquid_dsp: qdetector_cccf_get_range)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7132) · [LMX adapter: audio.lm2:29823](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29823)

- [`audio\dsp\qdetector_cccf_get_rxy`](../../docs/core_catalog/bindings/audio.lm2#L29858)

  Get correlator output of detected frame

  **Call shape [`qdetector_cccf_get_rxy`](../../docs/core_catalog/bindings/audio.lm2#L29858):**

  ```lm2
  audio\dsp\liquid_dsp\qdetector_cccf_get_rxy(input__q)
  ```

  **C implementation:** [qdetector.proto.c:455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdetector.proto.c&lang=en#line-455)

  Source: [liquid.h:7117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7117) · [LMX adapter: audio.lm2:29823](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29823) · [liquid.h:7132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7132) · [LMX adapter: audio.lm2:29823](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29823)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_023a6cec69512fa3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7132 (liquid_dsp: qdetector_cccf_get_rxy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7132) · [LMX adapter: audio.lm2:29823](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29823)

- [`audio\dsp\qdetector_cccf_get_seq_len`](../../docs/core_catalog/bindings/audio.lm2#L29915)

  Get length of original sequence

  **Call shape [`qdetector_cccf_get_seq_len`](../../docs/core_catalog/bindings/audio.lm2#L29915):**

  ```lm2
  audio\dsp\liquid_dsp\qdetector_cccf_get_seq_len(input__q)
  ```

  **C implementation:** [qdetector.proto.c:437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdetector.proto.c&lang=en#line-437)

  Source: [liquid.h:7108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7108) · [LMX adapter: audio.lm2:29901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29901) · [liquid.h:7132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7132) · [LMX adapter: audio.lm2:29901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29901)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_562efd4a9c1ab5e0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7132 (liquid_dsp: qdetector_cccf_get_seq_len)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7132) · [LMX adapter: audio.lm2:29901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29901)

- [`audio\dsp\qdetector_cccf_get_sequence`](../../docs/core_catalog/bindings/audio.lm2#L29819)

  Get pointer to original sequence

  **Call shape [`qdetector_cccf_get_sequence`](../../docs/core_catalog/bindings/audio.lm2#L29819):**

  ```lm2
  audio\dsp\liquid_dsp\qdetector_cccf_get_sequence(input__q)
  ```

  **C implementation:** [qdetector.proto.c:443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdetector.proto.c&lang=en#line-443)

  Source: [liquid.h:7111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7111) · [LMX adapter: audio.lm2:29812](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29812) · [liquid.h:7132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7132) · [LMX adapter: audio.lm2:29812](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29812)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9e4d98a10d35cbfc).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7132 (liquid_dsp: qdetector_cccf_get_sequence)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7132) · [LMX adapter: audio.lm2:29812](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29812)

- [`audio\dsp\qdetector_cccf_get_tau`](../../docs/core_catalog/bindings/audio.lm2#L29865)

  Get fractional timing offset estimate of detected frame

  **Call shape [`qdetector_cccf_get_tau`](../../docs/core_catalog/bindings/audio.lm2#L29865):**

  ```lm2
  audio\dsp\liquid_dsp\qdetector_cccf_get_tau(input__q)
  ```

  **C implementation:** [qdetector.proto.c:461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdetector.proto.c&lang=en#line-461)

  Source: [liquid.h:7120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7120) · [LMX adapter: audio.lm2:29823](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29823) · [liquid.h:7132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7132) · [LMX adapter: audio.lm2:29823](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29823)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_66aab2f14ba3ca9e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7132 (liquid_dsp: qdetector_cccf_get_tau)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7132) · [LMX adapter: audio.lm2:29823](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29823)

- [`audio\dsp\qdetector_cccf_get_threshold`](../../docs/core_catalog/bindings/audio.lm2#L29872)

  get detection threshold

  **Call shape [`qdetector_cccf_get_threshold`](../../docs/core_catalog/bindings/audio.lm2#L29872):**

  ```lm2
  audio\dsp\liquid_dsp\qdetector_cccf_get_threshold(input__q)
  ```

  **C implementation:** [qdetector.proto.c:380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdetector.proto.c&lang=en#line-380)

  Source: [liquid.h:7081](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7081) · [LMX adapter: audio.lm2:29823](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29823) · [liquid.h:7132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7132) · [LMX adapter: audio.lm2:29823](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29823)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0d16cccacdcb137a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7132 (liquid_dsp: qdetector_cccf_get_threshold)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7132) · [LMX adapter: audio.lm2:29823](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29823)

- [`audio\dsp\qdetector_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L29890)

  Print synchronizer object information to stdout

  **Call shape [`qdetector_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L29890):**

  ```lm2
  audio\dsp\liquid_dsp\qdetector_cccf_print(input__q)
  ```

  **C implementation:** [qdetector.proto.c:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdetector.proto.c&lang=en#line-325)

  Source: [liquid.h:7074](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7074) · [LMX adapter: audio.lm2:29876](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29876) · [liquid.h:7132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7132) · [LMX adapter: audio.lm2:29876](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29876)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_82601babd4ec3e42).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7132 (liquid_dsp: qdetector_cccf_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7132) · [LMX adapter: audio.lm2:29876](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29876)

- [`audio\dsp\qdetector_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L29897)

  Reset synchronizer object's internal buffer

  **Call shape [`qdetector_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L29897):**

  ```lm2
  audio\dsp\liquid_dsp\qdetector_cccf_reset(input__q)
  ```

  **C implementation:** [qdetector.proto.c:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdetector.proto.c&lang=en#line-338)

  Source: [liquid.h:7071](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7071) · [LMX adapter: audio.lm2:29876](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29876) · [liquid.h:7132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7132) · [LMX adapter: audio.lm2:29876](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29876)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_30421fd1015e7ddf).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7132 (liquid_dsp: qdetector_cccf_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7132) · [LMX adapter: audio.lm2:29876](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29876)

- [`audio\dsp\qdetector_cccf_set_range`](../../docs/core_catalog/bindings/audio.lm2#L19188)

  Set carrier offset search range; note that the larger this value is, the more clock cycles execute() will require. This value is actually a percentage of the input sample rate: fmax = 2 * pi * _dphi_max/Fs relative to sample rate [radians/sample]

  **Call shape [`qdetector_cccf_set_range`](../../docs/core_catalog/bindings/audio.lm2#L19188):**

  ```lm2
  audio\dsp\liquid_dsp\qdetector_cccf_set_range(input__q input__dphi_max)
  ```

  **C implementation:** [qdetector.proto.c:404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdetector.proto.c&lang=en#line-404)

  Source: [liquid.h:7092](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7092) · [LMX adapter: audio.lm2:19178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19178) · [liquid.h:7132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7132) · [LMX adapter: audio.lm2:19178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19178)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c5eb626418125c19).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7132 (liquid_dsp: qdetector_cccf_set_range)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7132) · [LMX adapter: audio.lm2:19178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19178)

- [`audio\dsp\qdetector_cccf_set_range_index`](../../docs/core_catalog/bindings/audio.lm2#L19214)

  Set carrier offset search range based on the FFT offset index 0 <= _index_max < sequence_len

  **Call shape [`qdetector_cccf_set_range_index`](../../docs/core_catalog/bindings/audio.lm2#L19214):**

  ```lm2
  audio\dsp\liquid_dsp\qdetector_cccf_set_range_index(input__q input__index_max)
  ```

  **C implementation:** [qdetector.proto.c:419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdetector.proto.c&lang=en#line-419)

  Source: [liquid.h:7101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7101) · [LMX adapter: audio.lm2:19206](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19206) · [liquid.h:7132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7132) · [LMX adapter: audio.lm2:19206](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19206)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_8ce278c1bb49bb45).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7132 (liquid_dsp: qdetector_cccf_set_range_index)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7132) · [LMX adapter: audio.lm2:19206](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19206)

- [`audio\dsp\qdetector_cccf_set_threshold`](../../docs/core_catalog/bindings/audio.lm2#L19201)

  Set detection threshold (should be between 0 and 1, good starting point is 0.5)

  **Call shape [`qdetector_cccf_set_threshold`](../../docs/core_catalog/bindings/audio.lm2#L19201):**

  ```lm2
  audio\dsp\liquid_dsp\qdetector_cccf_set_threshold(input__q input__threshold)
  ```

  **C implementation:** [qdetector.proto.c:386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdetector.proto.c&lang=en#line-386)

  Source: [liquid.h:7084](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7084) · [LMX adapter: audio.lm2:19192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19192) · [liquid.h:7132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7132) · [LMX adapter: audio.lm2:19192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19192)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_144cdf83e0b23ef0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7132 (liquid_dsp: qdetector_cccf_set_threshold)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7132) · [LMX adapter: audio.lm2:19192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19192)

- [`audio\dsp\qdsync_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L29937)

  Copy object recursively including all internal objects and state

  **Call shape [`qdsync_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L29937):**

  ```lm2
  audio\dsp\liquid_dsp\qdsync_cccf_copy(input__q)
  ```

  **C implementation:** [qdsync.proto.c:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdsync.proto.c&lang=en#line-158)

  Source: [liquid.h:7201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7201) · [LMX adapter: audio.lm2:29930](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29930) · [liquid.h:7270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7270) · [LMX adapter: audio.lm2:29930](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29930)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e55ed936a38cd1e7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7270 (liquid_dsp: qdsync_cccf_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7270) · [LMX adapter: audio.lm2:29930](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29930)

- [`audio\dsp\qdsync_cccf_create_linear`](../../docs/core_catalog/bindings/audio.lm2#L22692)

  create detector with generic sequence

  **Call shape [`qdsync_cccf_create_linear`](../../docs/core_catalog/bindings/audio.lm2#L22692):**

  ```lm2
  audio\dsp\liquid_dsp\qdsync_cccf_create_linear(input__s input__s_len input__ftype input__k input__m input__beta input__callback input__context)
  ```

  **C implementation:** [qdsync.proto.c:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdsync.proto.c&lang=en#line-116)

  Source: [liquid.h:7159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7159) · [LMX adapter: audio.lm2:22672](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22672) · [liquid.h:7270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7270) · [LMX adapter: audio.lm2:22672](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22672)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_570dad119e72ff93).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7270 (liquid_dsp: qdsync_cccf_create_linear)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7270) · [LMX adapter: audio.lm2:22672](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22672)

- [`audio\dsp\qdsync_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L30012)

  Destroy synchronizer object and free all internal memory

  **Call shape [`qdsync_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L30012):**

  ```lm2
  audio\dsp\liquid_dsp\qdsync_cccf_destroy(input__q)
  ```

  **C implementation:** [qdsync.proto.c:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdsync.proto.c&lang=en#line-184)

  Source: [liquid.h:7204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7204) · [LMX adapter: audio.lm2:30005](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30005) · [liquid.h:7270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7270) · [LMX adapter: audio.lm2:30005](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30005)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f472d0f98c4874b9).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7270 (liquid_dsp: qdsync_cccf_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7270) · [LMX adapter: audio.lm2:30005](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30005)

- [`audio\dsp\qdsync_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L19299)

  execute block of samples

  **Call shape [`qdsync_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L19299):**

  ```lm2
  audio\dsp\liquid_dsp\qdsync_cccf_execute(input__q input__buf input__buf_len)
  ```

  **C implementation:** [qdsync.proto.c:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdsync.proto.c&lang=en#line-303)

  Source: [liquid.h:7241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7241) · [LMX adapter: audio.lm2:19288](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19288) · [liquid.h:7270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7270) · [LMX adapter: audio.lm2:19288](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19288)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_67afc407811c1721).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7270 (liquid_dsp: qdsync_cccf_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7270) · [LMX adapter: audio.lm2:19288](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19288)

- [`audio\dsp\qdsync_cccf_get_dphi`](../../docs/core_catalog/bindings/audio.lm2#L29959)

  Get synchronizer frequency offset estimate after frame was detected

  **Call shape [`qdsync_cccf_get_dphi`](../../docs/core_catalog/bindings/audio.lm2#L29959):**

  ```lm2
  audio\dsp\liquid_dsp\qdsync_cccf_get_dphi(input__q)
  ```

  **C implementation:** [qdsync.proto.c:361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdsync.proto.c&lang=en#line-361)

  Source: [liquid.h:7264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7264) · [LMX adapter: audio.lm2:29952](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29952) · [liquid.h:7270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7270) · [LMX adapter: audio.lm2:29952](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29952)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_75c6ffe48c7d7373).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7270 (liquid_dsp: qdsync_cccf_get_dphi)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7270) · [LMX adapter: audio.lm2:29952](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29952)

- [`audio\dsp\qdsync_cccf_get_gamma`](../../docs/core_catalog/bindings/audio.lm2#L29966)

  Get synchronizer channel gain after frame was detected

  **Call shape [`qdsync_cccf_get_gamma`](../../docs/core_catalog/bindings/audio.lm2#L29966):**

  ```lm2
  audio\dsp\liquid_dsp\qdsync_cccf_get_gamma(input__q)
  ```

  **C implementation:** [qdsync.proto.c:355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdsync.proto.c&lang=en#line-355)

  Source: [liquid.h:7261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7261) · [LMX adapter: audio.lm2:29952](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29952) · [liquid.h:7270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7270) · [LMX adapter: audio.lm2:29952](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29952)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6cfcbb4cd6549adb).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7270 (liquid_dsp: qdsync_cccf_get_gamma)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7270) · [LMX adapter: audio.lm2:29952](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29952)

- [`audio\dsp\qdsync_cccf_get_phi`](../../docs/core_catalog/bindings/audio.lm2#L29973)

  Get synchronizer phase offset estimate after frame was detected

  **Call shape [`qdsync_cccf_get_phi`](../../docs/core_catalog/bindings/audio.lm2#L29973):**

  ```lm2
  audio\dsp\liquid_dsp\qdsync_cccf_get_phi(input__q)
  ```

  **C implementation:** [qdsync.proto.c:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdsync.proto.c&lang=en#line-367)

  Source: [liquid.h:7267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7267) · [LMX adapter: audio.lm2:29952](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29952) · [liquid.h:7270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7270) · [LMX adapter: audio.lm2:29952](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29952)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_fb8d04912662de16).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7270 (liquid_dsp: qdsync_cccf_get_phi)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7270) · [LMX adapter: audio.lm2:29952](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29952)

- [`audio\dsp\qdsync_cccf_get_range`](../../docs/core_catalog/bindings/audio.lm2#L29980)

  Get carrier offset search range

  **Call shape [`qdsync_cccf_get_range`](../../docs/core_catalog/bindings/audio.lm2#L29980):**

  ```lm2
  audio\dsp\liquid_dsp\qdsync_cccf_get_range(input__q)
  ```

  **C implementation:** [qdsync.proto.c:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdsync.proto.c&lang=en#line-235)

  Source: [liquid.h:7223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7223) · [LMX adapter: audio.lm2:29952](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29952) · [liquid.h:7270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7270) · [LMX adapter: audio.lm2:29952](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29952)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_70bef32bd911f750).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7270 (liquid_dsp: qdsync_cccf_get_range)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7270) · [LMX adapter: audio.lm2:29952](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29952)

- [`audio\dsp\qdsync_cccf_get_rxy`](../../docs/core_catalog/bindings/audio.lm2#L29987)

  Get synchronizer correlator output after frame was detected

  **Call shape [`qdsync_cccf_get_rxy`](../../docs/core_catalog/bindings/audio.lm2#L29987):**

  ```lm2
  audio\dsp\liquid_dsp\qdsync_cccf_get_rxy(input__q)
  ```

  **C implementation:** [qdsync.proto.c:343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdsync.proto.c&lang=en#line-343)

  Source: [liquid.h:7255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7255) · [LMX adapter: audio.lm2:29952](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29952) · [liquid.h:7270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7270) · [LMX adapter: audio.lm2:29952](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29952)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_423bbf2bbbd4cb67).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7270 (liquid_dsp: qdsync_cccf_get_rxy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7270) · [LMX adapter: audio.lm2:29952](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29952)

- [`audio\dsp\qdsync_cccf_get_seq_len`](../../docs/core_catalog/bindings/audio.lm2#L30051)

  Get length of original sequence

  **Call shape [`qdsync_cccf_get_seq_len`](../../docs/core_catalog/bindings/audio.lm2#L30051):**

  ```lm2
  audio\dsp\liquid_dsp\qdsync_cccf_get_seq_len(input__q)
  ```

  <a id="worked-capi_b8d7d3c32e0f6b9e"></a>
  **LMX example · `qdsync_cccf_get_seq_len`**

  Compare the result of `qdsync_cccf_get_seq_len` with a threshold of 16, including the boundary.

  ```lm2
  uint: measured := audio\dsp\liquid_dsp\qdsync_cccf_get_seq_len(_q)
  int: atLeast16 := measured >= 16
  ```

  The test is false for 15 and true for 16. The measured value remains available.

  **C implementation:** [qdsync.proto.c:331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdsync.proto.c&lang=en#line-331)

  Source: [liquid.h:7249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7249) · [LMX adapter: audio.lm2:30044](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30044) · [liquid.h:7270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7270) · [LMX adapter: audio.lm2:30044](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30044)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b8d7d3c32e0f6b9e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7270 (liquid_dsp: qdsync_cccf_get_seq_len)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7270) · [LMX adapter: audio.lm2:30044](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30044)

- [`audio\dsp\qdsync_cccf_get_sequence`](../../docs/core_catalog/bindings/audio.lm2#L29948)

  Get pointer to original sequence

  **Call shape [`qdsync_cccf_get_sequence`](../../docs/core_catalog/bindings/audio.lm2#L29948):**

  ```lm2
  audio\dsp\liquid_dsp\qdsync_cccf_get_sequence(input__q)
  ```

  **C implementation:** [qdsync.proto.c:337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdsync.proto.c&lang=en#line-337)

  Source: [liquid.h:7252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7252) · [LMX adapter: audio.lm2:29941](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29941) · [liquid.h:7270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7270) · [LMX adapter: audio.lm2:29941](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29941)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b1dfbf4fbe177359).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7270 (liquid_dsp: qdsync_cccf_get_sequence)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7270) · [LMX adapter: audio.lm2:29941](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29941)

- [`audio\dsp\qdsync_cccf_get_tau`](../../docs/core_catalog/bindings/audio.lm2#L29994)

  Get synchronizer fractional timing offset after frame was detected

  **Call shape [`qdsync_cccf_get_tau`](../../docs/core_catalog/bindings/audio.lm2#L29994):**

  ```lm2
  audio\dsp\liquid_dsp\qdsync_cccf_get_tau(input__q)
  ```

  **C implementation:** [qdsync.proto.c:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdsync.proto.c&lang=en#line-349)

  Source: [liquid.h:7258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7258) · [LMX adapter: audio.lm2:29952](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29952) · [liquid.h:7270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7270) · [LMX adapter: audio.lm2:29952](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29952)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_aa15db59a97ffce5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7270 (liquid_dsp: qdsync_cccf_get_tau)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7270) · [LMX adapter: audio.lm2:29952](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29952)

- [`audio\dsp\qdsync_cccf_get_threshold`](../../docs/core_catalog/bindings/audio.lm2#L30001)

  Get detection threshold

  **Call shape [`qdsync_cccf_get_threshold`](../../docs/core_catalog/bindings/audio.lm2#L30001):**

  ```lm2
  audio\dsp\liquid_dsp\qdsync_cccf_get_threshold(input__q)
  ```

  **C implementation:** [qdsync.proto.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdsync.proto.c&lang=en#line-223)

  Source: [liquid.h:7216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7216) · [LMX adapter: audio.lm2:29952](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29952) · [liquid.h:7270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7270) · [LMX adapter: audio.lm2:29952](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29952)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d6bab1f3d2e9a33b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7270 (liquid_dsp: qdsync_cccf_get_threshold)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7270) · [LMX adapter: audio.lm2:29952](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29952)

- [`audio\dsp\qdsync_cccf_is_detected`](../../docs/core_catalog/bindings/audio.lm2#L30019)

  Return flag indicating if sequence has been detected or not

  **Call shape [`qdsync_cccf_is_detected`](../../docs/core_catalog/bindings/audio.lm2#L30019):**

  ```lm2
  audio\dsp\liquid_dsp\qdsync_cccf_is_detected(input__q)
  ```

  **C implementation:** [qdsync.proto.c:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdsync.proto.c&lang=en#line-217)

  Source: [liquid.h:7213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7213) · [LMX adapter: audio.lm2:30005](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30005) · [liquid.h:7270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7270) · [LMX adapter: audio.lm2:30005](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30005)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9c2230f69cc49fde).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7270 (liquid_dsp: qdsync_cccf_is_detected)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7270) · [LMX adapter: audio.lm2:30005](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30005)

- [`audio\dsp\qdsync_cccf_is_open`](../../docs/core_catalog/bindings/audio.lm2#L30026)

  Return flag indicating if synchronizer actively running.

  **Call shape [`qdsync_cccf_is_open`](../../docs/core_catalog/bindings/audio.lm2#L30026):**

  ```lm2
  audio\dsp\liquid_dsp\qdsync_cccf_is_open(input__q)
  ```

  **C implementation:** [qdsync.proto.c:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdsync.proto.c&lang=en#line-325)

  Source: [liquid.h:7246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7246) · [LMX adapter: audio.lm2:30005](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30005) · [liquid.h:7270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7270) · [LMX adapter: audio.lm2:30005](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30005)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f2f5a3c454e69ecb).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7270 (liquid_dsp: qdsync_cccf_is_open)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7270) · [LMX adapter: audio.lm2:30005](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30005)

- [`audio\dsp\qdsync_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L30033)

  Print synchronizer object information to stdout

  **Call shape [`qdsync_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L30033):**

  ```lm2
  audio\dsp\liquid_dsp\qdsync_cccf_print(input__q)
  ```

  **C implementation:** [qdsync.proto.c:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdsync.proto.c&lang=en#line-209)

  Source: [liquid.h:7210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7210) · [LMX adapter: audio.lm2:30005](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30005) · [liquid.h:7270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7270) · [LMX adapter: audio.lm2:30005](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30005)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f43d6e8ff03c640d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7270 (liquid_dsp: qdsync_cccf_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7270) · [LMX adapter: audio.lm2:30005](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30005)

- [`audio\dsp\qdsync_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L30040)

  Reset synchronizer object's internal buffer

  **Call shape [`qdsync_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L30040):**

  ```lm2
  audio\dsp\liquid_dsp\qdsync_cccf_reset(input__q)
  ```

  **C implementation:** [qdsync.proto.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdsync.proto.c&lang=en#line-199)

  Source: [liquid.h:7207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7207) · [LMX adapter: audio.lm2:30005](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30005) · [liquid.h:7270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7270) · [LMX adapter: audio.lm2:30005](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30005)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1201cb515c4fa5f5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7270 (liquid_dsp: qdsync_cccf_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7270) · [LMX adapter: audio.lm2:30005](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30005)

- [`audio\dsp\qdsync_cccf_set_buf_len`](../../docs/core_catalog/bindings/audio.lm2#L19313)

  Set callback buffer size (the number of symbol provided to the callback whenever it is invoked).

  **Call shape [`qdsync_cccf_set_buf_len`](../../docs/core_catalog/bindings/audio.lm2#L19313):**

  ```lm2
  audio\dsp\liquid_dsp\qdsync_cccf_set_buf_len(input__q input__buf_len)
  ```

  **C implementation:** [qdsync.proto.c:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdsync.proto.c&lang=en#line-262)

  Source: [liquid.h:7237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7237) · [LMX adapter: audio.lm2:19304](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19304) · [liquid.h:7270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7270) · [LMX adapter: audio.lm2:19304](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19304)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_7d0bac9a3bfbac4d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7270 (liquid_dsp: qdsync_cccf_set_buf_len)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7270) · [LMX adapter: audio.lm2:19304](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19304)

- [`audio\dsp\qdsync_cccf_set_callback`](../../docs/core_catalog/bindings/audio.lm2#L19269)

  Set user-defined callback method

  **Call shape [`qdsync_cccf_set_callback`](../../docs/core_catalog/bindings/audio.lm2#L19269):**

  ```lm2
  audio\dsp\liquid_dsp\qdsync_cccf_set_callback(input__q input__callback)
  ```

  **C implementation:** [qdsync.proto.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdsync.proto.c&lang=en#line-247)

  Source: [liquid.h:7230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7230) · [LMX adapter: audio.lm2:19260](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19260) · [liquid.h:7270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7270) · [LMX adapter: audio.lm2:19260](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19260)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_47f6141016fd22f0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7270 (liquid_dsp: qdsync_cccf_set_callback)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7270) · [LMX adapter: audio.lm2:19260](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19260)

- [`audio\dsp\qdsync_cccf_set_context`](../../docs/core_catalog/bindings/audio.lm2#L19283)

  Set user-defined context value

  **Call shape [`qdsync_cccf_set_context`](../../docs/core_catalog/bindings/audio.lm2#L19283):**

  ```lm2
  audio\dsp\liquid_dsp\qdsync_cccf_set_context(input__q input__context)
  ```

  **C implementation:** [qdsync.proto.c:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdsync.proto.c&lang=en#line-254)

  Source: [liquid.h:7234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7234) · [LMX adapter: audio.lm2:19274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19274) · [liquid.h:7270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7270) · [LMX adapter: audio.lm2:19274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19274)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3ee3940cfbad0f1b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7270 (liquid_dsp: qdsync_cccf_set_context)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7270) · [LMX adapter: audio.lm2:19274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19274)

- [`audio\dsp\qdsync_cccf_set_range`](../../docs/core_catalog/bindings/audio.lm2#L19242)

  Set carrier offset search range

  **Call shape [`qdsync_cccf_set_range`](../../docs/core_catalog/bindings/audio.lm2#L19242):**

  ```lm2
  audio\dsp\liquid_dsp\qdsync_cccf_set_range(input__q input__dphi_max)
  ```

  **C implementation:** [qdsync.proto.c:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdsync.proto.c&lang=en#line-241)

  Source: [liquid.h:7226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7226) · [LMX adapter: audio.lm2:19233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19233) · [liquid.h:7270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7270) · [LMX adapter: audio.lm2:19233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19233)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0173283a895d9822).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7270 (liquid_dsp: qdsync_cccf_set_range)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7270) · [LMX adapter: audio.lm2:19233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19233)

- [`audio\dsp\qdsync_cccf_set_threshold`](../../docs/core_catalog/bindings/audio.lm2#L19255)

  Set detection threshold

  **Call shape [`qdsync_cccf_set_threshold`](../../docs/core_catalog/bindings/audio.lm2#L19255):**

  ```lm2
  audio\dsp\liquid_dsp\qdsync_cccf_set_threshold(input__q input__threshold)
  ```

  **C implementation:** [qdsync.proto.c:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdsync.proto.c&lang=en#line-229)

  Source: [liquid.h:7219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7219) · [LMX adapter: audio.lm2:19246](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19246) · [liquid.h:7270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7270) · [LMX adapter: audio.lm2:19246](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19246)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_62402598f98ef6af).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7270 (liquid_dsp: qdsync_cccf_set_threshold)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7270) · [LMX adapter: audio.lm2:19246](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19246)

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

- [`audio\dsp\channel_cccf_add_carrier_offset`](../../docs/core_catalog/bindings/audio.lm2#L11806)

  Include carrier offset impairment

  **Call shape [`channel_cccf_add_carrier_offset`](../../docs/core_catalog/bindings/audio.lm2#L11806):**

  ```lm2
  audio\dsp\liquid_dsp\channel_cccf_add_carrier_offset(input__q input__frequency input__phase)
  ```

  **C implementation:** [channel.proto.c:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fchannel%2Fsrc%2Fchannel.proto.c&lang=en#line-160)

  Source: [liquid.h:1177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1177) · [LMX adapter: audio.lm2:11796](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11796) · [liquid.h:1219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1219) · [LMX adapter: audio.lm2:11796](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11796)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f2190b78f82b0496).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1219 (liquid_dsp: channel_cccf_add_carrier_offset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1219) · [LMX adapter: audio.lm2:11796](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11796)

- [`audio\dsp\channel_cccf_add_multipath`](../../docs/core_catalog/bindings/audio.lm2#L11864)

  Include multi-path channel impairment

  **Call shape [`channel_cccf_add_multipath`](../../docs/core_catalog/bindings/audio.lm2#L11864):**

  ```lm2
  audio\dsp\liquid_dsp\channel_cccf_add_multipath(input__q input__h input__h_len)
  ```

  **C implementation:** [channel.proto.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fchannel%2Fsrc%2Fchannel.proto.c&lang=en#line-181)

  Source: [liquid.h:1185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1185) · [LMX adapter: audio.lm2:11854](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11854) · [liquid.h:1219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1219) · [LMX adapter: audio.lm2:11854](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11854)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_988161c142581230).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1219 (liquid_dsp: channel_cccf_add_multipath)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1219) · [LMX adapter: audio.lm2:11854](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11854)

- [`audio\dsp\channel_cccf_add_shadowing`](../../docs/core_catalog/bindings/audio.lm2#L11834)

  Include slowly-varying shadowing impairment

  **Call shape [`channel_cccf_add_shadowing`](../../docs/core_catalog/bindings/audio.lm2#L11834):**

  ```lm2
  audio\dsp\liquid_dsp\channel_cccf_add_shadowing(input__q input__sigma input__fd)
  ```

  **C implementation:** [channel.proto.c:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fchannel%2Fsrc%2Fchannel.proto.c&lang=en#line-228)

  Source: [liquid.h:1193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1193) · [LMX adapter: audio.lm2:11824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11824) · [liquid.h:1219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1219) · [LMX adapter: audio.lm2:11824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11824)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9d0c29442434f9de).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1219 (liquid_dsp: channel_cccf_add_shadowing)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1219) · [LMX adapter: audio.lm2:11824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11824)

- [`audio\dsp\channel_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L5824)

  Copy object including all internal objects and state

  **Call shape [`channel_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L5824):**

  ```lm2
  audio\dsp\liquid_dsp\channel_cccf_copy(input__q)
  ```

  **C implementation:** [channel.proto.c:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fchannel%2Fsrc%2Fchannel.proto.c&lang=en#line-84)

  Source: [liquid.h:1160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1160) · [LMX adapter: audio.lm2:5818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5818) · [liquid.h:1219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1219) · [LMX adapter: audio.lm2:5818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5818)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b886a1e9c09e3126).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1219 (liquid_dsp: channel_cccf_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1219) · [LMX adapter: audio.lm2:5818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5818)

- [`audio\dsp\channel_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L29266)

  Create channel object with default parameters

  **Call shape [`channel_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L29266):**

  ```lm2
  audio\dsp\liquid_dsp\channel_cccf_create()
  ```

  **C implementation:** [channel.proto.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fchannel%2Fsrc%2Fchannel.proto.c&lang=en#line-61)

  Source: [liquid.h:1157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1157) · [LMX adapter: audio.lm2:29260](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29260) · [liquid.h:1219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1219) · [LMX adapter: audio.lm2:29260](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29260)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_337005c3888af451).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1219 (liquid_dsp: channel_cccf_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1219) · [LMX adapter: audio.lm2:29260](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29260)

- [`audio\dsp\channel_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5834)

  Destroy channel object, freeing all internal memory

  **Call shape [`channel_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5834):**

  ```lm2
  audio\dsp\liquid_dsp\channel_cccf_destroy(input__q)
  ```

  **C implementation:** [channel.proto.c:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fchannel%2Fsrc%2Fchannel.proto.c&lang=en#line-110)

  Source: [liquid.h:1163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1163) · [LMX adapter: audio.lm2:5828](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5828) · [liquid.h:1219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1219) · [LMX adapter: audio.lm2:5828](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5828)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f162f45ea768aaf3).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1219 (liquid_dsp: channel_cccf_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1219) · [LMX adapter: audio.lm2:5828](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5828)

- [`audio\dsp\channel_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L11849)

  Apply channel impairments on single input sample

  **Call shape [`channel_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L11849):**

  ```lm2
  audio\dsp\liquid_dsp\channel_cccf_execute(input__q input__x input__y)
  ```

  **C implementation:** [channel.proto.c:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fchannel%2Fsrc%2Fchannel.proto.c&lang=en#line-260)

  Source: [liquid.h:1201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1201) · [LMX adapter: audio.lm2:11839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11839) · [liquid.h:1219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1219) · [LMX adapter: audio.lm2:11839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11839)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_be6eaeb34ce1c5a8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1219 (liquid_dsp: channel_cccf_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1219) · [LMX adapter: audio.lm2:11839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11839)

- [`audio\dsp\channel_cccf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L11881)

  Apply channel impairments on block of samples

  **Call shape [`channel_cccf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L11881):**

  ```lm2
  audio\dsp\liquid_dsp\channel_cccf_execute_block(input__q input__x input__n input__y)
  ```

  **C implementation:** [channel.proto.c:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fchannel%2Fsrc%2Fchannel.proto.c&lang=en#line-305)

  Source: [liquid.h:1209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1209) · [LMX adapter: audio.lm2:11869](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11869) · [liquid.h:1219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1219) · [LMX adapter: audio.lm2:11869](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11869)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_60900a55f0680b98).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1219 (liquid_dsp: channel_cccf_execute_block)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1219) · [LMX adapter: audio.lm2:11869](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11869)

- [`audio\dsp\channel_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L5840)

  Print channel object internals to standard output

  **Call shape [`channel_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L5840):**

  ```lm2
  audio\dsp\liquid_dsp\channel_cccf_print(input__q)
  ```

  **C implementation:** [channel.proto.c:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fchannel%2Fsrc%2Fchannel.proto.c&lang=en#line-125)

  Source: [liquid.h:1166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1166) · [LMX adapter: audio.lm2:5828](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5828) · [liquid.h:1219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1219) · [LMX adapter: audio.lm2:5828](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5828)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_62772c12fb83d4e7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1219 (liquid_dsp: channel_cccf_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1219) · [LMX adapter: audio.lm2:5828](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5828)

- [`audio\dsp\tvmpch_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L32601)

  Copy object including all internal objects and state

  **Call shape [`tvmpch_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L32601):**

  ```lm2
  audio\dsp\liquid_dsp\tvmpch_cccf_copy(input__q)
  ```

  <a id="worked-capi_89a6bcdeba4e30c0"></a>
  **LMX example · `tvmpch_cccf_copy`**

  Collect the inputs of `tvmpch_cccf_copy` in one method description.

  ```lm2
  ReadTvmpchCccfCopy:
      audio\dsp\liquid_dsp\tvmpch_cccf: _q
      return: audio\dsp\liquid_dsp\tvmpch_cccf
      run:
          return: audio\dsp\liquid_dsp\tvmpch_cccf_copy(_q)
  ```

  Calling `run` yields a `tvmpch_cccf` value that another method of the same input type can receive.

  **C implementation:** [tvmpch.proto.c:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fchannel%2Fsrc%2Ftvmpch.proto.c&lang=en#line-86)

  Source: [liquid.h:1252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1252) · [LMX adapter: audio.lm2:32595](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32595) · [liquid.h:1294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1294) · [LMX adapter: audio.lm2:32595](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32595)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_89a6bcdeba4e30c0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1294 (liquid_dsp: tvmpch_cccf_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1294) · [LMX adapter: audio.lm2:32595](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32595)

- [`audio\dsp\tvmpch_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L26068)

  Create time-varying multi-path channel emulator object, specifying the number of coefficients, the standard deviation of coefficients, and the coherence time. The larger the standard deviation, the more dramatic the frequency response of the channel. The shorter the coherent time, the faster the channel effects.

  **Call shape [`tvmpch_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L26068):**

  ```lm2
  audio\dsp\liquid_dsp\tvmpch_cccf_create(input__n input__std input__tau)
  ```

  **C implementation:** [tvmpch.proto.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fchannel%2Fsrc%2Ftvmpch.proto.c&lang=en#line-49)

  Source: [liquid.h:1240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1240) · [LMX adapter: audio.lm2:26056](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26056) · [liquid.h:1294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1294) · [LMX adapter: audio.lm2:26056](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26056)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_fe871e3700e63ea0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1294 (liquid_dsp: tvmpch_cccf_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1294) · [LMX adapter: audio.lm2:26056](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26056)

- [`audio\dsp\tvmpch_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L32611)

  Destroy channel object, freeing all internal memory

  **Call shape [`tvmpch_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L32611):**

  ```lm2
  audio\dsp\liquid_dsp\tvmpch_cccf_destroy(input__q)
  ```

  **C implementation:** [tvmpch.proto.c:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fchannel%2Fsrc%2Ftvmpch.proto.c&lang=en#line-107)

  Source: [liquid.h:1255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1255) · [LMX adapter: audio.lm2:32605](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32605) · [liquid.h:1294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1294) · [LMX adapter: audio.lm2:32605](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32605)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_21ec7f6af842854f).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1294 (liquid_dsp: tvmpch_cccf_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1294) · [LMX adapter: audio.lm2:32605](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32605)

- [`audio\dsp\tvmpch_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L25782)

  Compute output sample

  **Call shape [`tvmpch_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L25782):**

  ```lm2
  audio\dsp\liquid_dsp\tvmpch_cccf_execute(input__q input__y)
  ```

  **C implementation:** [tvmpch.proto.c:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fchannel%2Fsrc%2Ftvmpch.proto.c&lang=en#line-156)

  Source: [liquid.h:1270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1270) · [LMX adapter: audio.lm2:25774](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25774) · [liquid.h:1294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1294) · [LMX adapter: audio.lm2:25774](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25774)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f20e4046871cad18).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1294 (liquid_dsp: tvmpch_cccf_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1294) · [LMX adapter: audio.lm2:25774](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25774)

- [`audio\dsp\tvmpch_cccf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L25799)

  Apply channel impairments on a block of samples

  **Call shape [`tvmpch_cccf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L25799):**

  ```lm2
  audio\dsp\liquid_dsp\tvmpch_cccf_execute_block(input__q input__x input__n input__y)
  ```

  **C implementation:** [tvmpch.proto.c:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fchannel%2Fsrc%2Ftvmpch.proto.c&lang=en#line-183)

  Source: [liquid.h:1284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1284) · [LMX adapter: audio.lm2:25787](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25787) · [liquid.h:1294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1294) · [LMX adapter: audio.lm2:25787](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25787)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_bccc9206e926b160).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1294 (liquid_dsp: tvmpch_cccf_execute_block)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1294) · [LMX adapter: audio.lm2:25787](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25787)

- [`audio\dsp\tvmpch_cccf_execute_one`](../../docs/core_catalog/bindings/audio.lm2#L25769)

  Execute filter on one sample, equivalent to push() and execute()

  **Call shape [`tvmpch_cccf_execute_one`](../../docs/core_catalog/bindings/audio.lm2#L25769):**

  ```lm2
  audio\dsp\liquid_dsp\tvmpch_cccf_execute_one(input__q input__x input__y)
  ```

  **C implementation:** [tvmpch.proto.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fchannel%2Fsrc%2Ftvmpch.proto.c&lang=en#line-169)

  Source: [liquid.h:1276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1276) · [LMX adapter: audio.lm2:25759](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25759) · [liquid.h:1294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1294) · [LMX adapter: audio.lm2:25759](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25759)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3f22ee6ac517a5be).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1294 (liquid_dsp: tvmpch_cccf_execute_one)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1294) · [LMX adapter: audio.lm2:25759](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25759)

- [`audio\dsp\tvmpch_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L32617)

  Print channel object internals to standard output

  **Call shape [`tvmpch_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L32617):**

  ```lm2
  audio\dsp\liquid_dsp\tvmpch_cccf_print(input__q)
  ```

  **C implementation:** [tvmpch.proto.c:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fchannel%2Fsrc%2Ftvmpch.proto.c&lang=en#line-123)

  Source: [liquid.h:1261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1261) · [LMX adapter: audio.lm2:32605](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32605) · [liquid.h:1294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1294) · [LMX adapter: audio.lm2:32605](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32605)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b53f10b3b544bef7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1294 (liquid_dsp: tvmpch_cccf_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1294) · [LMX adapter: audio.lm2:32605](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32605)

- [`audio\dsp\tvmpch_cccf_push`](../../docs/core_catalog/bindings/audio.lm2#L25754)

  Push sample into emulator

  **Call shape [`tvmpch_cccf_push`](../../docs/core_catalog/bindings/audio.lm2#L25754):**

  ```lm2
  audio\dsp\liquid_dsp\tvmpch_cccf_push(input__q input__x)
  ```

  **C implementation:** [tvmpch.proto.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fchannel%2Fsrc%2Ftvmpch.proto.c&lang=en#line-139)

  Source: [liquid.h:1264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1264) · [LMX adapter: audio.lm2:25746](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25746) · [liquid.h:1294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1294) · [LMX adapter: audio.lm2:25746](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25746)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1338cf98c8e9d126).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1294 (liquid_dsp: tvmpch_cccf_push)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1294) · [LMX adapter: audio.lm2:25746](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25746)

- [`audio\dsp\tvmpch_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L32623)

  Reset channel object's state, clearing internal buffers

  **Call shape [`tvmpch_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L32623):**

  ```lm2
  audio\dsp\liquid_dsp\tvmpch_cccf_reset(input__q)
  ```

  **C implementation:** [tvmpch.proto.c:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fchannel%2Fsrc%2Ftvmpch.proto.c&lang=en#line-116)

  Source: [liquid.h:1258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1258) · [LMX adapter: audio.lm2:32605](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32605) · [liquid.h:1294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1294) · [LMX adapter: audio.lm2:32605](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32605)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_22eaf685f3130ccd).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1294 (liquid_dsp: tvmpch_cccf_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1294) · [LMX adapter: audio.lm2:32605](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32605)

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

- [`audio\dsp\eqlms_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L6691)

  Copy object including all internal objects and state

  **Call shape [`eqlms_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L6691):**

  ```lm2
  audio\dsp\liquid_dsp\eqlms_cccf_copy(input__q)
  ```

  **C implementation:** [eqlms.proto.c:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=en#line-182)

  Source: [liquid.h:1483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1483) · [LMX adapter: audio.lm2:6685](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6685) · [liquid.h:1597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1597) · [LMX adapter: audio.lm2:6685](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6685)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f501d0f28ce7c5d2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1597 (liquid_dsp: eqlms_cccf_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1597) · [LMX adapter: audio.lm2:6685](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6685)

- [`audio\dsp\eqlms_cccf_copy_coefficients`](../../docs/core_catalog/bindings/audio.lm2#L12625)

  Copy internal coefficients to external buffer

  **Call shape [`eqlms_cccf_copy_coefficients`](../../docs/core_catalog/bindings/audio.lm2#L12625):**

  ```lm2
  audio\dsp\liquid_dsp\eqlms_cccf_copy_coefficients(input__q input__w)
  ```

  **C implementation:** [eqlms.proto.c:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=en#line-286)

  Source: [liquid.h:1510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1510) · [LMX adapter: audio.lm2:12617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12617) · [liquid.h:1597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1597) · [LMX adapter: audio.lm2:12617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12617)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0bb6125a6237586c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1597 (liquid_dsp: eqlms_cccf_copy_coefficients)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1597) · [LMX adapter: audio.lm2:12617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12617)

- [`audio\dsp\eqlms_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L22454)

  Create LMS EQ initialized with external coefficients

  **Call shape [`eqlms_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L22454):**

  ```lm2
  audio\dsp\liquid_dsp\eqlms_cccf_create(input__h input__n)
  ```

  **C implementation:** [eqlms.proto.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=en#line-54)

  Source: [liquid.h:1446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1446) · [LMX adapter: audio.lm2:22446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22446) · [liquid.h:1597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1597) · [LMX adapter: audio.lm2:22446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22446)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_af5053002b6ff9a2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1597 (liquid_dsp: eqlms_cccf_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1597) · [LMX adapter: audio.lm2:22446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22446)

- [`audio\dsp\eqlms_cccf_create_lowpass`](../../docs/core_catalog/bindings/audio.lm2#L25877)

  Create LMS EQ initialized with low-pass filter

  **Call shape [`eqlms_cccf_create_lowpass`](../../docs/core_catalog/bindings/audio.lm2#L25877):**

  ```lm2
  audio\dsp\liquid_dsp\eqlms_cccf_create_lowpass(input__n input__fc)
  ```

  **C implementation:** [eqlms.proto.c:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=en#line-129)

  Source: [liquid.h:1469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1469) · [LMX adapter: audio.lm2:25869](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25869) · [liquid.h:1597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1597) · [LMX adapter: audio.lm2:25869](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25869)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0a0cc9b8eedfc4de).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1597 (liquid_dsp: eqlms_cccf_create_lowpass)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1597) · [LMX adapter: audio.lm2:25869](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25869)

- [`audio\dsp\eqlms_cccf_create_rnyquist`](../../docs/core_catalog/bindings/audio.lm2#L17150)

  Create LMS EQ initialized with square-root Nyquist prototype filter as initial set of coefficients. This is useful for applications where the baseline matched filter is a good starting point, but where equalization is needed to properly remove inter-symbol interference. The filter length is \(2 k m + 1\)

  **Call shape [`eqlms_cccf_create_rnyquist`](../../docs/core_catalog/bindings/audio.lm2#L17150):**

  ```lm2
  audio\dsp\liquid_dsp\eqlms_cccf_create_rnyquist(input__type input__k input__m input__beta input__dt)
  ```

  **C implementation:** [eqlms.proto.c:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=en#line-94)

  Source: [liquid.h:1452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1452) · [LMX adapter: audio.lm2:17134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17134) · [liquid.h:1597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1597) · [LMX adapter: audio.lm2:17134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17134)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_446924f22dd7eff6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1597 (liquid_dsp: eqlms_cccf_create_rnyquist)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1597) · [LMX adapter: audio.lm2:17134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17134)

- [`audio\dsp\eqlms_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6711)

  Destroy equalizer object, freeing all internal memory

  **Call shape [`eqlms_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6711):**

  ```lm2
  audio\dsp\liquid_dsp\eqlms_cccf_destroy(input__q)
  ```

  **C implementation:** [eqlms.proto.c:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=en#line-208)

  Source: [liquid.h:1486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1486) · [LMX adapter: audio.lm2:6705](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6705) · [liquid.h:1597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1597) · [LMX adapter: audio.lm2:6705](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6705)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_67eef4e5d11b92e2).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1597 (liquid_dsp: eqlms_cccf_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1597) · [LMX adapter: audio.lm2:6705](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6705)

- [`audio\dsp\eqlms_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L12647)

  Execute internal dot product and return result

  **Call shape [`eqlms_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L12647):**

  ```lm2
  audio\dsp\liquid_dsp\eqlms_cccf_execute(input__q input__y)
  ```

  **C implementation:** [eqlms.proto.c:329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=en#line-329)

  Source: [liquid.h:1538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1538) · [LMX adapter: audio.lm2:12639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12639) · [liquid.h:1597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1597) · [LMX adapter: audio.lm2:12639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12639)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_354649e3639e1986).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1597 (liquid_dsp: eqlms_cccf_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1597) · [LMX adapter: audio.lm2:12639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12639)

- [`audio\dsp\eqlms_cccf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L12732)

  Execute equalizer with block of samples using constant modulus algorithm, operating on a decimation rate of _k samples.

  **Call shape [`eqlms_cccf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L12732):**

  ```lm2
  audio\dsp\liquid_dsp\eqlms_cccf_execute_block(input__q input__k input__x input__n input__y)
  ```

  **C implementation:** [eqlms.proto.c:378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=en#line-378)

  Source: [liquid.h:1554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1554) · [LMX adapter: audio.lm2:12717](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12717) · [liquid.h:1597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1597) · [LMX adapter: audio.lm2:12717](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12717)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_329803bbd68752d9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1597 (liquid_dsp: eqlms_cccf_execute_block)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1597) · [LMX adapter: audio.lm2:12717](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12717)

- [`audio\dsp\eqlms_cccf_get_bw`](../../docs/core_catalog/bindings/audio.lm2#L6701)

  Get equalizer learning rate

  **Call shape [`eqlms_cccf_get_bw`](../../docs/core_catalog/bindings/audio.lm2#L6701):**

  ```lm2
  audio\dsp\liquid_dsp\eqlms_cccf_get_bw(input__q)
  ```

  **C implementation:** [eqlms.proto.c:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=en#line-246)

  Source: [liquid.h:1495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1495) · [LMX adapter: audio.lm2:6695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6695) · [liquid.h:1597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1597) · [LMX adapter: audio.lm2:6695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6695)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0f881cd246a0e0f2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1597 (liquid_dsp: eqlms_cccf_get_bw)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1597) · [LMX adapter: audio.lm2:6695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6695)

- [`audio\dsp\eqlms_cccf_get_coefficients`](../../docs/core_catalog/bindings/audio.lm2#L6733)

  Get pointer to coefficients array

  **Call shape [`eqlms_cccf_get_coefficients`](../../docs/core_catalog/bindings/audio.lm2#L6733):**

  ```lm2
  audio\dsp\liquid_dsp\eqlms_cccf_get_coefficients(input__q)
  ```

  **C implementation:** [eqlms.proto.c:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=en#line-271)

  Source: [liquid.h:1507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1507) · [LMX adapter: audio.lm2:6727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6727) · [liquid.h:1597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1597) · [LMX adapter: audio.lm2:6727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6727)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_930b6202c7dee0f7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1597 (liquid_dsp: eqlms_cccf_get_coefficients)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1597) · [LMX adapter: audio.lm2:6727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6727)

- [`audio\dsp\eqlms_cccf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L6743)

  Get length of equalizer object (number of internal coefficients)

  **Call shape [`eqlms_cccf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L6743):**

  ```lm2
  audio\dsp\liquid_dsp\eqlms_cccf_get_length(input__q)
  ```

  <a id="worked-capi_c1e46b98bf73d443"></a>
  **LMX example · `eqlms_cccf_get_length`**

  Compare the result of `eqlms_cccf_get_length` with a threshold of 16, including the boundary.

  ```lm2
  uint: measured := audio\dsp\liquid_dsp\eqlms_cccf_get_length(_q)
  int: atLeast16 := measured >= 16
  ```

  The test is false for 15 and true for 16. The measured value remains available.

  **C implementation:** [eqlms.proto.c:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=en#line-265)

  Source: [liquid.h:1504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1504) · [LMX adapter: audio.lm2:6737](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6737) · [liquid.h:1597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1597) · [LMX adapter: audio.lm2:6737](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6737)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c1e46b98bf73d443).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1597 (liquid_dsp: eqlms_cccf_get_length)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1597) · [LMX adapter: audio.lm2:6737](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6737)

- [`audio\dsp\eqlms_cccf_get_weights`](../../docs/core_catalog/bindings/audio.lm2#L12635)

  **Call shape [`eqlms_cccf_get_weights`](../../docs/core_catalog/bindings/audio.lm2#L12635):**

  ```lm2
  audio\dsp\liquid_dsp\eqlms_cccf_get_weights(input__q input__w)
  ```

  **C implementation:** [eqlms.proto.c:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=en#line-277)

  Source: [liquid.h:1597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1597) · [LMX adapter: audio.lm2:12629](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12629)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6f3f917aeca4bf47).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1597 (liquid_dsp: eqlms_cccf_get_weights)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1597) · [LMX adapter: audio.lm2:12629](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12629)

- [`audio\dsp\eqlms_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L6717)

  Print equalizer internal state

  **Call shape [`eqlms_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L6717):**

  ```lm2
  audio\dsp\liquid_dsp\eqlms_cccf_print(input__q)
  ```

  **C implementation:** [eqlms.proto.c:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=en#line-239)

  Source: [liquid.h:1492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1492) · [LMX adapter: audio.lm2:6705](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6705) · [liquid.h:1597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1597) · [LMX adapter: audio.lm2:6705](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6705)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a1d5268cb586b7d9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1597 (liquid_dsp: eqlms_cccf_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1597) · [LMX adapter: audio.lm2:6705](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6705)

- [`audio\dsp\eqlms_cccf_push`](../../docs/core_catalog/bindings/audio.lm2#L12597)

  Push sample into equalizer internal buffer

  **Call shape [`eqlms_cccf_push`](../../docs/core_catalog/bindings/audio.lm2#L12597):**

  ```lm2
  audio\dsp\liquid_dsp\eqlms_cccf_push(input__q input__x)
  ```

  **C implementation:** [eqlms.proto.c:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=en#line-298)

  Source: [liquid.h:1524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1524) · [LMX adapter: audio.lm2:12589](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12589) · [liquid.h:1597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1597) · [LMX adapter: audio.lm2:12589](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12589)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d03aeb2c66f997d1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1597 (liquid_dsp: eqlms_cccf_push)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1597) · [LMX adapter: audio.lm2:12589](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12589)

- [`audio\dsp\eqlms_cccf_push_block`](../../docs/core_catalog/bindings/audio.lm2#L12712)

  Push block of samples into internal buffer of equalizer object

  **Call shape [`eqlms_cccf_push_block`](../../docs/core_catalog/bindings/audio.lm2#L12712):**

  ```lm2
  audio\dsp\liquid_dsp\eqlms_cccf_push_block(input__q input__x input__n)
  ```

  **C implementation:** [eqlms.proto.c:316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=en#line-316)

  Source: [liquid.h:1530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1530) · [LMX adapter: audio.lm2:12702](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12702) · [liquid.h:1597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1597) · [LMX adapter: audio.lm2:12702](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12702)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2d87f7a6e204841d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1597 (liquid_dsp: eqlms_cccf_push_block)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1597) · [LMX adapter: audio.lm2:12702](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12702)

- [`audio\dsp\eqlms_cccf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L12698)

  Recreate LMS EQ initialized with external coefficients

  **Call shape [`eqlms_cccf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L12698):**

  ```lm2
  audio\dsp\liquid_dsp\eqlms_cccf_recreate(input__q input__h input__n)
  ```

  **C implementation:** [eqlms.proto.c:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=en#line-156)

  Source: [liquid.h:1475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1475) · [LMX adapter: audio.lm2:12688](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12688) · [liquid.h:1597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1597) · [LMX adapter: audio.lm2:12688](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12688)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3b43b63c26da5800).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1597 (liquid_dsp: eqlms_cccf_recreate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1597) · [LMX adapter: audio.lm2:12688](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12688)

- [`audio\dsp\eqlms_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L6723)

  Reset equalizer object, clearing internal state

  **Call shape [`eqlms_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L6723):**

  ```lm2
  audio\dsp\liquid_dsp\eqlms_cccf_reset(input__q)
  ```

  **C implementation:** [eqlms.proto.c:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=en#line-221)

  Source: [liquid.h:1489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1489) · [LMX adapter: audio.lm2:6705](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6705) · [liquid.h:1597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1597) · [LMX adapter: audio.lm2:6705](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6705)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_77c7a5860807d1a4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1597 (liquid_dsp: eqlms_cccf_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1597) · [LMX adapter: audio.lm2:6705](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6705)

- [`audio\dsp\eqlms_cccf_set_bw`](../../docs/core_catalog/bindings/audio.lm2#L12572)

  Set equalizer learning rate

  **Call shape [`eqlms_cccf_set_bw`](../../docs/core_catalog/bindings/audio.lm2#L12572):**

  ```lm2
  audio\dsp\liquid_dsp\eqlms_cccf_set_bw(input__q input__lambda)
  ```

  **C implementation:** [eqlms.proto.c:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=en#line-254)

  Source: [liquid.h:1498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1498) · [LMX adapter: audio.lm2:12564](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12564) · [liquid.h:1597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1597) · [LMX adapter: audio.lm2:12564](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12564)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6af1d4706904b293).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1597 (liquid_dsp: eqlms_cccf_set_bw)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1597) · [LMX adapter: audio.lm2:12564](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12564)

- [`audio\dsp\eqlms_cccf_step`](../../docs/core_catalog/bindings/audio.lm2#L12612)

  Step through one cycle of equalizer training

  **Call shape [`eqlms_cccf_step`](../../docs/core_catalog/bindings/audio.lm2#L12612):**

  ```lm2
  audio\dsp\liquid_dsp\eqlms_cccf_step(input__q input__d input__d_hat)
  ```

  **C implementation:** [eqlms.proto.c:413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=en#line-413)

  Source: [liquid.h:1568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1568) · [LMX adapter: audio.lm2:12602](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12602) · [liquid.h:1597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1597) · [LMX adapter: audio.lm2:12602](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12602)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5812188efaac50a7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1597 (liquid_dsp: eqlms_cccf_step)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1597) · [LMX adapter: audio.lm2:12602](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12602)

- [`audio\dsp\eqlms_cccf_step_blind`](../../docs/core_catalog/bindings/audio.lm2#L12585)

  Step through one cycle of equalizer training (blind)

  **Call shape [`eqlms_cccf_step_blind`](../../docs/core_catalog/bindings/audio.lm2#L12585):**

  ```lm2
  audio\dsp\liquid_dsp\eqlms_cccf_step_blind(input__q input__d_hat)
  ```

  **C implementation:** [eqlms.proto.c:465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=en#line-465)

  Source: [liquid.h:1576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1576) · [LMX adapter: audio.lm2:12577](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12577) · [liquid.h:1597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1597) · [LMX adapter: audio.lm2:12577](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12577)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6360e11dcfa32f32).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1597 (liquid_dsp: eqlms_cccf_step_blind)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1597) · [LMX adapter: audio.lm2:12577](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12577)

- [`audio\dsp\eqlms_cccf_train`](../../docs/core_catalog/bindings/audio.lm2#L12666)

  **Call shape [`eqlms_cccf_train`](../../docs/core_catalog/bindings/audio.lm2#L12666):**

  ```lm2
  audio\dsp\liquid_dsp\eqlms_cccf_train(input__q input__w input__x input__d input__n)
  ```

  **C implementation:** [eqlms.proto.c:483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=en#line-483)

  Source: [liquid.h:1597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1597) · [LMX adapter: audio.lm2:12652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12652)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4c216a6f231ffbca).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1597 (liquid_dsp: eqlms_cccf_train)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1597) · [LMX adapter: audio.lm2:12652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12652)

- [`audio\dsp\eqlms_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L6764)

  Copy object including all internal objects and state

  **Call shape [`eqlms_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L6764):**

  ```lm2
  audio\dsp\liquid_dsp\eqlms_rrrf_copy(input__q)
  ```

  **C implementation:** [eqlms.proto.c:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=en#line-182)

  Source: [liquid.h:1483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1483) · [LMX adapter: audio.lm2:6758](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6758) · [liquid.h:1596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1596) · [LMX adapter: audio.lm2:6758](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6758)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c03dc2640d69bed6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1596 (liquid_dsp: eqlms_rrrf_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1596) · [LMX adapter: audio.lm2:6758](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6758)

- [`audio\dsp\eqlms_rrrf_copy_coefficients`](../../docs/core_catalog/bindings/audio.lm2#L12797)

  Copy internal coefficients to external buffer

  **Call shape [`eqlms_rrrf_copy_coefficients`](../../docs/core_catalog/bindings/audio.lm2#L12797):**

  ```lm2
  audio\dsp\liquid_dsp\eqlms_rrrf_copy_coefficients(input__q input__w)
  ```

  **C implementation:** [eqlms.proto.c:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=en#line-286)

  Source: [liquid.h:1510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1510) · [LMX adapter: audio.lm2:12789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12789) · [liquid.h:1596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1596) · [LMX adapter: audio.lm2:12789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12789)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9cec3770a5b8dd71).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1596 (liquid_dsp: eqlms_rrrf_copy_coefficients)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1596) · [LMX adapter: audio.lm2:12789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12789)

- [`audio\dsp\eqlms_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L20668)

  Create LMS EQ initialized with external coefficients

  **Call shape [`eqlms_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L20668):**

  ```lm2
  audio\dsp\liquid_dsp\eqlms_rrrf_create(input__h input__n)
  ```

  **C implementation:** [eqlms.proto.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=en#line-54)

  Source: [liquid.h:1446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1446) · [LMX adapter: audio.lm2:20660](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20660) · [liquid.h:1596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1596) · [LMX adapter: audio.lm2:20660](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20660)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d3769134ed93f92a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1596 (liquid_dsp: eqlms_rrrf_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1596) · [LMX adapter: audio.lm2:20660](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20660)

- [`audio\dsp\eqlms_rrrf_create_lowpass`](../../docs/core_catalog/bindings/audio.lm2#L25889)

  Create LMS EQ initialized with low-pass filter

  **Call shape [`eqlms_rrrf_create_lowpass`](../../docs/core_catalog/bindings/audio.lm2#L25889):**

  ```lm2
  audio\dsp\liquid_dsp\eqlms_rrrf_create_lowpass(input__n input__fc)
  ```

  **C implementation:** [eqlms.proto.c:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=en#line-129)

  Source: [liquid.h:1469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1469) · [LMX adapter: audio.lm2:25881](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25881) · [liquid.h:1596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1596) · [LMX adapter: audio.lm2:25881](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25881)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_69d1b5ba8590a818).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1596 (liquid_dsp: eqlms_rrrf_create_lowpass)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1596) · [LMX adapter: audio.lm2:25881](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25881)

- [`audio\dsp\eqlms_rrrf_create_rnyquist`](../../docs/core_catalog/bindings/audio.lm2#L17170)

  Create LMS EQ initialized with square-root Nyquist prototype filter as initial set of coefficients. This is useful for applications where the baseline matched filter is a good starting point, but where equalization is needed to properly remove inter-symbol interference. The filter length is \(2 k m + 1\)

  **Call shape [`eqlms_rrrf_create_rnyquist`](../../docs/core_catalog/bindings/audio.lm2#L17170):**

  ```lm2
  audio\dsp\liquid_dsp\eqlms_rrrf_create_rnyquist(input__type input__k input__m input__beta input__dt)
  ```

  **C implementation:** [eqlms.proto.c:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=en#line-94)

  Source: [liquid.h:1452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1452) · [LMX adapter: audio.lm2:17154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17154) · [liquid.h:1596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1596) · [LMX adapter: audio.lm2:17154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17154)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_df082cb0be0c3097).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1596 (liquid_dsp: eqlms_rrrf_create_rnyquist)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1596) · [LMX adapter: audio.lm2:17154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17154)

- [`audio\dsp\eqlms_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6794)

  Destroy equalizer object, freeing all internal memory

  **Call shape [`eqlms_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6794):**

  ```lm2
  audio\dsp\liquid_dsp\eqlms_rrrf_destroy(input__q)
  ```

  **C implementation:** [eqlms.proto.c:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=en#line-208)

  Source: [liquid.h:1486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1486) · [LMX adapter: audio.lm2:6788](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6788) · [liquid.h:1596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1596) · [LMX adapter: audio.lm2:6788](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6788)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_fa6f89b69cd0bc7d).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1596 (liquid_dsp: eqlms_rrrf_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1596) · [LMX adapter: audio.lm2:6788](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6788)

- [`audio\dsp\eqlms_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L12819)

  Execute internal dot product and return result

  **Call shape [`eqlms_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L12819):**

  ```lm2
  audio\dsp\liquid_dsp\eqlms_rrrf_execute(input__q input__y)
  ```

  **C implementation:** [eqlms.proto.c:329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=en#line-329)

  Source: [liquid.h:1538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1538) · [LMX adapter: audio.lm2:12811](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12811) · [liquid.h:1596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1596) · [LMX adapter: audio.lm2:12811](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12811)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_74edfabcb0a4e956).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1596 (liquid_dsp: eqlms_rrrf_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1596) · [LMX adapter: audio.lm2:12811](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12811)

- [`audio\dsp\eqlms_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L12903)

  Execute equalizer with block of samples using constant modulus algorithm, operating on a decimation rate of _k samples.

  **Call shape [`eqlms_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L12903):**

  ```lm2
  audio\dsp\liquid_dsp\eqlms_rrrf_execute_block(input__q input__k input__x input__n input__y)
  ```

  **C implementation:** [eqlms.proto.c:378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=en#line-378)

  Source: [liquid.h:1554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1554) · [LMX adapter: audio.lm2:12888](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12888) · [liquid.h:1596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1596) · [LMX adapter: audio.lm2:12888](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12888)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b09e44743da408f5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1596 (liquid_dsp: eqlms_rrrf_execute_block)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1596) · [LMX adapter: audio.lm2:12888](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12888)

- [`audio\dsp\eqlms_rrrf_get_bw`](../../docs/core_catalog/bindings/audio.lm2#L6784)

  Get equalizer learning rate

  **Call shape [`eqlms_rrrf_get_bw`](../../docs/core_catalog/bindings/audio.lm2#L6784):**

  ```lm2
  audio\dsp\liquid_dsp\eqlms_rrrf_get_bw(input__q)
  ```

  **C implementation:** [eqlms.proto.c:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=en#line-246)

  Source: [liquid.h:1495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1495) · [LMX adapter: audio.lm2:6778](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6778) · [liquid.h:1596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1596) · [LMX adapter: audio.lm2:6778](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6778)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_8041ed3ec34992ba).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1596 (liquid_dsp: eqlms_rrrf_get_bw)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1596) · [LMX adapter: audio.lm2:6778](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6778)

- [`audio\dsp\eqlms_rrrf_get_coefficients`](../../docs/core_catalog/bindings/audio.lm2#L6774)

  Get pointer to coefficients array

  **Call shape [`eqlms_rrrf_get_coefficients`](../../docs/core_catalog/bindings/audio.lm2#L6774):**

  ```lm2
  audio\dsp\liquid_dsp\eqlms_rrrf_get_coefficients(input__q)
  ```

  **C implementation:** [eqlms.proto.c:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=en#line-271)

  Source: [liquid.h:1507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1507) · [LMX adapter: audio.lm2:6768](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6768) · [liquid.h:1596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1596) · [LMX adapter: audio.lm2:6768](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6768)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6b5de5d815aa3271).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1596 (liquid_dsp: eqlms_rrrf_get_coefficients)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1596) · [LMX adapter: audio.lm2:6768](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6768)

- [`audio\dsp\eqlms_rrrf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L6816)

  Get length of equalizer object (number of internal coefficients)

  **Call shape [`eqlms_rrrf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L6816):**

  ```lm2
  audio\dsp\liquid_dsp\eqlms_rrrf_get_length(input__q)
  ```

  **C implementation:** [eqlms.proto.c:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=en#line-265)

  Source: [liquid.h:1504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1504) · [LMX adapter: audio.lm2:6810](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6810) · [liquid.h:1596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1596) · [LMX adapter: audio.lm2:6810](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6810)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_75126d338d4b41fa).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1596 (liquid_dsp: eqlms_rrrf_get_length)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1596) · [LMX adapter: audio.lm2:6810](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6810)

- [`audio\dsp\eqlms_rrrf_get_weights`](../../docs/core_catalog/bindings/audio.lm2#L12807)

  **Call shape [`eqlms_rrrf_get_weights`](../../docs/core_catalog/bindings/audio.lm2#L12807):**

  ```lm2
  audio\dsp\liquid_dsp\eqlms_rrrf_get_weights(input__q input__w)
  ```

  **C implementation:** [eqlms.proto.c:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=en#line-277)

  Source: [liquid.h:1596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1596) · [LMX adapter: audio.lm2:12801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12801)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_286fd150f8045d4d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1596 (liquid_dsp: eqlms_rrrf_get_weights)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1596) · [LMX adapter: audio.lm2:12801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12801)

- [`audio\dsp\eqlms_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L6800)

  Print equalizer internal state

  **Call shape [`eqlms_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L6800):**

  ```lm2
  audio\dsp\liquid_dsp\eqlms_rrrf_print(input__q)
  ```

  **C implementation:** [eqlms.proto.c:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=en#line-239)

  Source: [liquid.h:1492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1492) · [LMX adapter: audio.lm2:6788](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6788) · [liquid.h:1596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1596) · [LMX adapter: audio.lm2:6788](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6788)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_480cc310dade619c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1596 (liquid_dsp: eqlms_rrrf_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1596) · [LMX adapter: audio.lm2:6788](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6788)

- [`audio\dsp\eqlms_rrrf_push`](../../docs/core_catalog/bindings/audio.lm2#L12769)

  Push sample into equalizer internal buffer

  **Call shape [`eqlms_rrrf_push`](../../docs/core_catalog/bindings/audio.lm2#L12769):**

  ```lm2
  audio\dsp\liquid_dsp\eqlms_rrrf_push(input__q input__x)
  ```

  **C implementation:** [eqlms.proto.c:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=en#line-298)

  Source: [liquid.h:1524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1524) · [LMX adapter: audio.lm2:12761](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12761) · [liquid.h:1596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1596) · [LMX adapter: audio.lm2:12761](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12761)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3327822c2d21bb02).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1596 (liquid_dsp: eqlms_rrrf_push)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1596) · [LMX adapter: audio.lm2:12761](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12761)

- [`audio\dsp\eqlms_rrrf_push_block`](../../docs/core_catalog/bindings/audio.lm2#L12883)

  Push block of samples into internal buffer of equalizer object

  **Call shape [`eqlms_rrrf_push_block`](../../docs/core_catalog/bindings/audio.lm2#L12883):**

  ```lm2
  audio\dsp\liquid_dsp\eqlms_rrrf_push_block(input__q input__x input__n)
  ```

  **C implementation:** [eqlms.proto.c:316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=en#line-316)

  Source: [liquid.h:1530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1530) · [LMX adapter: audio.lm2:12873](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12873) · [liquid.h:1596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1596) · [LMX adapter: audio.lm2:12873](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12873)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_617002db2bdc5626).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1596 (liquid_dsp: eqlms_rrrf_push_block)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1596) · [LMX adapter: audio.lm2:12873](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12873)

- [`audio\dsp\eqlms_rrrf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L12869)

  Recreate LMS EQ initialized with external coefficients

  **Call shape [`eqlms_rrrf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L12869):**

  ```lm2
  audio\dsp\liquid_dsp\eqlms_rrrf_recreate(input__q input__h input__n)
  ```

  **C implementation:** [eqlms.proto.c:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=en#line-156)

  Source: [liquid.h:1475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1475) · [LMX adapter: audio.lm2:12859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12859) · [liquid.h:1596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1596) · [LMX adapter: audio.lm2:12859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12859)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_74d2e8e8b252d728).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1596 (liquid_dsp: eqlms_rrrf_recreate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1596) · [LMX adapter: audio.lm2:12859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12859)

- [`audio\dsp\eqlms_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L6806)

  Reset equalizer object, clearing internal state

  **Call shape [`eqlms_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L6806):**

  ```lm2
  audio\dsp\liquid_dsp\eqlms_rrrf_reset(input__q)
  ```

  **C implementation:** [eqlms.proto.c:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=en#line-221)

  Source: [liquid.h:1489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1489) · [LMX adapter: audio.lm2:6788](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6788) · [liquid.h:1596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1596) · [LMX adapter: audio.lm2:6788](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6788)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_71897b3e9ab1273a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1596 (liquid_dsp: eqlms_rrrf_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1596) · [LMX adapter: audio.lm2:6788](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6788)

- [`audio\dsp\eqlms_rrrf_set_bw`](../../docs/core_catalog/bindings/audio.lm2#L12757)

  Set equalizer learning rate

  **Call shape [`eqlms_rrrf_set_bw`](../../docs/core_catalog/bindings/audio.lm2#L12757):**

  ```lm2
  audio\dsp\liquid_dsp\eqlms_rrrf_set_bw(input__q input__lambda)
  ```

  **C implementation:** [eqlms.proto.c:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=en#line-254)

  Source: [liquid.h:1498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1498) · [LMX adapter: audio.lm2:12749](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12749) · [liquid.h:1596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1596) · [LMX adapter: audio.lm2:12749](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12749)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_cc18cd10ffe93fd2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1596 (liquid_dsp: eqlms_rrrf_set_bw)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1596) · [LMX adapter: audio.lm2:12749](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12749)

- [`audio\dsp\eqlms_rrrf_step`](../../docs/core_catalog/bindings/audio.lm2#L12784)

  Step through one cycle of equalizer training

  **Call shape [`eqlms_rrrf_step`](../../docs/core_catalog/bindings/audio.lm2#L12784):**

  ```lm2
  audio\dsp\liquid_dsp\eqlms_rrrf_step(input__q input__d input__d_hat)
  ```

  **C implementation:** [eqlms.proto.c:413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=en#line-413)

  Source: [liquid.h:1568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1568) · [LMX adapter: audio.lm2:12774](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12774) · [liquid.h:1596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1596) · [LMX adapter: audio.lm2:12774](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12774)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a612cfd58c118f03).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1596 (liquid_dsp: eqlms_rrrf_step)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1596) · [LMX adapter: audio.lm2:12774](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12774)

- [`audio\dsp\eqlms_rrrf_step_blind`](../../docs/core_catalog/bindings/audio.lm2#L12745)

  Step through one cycle of equalizer training (blind)

  **Call shape [`eqlms_rrrf_step_blind`](../../docs/core_catalog/bindings/audio.lm2#L12745):**

  ```lm2
  audio\dsp\liquid_dsp\eqlms_rrrf_step_blind(input__q input__d_hat)
  ```

  **C implementation:** [eqlms.proto.c:465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=en#line-465)

  Source: [liquid.h:1576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1576) · [LMX adapter: audio.lm2:12737](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12737) · [liquid.h:1596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1596) · [LMX adapter: audio.lm2:12737](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12737)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6ad8e416c7e02b1d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1596 (liquid_dsp: eqlms_rrrf_step_blind)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1596) · [LMX adapter: audio.lm2:12737](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12737)

- [`audio\dsp\eqlms_rrrf_train`](../../docs/core_catalog/bindings/audio.lm2#L12837)

  **Call shape [`eqlms_rrrf_train`](../../docs/core_catalog/bindings/audio.lm2#L12837):**

  ```lm2
  audio\dsp\liquid_dsp\eqlms_rrrf_train(input__q input__w input__x input__d input__n)
  ```

  **C implementation:** [eqlms.proto.c:483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=en#line-483)

  Source: [liquid.h:1596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1596) · [LMX adapter: audio.lm2:12824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12824)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_42602e0e9b0b52a4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1596 (liquid_dsp: eqlms_rrrf_train)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1596) · [LMX adapter: audio.lm2:12824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12824)

- [`audio\dsp\eqrls_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L6837)

  Copy object including all internal objects and state

  **Call shape [`eqrls_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L6837):**

  ```lm2
  audio\dsp\liquid_dsp\eqrls_cccf_copy(input__q)
  ```

  **C implementation:** [eqrls.proto.c:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqrls.proto.c&lang=en#line-131)

  Source: [liquid.h:1626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1626) · [LMX adapter: audio.lm2:6831](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6831) · [liquid.h:1682](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1682) · [LMX adapter: audio.lm2:6831](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6831)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4971111ccb24fdbe).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1682 (liquid_dsp: eqrls_cccf_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1682) · [LMX adapter: audio.lm2:6831](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6831)

- [`audio\dsp\eqrls_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L22466)

  Create RLS EQ initialized with external coefficients

  **Call shape [`eqrls_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L22466):**

  ```lm2
  audio\dsp\liquid_dsp\eqrls_cccf_create(input__h input__n)
  ```

  **C implementation:** [eqrls.proto.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqrls.proto.c&lang=en#line-55)

  Source: [liquid.h:1612](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1612) · [LMX adapter: audio.lm2:22458](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22458) · [liquid.h:1682](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1682) · [LMX adapter: audio.lm2:22458](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22458)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d65e0f1cd1b88713).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1682 (liquid_dsp: eqrls_cccf_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1682) · [LMX adapter: audio.lm2:22458](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22458)

- [`audio\dsp\eqrls_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6857)

  Destroy equalizer object, freeing all internal memory

  **Call shape [`eqrls_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6857):**

  ```lm2
  audio\dsp\liquid_dsp\eqrls_cccf_destroy(input__q)
  ```

  **C implementation:** [eqrls.proto.c:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqrls.proto.c&lang=en#line-160)

  Source: [liquid.h:1629](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1629) · [LMX adapter: audio.lm2:6851](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6851) · [liquid.h:1682](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1682) · [LMX adapter: audio.lm2:6851](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6851)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_dd000d87a6ee27ab).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1682 (liquid_dsp: eqrls_cccf_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1682) · [LMX adapter: audio.lm2:6851](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6851)

- [`audio\dsp\eqrls_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L12969)

  Execute internal dot product and return result

  **Call shape [`eqrls_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L12969):**

  ```lm2
  audio\dsp\liquid_dsp\eqrls_cccf_execute(input__q input__y)
  ```

  **C implementation:** [eqrls.proto.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqrls.proto.c&lang=en#line-247)

  Source: [liquid.h:1652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1652) · [LMX adapter: audio.lm2:12961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12961) · [liquid.h:1682](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1682) · [LMX adapter: audio.lm2:12961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12961)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c1d804eec48d383c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1682 (liquid_dsp: eqrls_cccf_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1682) · [LMX adapter: audio.lm2:12961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12961)

- [`audio\dsp\eqrls_cccf_get_bw`](../../docs/core_catalog/bindings/audio.lm2#L6847)

  Get equalizer learning rate

  **Call shape [`eqrls_cccf_get_bw`](../../docs/core_catalog/bindings/audio.lm2#L6847):**

  ```lm2
  audio\dsp\liquid_dsp\eqrls_cccf_get_bw(input__q)
  ```

  **C implementation:** [eqrls.proto.c:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqrls.proto.c&lang=en#line-214)

  Source: [liquid.h:1638](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1638) · [LMX adapter: audio.lm2:6841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6841) · [liquid.h:1682](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1682) · [LMX adapter: audio.lm2:6841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6841)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_961147c0dda5f33a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1682 (liquid_dsp: eqrls_cccf_get_bw)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1682) · [LMX adapter: audio.lm2:6841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6841)

- [`audio\dsp\eqrls_cccf_get_weights`](../../docs/core_catalog/bindings/audio.lm2#L12957)

  Get equalizer's internal coefficients

  **Call shape [`eqrls_cccf_get_weights`](../../docs/core_catalog/bindings/audio.lm2#L12957):**

  ```lm2
  audio\dsp\liquid_dsp\eqrls_cccf_get_weights(input__q input__w)
  ```

  **C implementation:** [eqrls.proto.c:329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqrls.proto.c&lang=en#line-329)

  Source: [liquid.h:1663](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1663) · [LMX adapter: audio.lm2:12949](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12949) · [liquid.h:1682](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1682) · [LMX adapter: audio.lm2:12949](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12949)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_80be9f5459eb94b4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1682 (liquid_dsp: eqrls_cccf_get_weights)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1682) · [LMX adapter: audio.lm2:12949](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12949)

- [`audio\dsp\eqrls_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L6863)

  Print equalizer internal state

  **Call shape [`eqrls_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L6863):**

  ```lm2
  audio\dsp\liquid_dsp\eqrls_cccf_print(input__q)
  ```

  **C implementation:** [eqrls.proto.c:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqrls.proto.c&lang=en#line-183)

  Source: [liquid.h:1635](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1635) · [LMX adapter: audio.lm2:6851](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6851) · [liquid.h:1682](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1682) · [LMX adapter: audio.lm2:6851](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6851)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b0f5f58ae4cb5c62).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1682 (liquid_dsp: eqrls_cccf_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1682) · [LMX adapter: audio.lm2:6851](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6851)

- [`audio\dsp\eqrls_cccf_push`](../../docs/core_catalog/bindings/audio.lm2#L12929)

  Push sample into equalizer internal buffer

  **Call shape [`eqrls_cccf_push`](../../docs/core_catalog/bindings/audio.lm2#L12929):**

  ```lm2
  audio\dsp\liquid_dsp\eqrls_cccf_push(input__q input__x)
  ```

  **C implementation:** [eqrls.proto.c:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqrls.proto.c&lang=en#line-236)

  Source: [liquid.h:1647](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1647) · [LMX adapter: audio.lm2:12921](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12921) · [liquid.h:1682](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1682) · [LMX adapter: audio.lm2:12921](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12921)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_cc7f6956362af21a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1682 (liquid_dsp: eqrls_cccf_push)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1682) · [LMX adapter: audio.lm2:12921](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12921)

- [`audio\dsp\eqrls_cccf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L13003)

  Re-create EQ initialized with external coefficients

  **Call shape [`eqrls_cccf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L13003):**

  ```lm2
  audio\dsp\liquid_dsp\eqrls_cccf_recreate(input__q input__h input__n)
  ```

  **C implementation:** [eqrls.proto.c:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqrls.proto.c&lang=en#line-105)

  Source: [liquid.h:1618](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1618) · [LMX adapter: audio.lm2:12993](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12993) · [liquid.h:1682](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1682) · [LMX adapter: audio.lm2:12993](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12993)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6d3ed6fd1fe018b1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1682 (liquid_dsp: eqrls_cccf_recreate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1682) · [LMX adapter: audio.lm2:12993](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12993)

- [`audio\dsp\eqrls_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L6869)

  Reset equalizer object, clearing internal state

  **Call shape [`eqrls_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L6869):**

  ```lm2
  audio\dsp\liquid_dsp\eqrls_cccf_reset(input__q)
  ```

  **C implementation:** [eqrls.proto.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqrls.proto.c&lang=en#line-191)

  Source: [liquid.h:1632](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1632) · [LMX adapter: audio.lm2:6851](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6851) · [liquid.h:1682](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1682) · [LMX adapter: audio.lm2:6851](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6851)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f8a2b22703ea8824).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1682 (liquid_dsp: eqrls_cccf_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1682) · [LMX adapter: audio.lm2:6851](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6851)

- [`audio\dsp\eqrls_cccf_set_bw`](../../docs/core_catalog/bindings/audio.lm2#L12916)

  Set equalizer learning rate

  **Call shape [`eqrls_cccf_set_bw`](../../docs/core_catalog/bindings/audio.lm2#L12916):**

  ```lm2
  audio\dsp\liquid_dsp\eqrls_cccf_set_bw(input__q input__mu)
  ```

  **C implementation:** [eqrls.proto.c:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqrls.proto.c&lang=en#line-222)

  Source: [liquid.h:1641](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1641) · [LMX adapter: audio.lm2:12908](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12908) · [liquid.h:1682](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1682) · [LMX adapter: audio.lm2:12908](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12908)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_70f652686adc6da2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1682 (liquid_dsp: eqrls_cccf_set_bw)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1682) · [LMX adapter: audio.lm2:12908](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12908)

- [`audio\dsp\eqrls_cccf_step`](../../docs/core_catalog/bindings/audio.lm2#L12944)

  Step through one cycle of equalizer training

  **Call shape [`eqrls_cccf_step`](../../docs/core_catalog/bindings/audio.lm2#L12944):**

  ```lm2
  audio\dsp\liquid_dsp\eqrls_cccf_step(input__q input__d input__d_hat)
  ```

  **C implementation:** [eqrls.proto.c:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqrls.proto.c&lang=en#line-262)

  Source: [liquid.h:1657](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1657) · [LMX adapter: audio.lm2:12934](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12934) · [liquid.h:1682](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1682) · [LMX adapter: audio.lm2:12934](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12934)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_386f730c8809f923).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1682 (liquid_dsp: eqrls_cccf_step)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1682) · [LMX adapter: audio.lm2:12934](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12934)

- [`audio\dsp\eqrls_cccf_train`](../../docs/core_catalog/bindings/audio.lm2#L12988)

  Train equalizer object on group of samples

  **Call shape [`eqrls_cccf_train`](../../docs/core_catalog/bindings/audio.lm2#L12988):**

  ```lm2
  audio\dsp\liquid_dsp\eqrls_cccf_train(input__q input__w input__x input__d input__n)
  ```

  **C implementation:** [eqrls.proto.c:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqrls.proto.c&lang=en#line-345)

  Source: [liquid.h:1669](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1669) · [LMX adapter: audio.lm2:12974](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12974) · [liquid.h:1682](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1682) · [LMX adapter: audio.lm2:12974](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12974)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_02e7313ab1671ab3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1682 (liquid_dsp: eqrls_cccf_train)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1682) · [LMX adapter: audio.lm2:12974](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12974)

- [`audio\dsp\eqrls_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L6890)

  Copy object including all internal objects and state

  **Call shape [`eqrls_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L6890):**

  ```lm2
  audio\dsp\liquid_dsp\eqrls_rrrf_copy(input__q)
  ```

  **C implementation:** [eqrls.proto.c:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqrls.proto.c&lang=en#line-131)

  Source: [liquid.h:1626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1626) · [LMX adapter: audio.lm2:6884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6884) · [liquid.h:1681](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1681) · [LMX adapter: audio.lm2:6884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6884)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_19bb26f5cf77495c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1681 (liquid_dsp: eqrls_rrrf_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1681) · [LMX adapter: audio.lm2:6884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6884)

- [`audio\dsp\eqrls_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L20680)

  Create RLS EQ initialized with external coefficients

  **Call shape [`eqrls_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L20680):**

  ```lm2
  audio\dsp\liquid_dsp\eqrls_rrrf_create(input__h input__n)
  ```

  **C implementation:** [eqrls.proto.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqrls.proto.c&lang=en#line-55)

  Source: [liquid.h:1612](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1612) · [LMX adapter: audio.lm2:20672](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20672) · [liquid.h:1681](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1681) · [LMX adapter: audio.lm2:20672](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20672)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_79415f0aa264534d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1681 (liquid_dsp: eqrls_rrrf_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1681) · [LMX adapter: audio.lm2:20672](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20672)

- [`audio\dsp\eqrls_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6910)

  Destroy equalizer object, freeing all internal memory

  **Call shape [`eqrls_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6910):**

  ```lm2
  audio\dsp\liquid_dsp\eqrls_rrrf_destroy(input__q)
  ```

  **C implementation:** [eqrls.proto.c:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqrls.proto.c&lang=en#line-160)

  Source: [liquid.h:1629](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1629) · [LMX adapter: audio.lm2:6904](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6904) · [liquid.h:1681](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1681) · [LMX adapter: audio.lm2:6904](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6904)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_819cce0f8e6d47ce).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1681 (liquid_dsp: eqrls_rrrf_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1681) · [LMX adapter: audio.lm2:6904](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6904)

- [`audio\dsp\eqrls_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L13068)

  Execute internal dot product and return result

  **Call shape [`eqrls_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L13068):**

  ```lm2
  audio\dsp\liquid_dsp\eqrls_rrrf_execute(input__q input__y)
  ```

  **C implementation:** [eqrls.proto.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqrls.proto.c&lang=en#line-247)

  Source: [liquid.h:1652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1652) · [LMX adapter: audio.lm2:13060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13060) · [liquid.h:1681](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1681) · [LMX adapter: audio.lm2:13060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13060)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a2ae5da8bc761748).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1681 (liquid_dsp: eqrls_rrrf_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1681) · [LMX adapter: audio.lm2:13060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13060)

- [`audio\dsp\eqrls_rrrf_get_bw`](../../docs/core_catalog/bindings/audio.lm2#L6900)

  Get equalizer learning rate

  **Call shape [`eqrls_rrrf_get_bw`](../../docs/core_catalog/bindings/audio.lm2#L6900):**

  ```lm2
  audio\dsp\liquid_dsp\eqrls_rrrf_get_bw(input__q)
  ```

  **C implementation:** [eqrls.proto.c:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqrls.proto.c&lang=en#line-214)

  Source: [liquid.h:1638](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1638) · [LMX adapter: audio.lm2:6894](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6894) · [liquid.h:1681](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1681) · [LMX adapter: audio.lm2:6894](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6894)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b61e517c2bec2be8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1681 (liquid_dsp: eqrls_rrrf_get_bw)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1681) · [LMX adapter: audio.lm2:6894](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6894)

- [`audio\dsp\eqrls_rrrf_get_weights`](../../docs/core_catalog/bindings/audio.lm2#L13056)

  Get equalizer's internal coefficients

  **Call shape [`eqrls_rrrf_get_weights`](../../docs/core_catalog/bindings/audio.lm2#L13056):**

  ```lm2
  audio\dsp\liquid_dsp\eqrls_rrrf_get_weights(input__q input__w)
  ```

  **C implementation:** [eqrls.proto.c:329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqrls.proto.c&lang=en#line-329)

  Source: [liquid.h:1663](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1663) · [LMX adapter: audio.lm2:13048](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13048) · [liquid.h:1681](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1681) · [LMX adapter: audio.lm2:13048](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13048)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_995146e29544380d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1681 (liquid_dsp: eqrls_rrrf_get_weights)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1681) · [LMX adapter: audio.lm2:13048](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13048)

- [`audio\dsp\eqrls_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L6916)

  Print equalizer internal state

  **Call shape [`eqrls_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L6916):**

  ```lm2
  audio\dsp\liquid_dsp\eqrls_rrrf_print(input__q)
  ```

  **C implementation:** [eqrls.proto.c:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqrls.proto.c&lang=en#line-183)

  Source: [liquid.h:1635](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1635) · [LMX adapter: audio.lm2:6904](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6904) · [liquid.h:1681](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1681) · [LMX adapter: audio.lm2:6904](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6904)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d00bac2af0818e21).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1681 (liquid_dsp: eqrls_rrrf_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1681) · [LMX adapter: audio.lm2:6904](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6904)

- [`audio\dsp\eqrls_rrrf_push`](../../docs/core_catalog/bindings/audio.lm2#L13028)

  Push sample into equalizer internal buffer

  **Call shape [`eqrls_rrrf_push`](../../docs/core_catalog/bindings/audio.lm2#L13028):**

  ```lm2
  audio\dsp\liquid_dsp\eqrls_rrrf_push(input__q input__x)
  ```

  **C implementation:** [eqrls.proto.c:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqrls.proto.c&lang=en#line-236)

  Source: [liquid.h:1647](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1647) · [LMX adapter: audio.lm2:13020](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13020) · [liquid.h:1681](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1681) · [LMX adapter: audio.lm2:13020](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13020)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_14e730e4d1c4020e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1681 (liquid_dsp: eqrls_rrrf_push)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1681) · [LMX adapter: audio.lm2:13020](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13020)

- [`audio\dsp\eqrls_rrrf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L13102)

  Re-create EQ initialized with external coefficients

  **Call shape [`eqrls_rrrf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L13102):**

  ```lm2
  audio\dsp\liquid_dsp\eqrls_rrrf_recreate(input__q input__h input__n)
  ```

  **C implementation:** [eqrls.proto.c:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqrls.proto.c&lang=en#line-105)

  Source: [liquid.h:1618](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1618) · [LMX adapter: audio.lm2:13092](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13092) · [liquid.h:1681](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1681) · [LMX adapter: audio.lm2:13092](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13092)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d7f769670288b0c8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1681 (liquid_dsp: eqrls_rrrf_recreate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1681) · [LMX adapter: audio.lm2:13092](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13092)

- [`audio\dsp\eqrls_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L6922)

  Reset equalizer object, clearing internal state

  **Call shape [`eqrls_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L6922):**

  ```lm2
  audio\dsp\liquid_dsp\eqrls_rrrf_reset(input__q)
  ```

  **C implementation:** [eqrls.proto.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqrls.proto.c&lang=en#line-191)

  Source: [liquid.h:1632](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1632) · [LMX adapter: audio.lm2:6904](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6904) · [liquid.h:1681](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1681) · [LMX adapter: audio.lm2:6904](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6904)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1d9a1d305a9da943).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1681 (liquid_dsp: eqrls_rrrf_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1681) · [LMX adapter: audio.lm2:6904](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6904)

- [`audio\dsp\eqrls_rrrf_set_bw`](../../docs/core_catalog/bindings/audio.lm2#L13016)

  Set equalizer learning rate

  **Call shape [`eqrls_rrrf_set_bw`](../../docs/core_catalog/bindings/audio.lm2#L13016):**

  ```lm2
  audio\dsp\liquid_dsp\eqrls_rrrf_set_bw(input__q input__mu)
  ```

  **C implementation:** [eqrls.proto.c:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqrls.proto.c&lang=en#line-222)

  Source: [liquid.h:1641](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1641) · [LMX adapter: audio.lm2:13008](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13008) · [liquid.h:1681](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1681) · [LMX adapter: audio.lm2:13008](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13008)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_12b657db7cd2ea65).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1681 (liquid_dsp: eqrls_rrrf_set_bw)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1681) · [LMX adapter: audio.lm2:13008](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13008)

- [`audio\dsp\eqrls_rrrf_step`](../../docs/core_catalog/bindings/audio.lm2#L13043)

  Step through one cycle of equalizer training

  **Call shape [`eqrls_rrrf_step`](../../docs/core_catalog/bindings/audio.lm2#L13043):**

  ```lm2
  audio\dsp\liquid_dsp\eqrls_rrrf_step(input__q input__d input__d_hat)
  ```

  **C implementation:** [eqrls.proto.c:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqrls.proto.c&lang=en#line-262)

  Source: [liquid.h:1657](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1657) · [LMX adapter: audio.lm2:13033](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13033) · [liquid.h:1681](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1681) · [LMX adapter: audio.lm2:13033](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13033)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_42b9b7dbac6011e8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1681 (liquid_dsp: eqrls_rrrf_step)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1681) · [LMX adapter: audio.lm2:13033](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13033)

- [`audio\dsp\eqrls_rrrf_train`](../../docs/core_catalog/bindings/audio.lm2#L13087)

  Train equalizer object on group of samples

  **Call shape [`eqrls_rrrf_train`](../../docs/core_catalog/bindings/audio.lm2#L13087):**

  ```lm2
  audio\dsp\liquid_dsp\eqrls_rrrf_train(input__q input__w input__x input__d input__n)
  ```

  **C implementation:** [eqrls.proto.c:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqrls.proto.c&lang=en#line-345)

  Source: [liquid.h:1669](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1669) · [LMX adapter: audio.lm2:13073](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13073) · [liquid.h:1681](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1681) · [LMX adapter: audio.lm2:13073](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13073)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f894de95f9f69f4d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1681 (liquid_dsp: eqrls_rrrf_train)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1681) · [LMX adapter: audio.lm2:13073](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13073)

<a id="family-dsp-pilot"></a>
### Pilot symbols

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_payload_len`, `_pilot_spacing` | Payload symbol count and pilot spacing. |
| `_payload`, `_frame` | Payload symbols and pilot-bearing frame; the generator inserts pilots, the synchronizer recovers payload symbols. |

- [`audio\dsp\qpilot_num_pilots`](../../docs/core_catalog/bindings/audio.lm2#L33509)

  pilot generator/synchronizer for packet burst recovery

  **Call shape [`qpilot_num_pilots`](../../docs/core_catalog/bindings/audio.lm2#L33509):**

  ```lm2
  audio\dsp\liquid_dsp\qpilot_num_pilots(input__payload_len input__pilot_spacing)
  ```

  <a id="worked-capi_a10607e0bdf2f85c"></a>
  **LMX example · `qpilot_num_pilots`**

  Add pilots at a spacing of 8 to a 64-symbol payload.

  ```lm2
  uint: payload := 64
  uint: spacing := 8
  uint: pilots := audio\dsp\liquid_dsp\qpilot_num_pilots(payload spacing)
  uint: total := payload + pilots
  ```

  The full frame includes both payload and pilot symbols.

  <details>
  <summary>Details from the library documentation</summary>

  get number of pilots in frame

  get number of pilots in frame

  </details>

  **C implementation:** [qpilotgen.c:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpilotgen.c&lang=en#line-34)

  Source: [qpilotgen.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpilotgen.c&lang=en#line-33) · [liquid.h:5955](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5955) · [LMX adapter: audio.lm2:33492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-33492)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a10607e0bdf2f85c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5960 (liquid_dsp: qpilot_num_pilots)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5960) · [LMX adapter: audio.lm2:33492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-33492)

- [`audio\dsp\qpilotgen_copy`](../../docs/core_catalog/bindings/audio.lm2#L30220)

  Copy object including all internal objects and state

  **Call shape [`qpilotgen_copy`](../../docs/core_catalog/bindings/audio.lm2#L30220):**

  ```lm2
  audio\dsp\liquid_dsp\qpilotgen_copy(input__q)
  ```

  **C implementation:** [qpilotgen.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpilotgen.c&lang=en#line-121)

  Source: [qpilotgen.c:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpilotgen.c&lang=en#line-120) · [liquid.h:5981](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5981) · [LMX adapter: audio.lm2:30214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30214)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9fefb8f68bcdf842).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5982 (liquid_dsp: qpilotgen_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5982) · [LMX adapter: audio.lm2:30214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30214)

- [`audio\dsp\qpilotgen_create`](../../docs/core_catalog/bindings/audio.lm2#L33522)

  Create packet encoder object

  **Call shape [`qpilotgen_create`](../../docs/core_catalog/bindings/audio.lm2#L33522):**

  ```lm2
  audio\dsp\liquid_dsp\qpilotgen_create(input__payload_len input__pilot_spacing)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  create packet encoder

  </details>

  **C implementation:** [qpilotgen.c:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpilotgen.c&lang=en#line-60)

  Source: [qpilotgen.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpilotgen.c&lang=en#line-59) · [liquid.h:5972](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5972) · [LMX adapter: audio.lm2:33513](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-33513)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_14ca1b0a873ea700).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5973 (liquid_dsp: qpilotgen_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5973) · [LMX adapter: audio.lm2:33513](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-33513)

- [`audio\dsp\qpilotgen_destroy`](../../docs/core_catalog/bindings/audio.lm2#L30230)

  Destroy object, freeing all internal memory

  **Call shape [`qpilotgen_destroy`](../../docs/core_catalog/bindings/audio.lm2#L30230):**

  ```lm2
  audio\dsp\liquid_dsp\qpilotgen_destroy(input__q)
  ```

  **C implementation:** [qpilotgen.c:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpilotgen.c&lang=en#line-131)

  Source: [liquid.h:5984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5984) · [LMX adapter: audio.lm2:30224](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30224) · [liquid.h:5985](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5985) · [LMX adapter: audio.lm2:30224](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30224)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3864201695c2b91c).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5985 (liquid_dsp: qpilotgen_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5985) · [LMX adapter: audio.lm2:30224](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30224)

- [`audio\dsp\qpilotgen_execute`](../../docs/core_catalog/bindings/audio.lm2#L19477)

  Insert pilot symbols on input sequence

  **Call shape [`qpilotgen_execute`](../../docs/core_catalog/bindings/audio.lm2#L19477):**

  ```lm2
  audio\dsp\liquid_dsp\qpilotgen_execute(input__q input__payload input__frame)
  ```

  **C implementation:** [qpilotgen.c:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpilotgen.c&lang=en#line-159)

  Source: [liquid.h:5996](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5996) · [LMX adapter: audio.lm2:19467](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19467) · [liquid.h:6000](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6000) · [LMX adapter: audio.lm2:19467](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19467)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_26b5a663d8de8961).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6000 (liquid_dsp: qpilotgen_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6000) · [LMX adapter: audio.lm2:19467](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19467)

- [`audio\dsp\qpilotgen_print`](../../docs/core_catalog/bindings/audio.lm2#L30236)

  Print packet generator to stdout

  **Call shape [`qpilotgen_print`](../../docs/core_catalog/bindings/audio.lm2#L30236):**

  ```lm2
  audio\dsp\liquid_dsp\qpilotgen_print(input__q)
  ```

  **C implementation:** [qpilotgen.c:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpilotgen.c&lang=en#line-143)

  Source: [liquid.h:5990](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5990) · [LMX adapter: audio.lm2:30224](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30224) · [liquid.h:5991](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5991) · [LMX adapter: audio.lm2:30224](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30224)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_24fb32d15ad93cde).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5991 (liquid_dsp: qpilotgen_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5991) · [LMX adapter: audio.lm2:30224](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30224)

- [`audio\dsp\qpilotgen_recreate`](../../docs/core_catalog/bindings/audio.lm2#L19493)

  Re-create packet encoder object

  **Call shape [`qpilotgen_recreate`](../../docs/core_catalog/bindings/audio.lm2#L19493):**

  ```lm2
  audio\dsp\liquid_dsp\qpilotgen_recreate(input__q input__payload_len input__pilot_spacing)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  recreate packet encoder

  </details>

  **C implementation:** [qpilotgen.c:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpilotgen.c&lang=en#line-106)

  Source: [qpilotgen.c:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpilotgen.c&lang=en#line-105) · [liquid.h:5976](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5976) · [LMX adapter: audio.lm2:19482](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19482)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_24c8820539cf7679).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5977 (liquid_dsp: qpilotgen_recreate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5977) · [LMX adapter: audio.lm2:19482](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19482)

- [`audio\dsp\qpilotgen_reset`](../../docs/core_catalog/bindings/audio.lm2#L30242)

  Reset packet generator to original state

  **Call shape [`qpilotgen_reset`](../../docs/core_catalog/bindings/audio.lm2#L30242):**

  ```lm2
  audio\dsp\liquid_dsp\qpilotgen_reset(input__q)
  ```

  **C implementation:** [qpilotgen.c:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpilotgen.c&lang=en#line-138)

  Source: [liquid.h:5987](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5987) · [LMX adapter: audio.lm2:30224](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30224) · [liquid.h:5988](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5988) · [LMX adapter: audio.lm2:30224](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30224)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3557e0dd01abfdf3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5988 (liquid_dsp: qpilotgen_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5988) · [LMX adapter: audio.lm2:30224](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30224)

- [`audio\dsp\qpilotsync_copy`](../../docs/core_catalog/bindings/audio.lm2#L30273)

  Copy object including all internal objects and state

  **Call shape [`qpilotsync_copy`](../../docs/core_catalog/bindings/audio.lm2#L30273):**

  ```lm2
  audio\dsp\liquid_dsp\qpilotsync_copy(input__q)
  ```

  **C implementation:** [qpilotsync.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpilotsync.c&lang=en#line-121)

  Source: [qpilotsync.c:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpilotsync.c&lang=en#line-120) · [liquid.h:6017](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6017) · [LMX adapter: audio.lm2:30267](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30267)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2228b7fb965f03f7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6018 (liquid_dsp: qpilotsync_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6018) · [LMX adapter: audio.lm2:30267](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30267)

- [`audio\dsp\qpilotsync_create`](../../docs/core_catalog/bindings/audio.lm2#L33535)

  Create packet synchronizer

  **Call shape [`qpilotsync_create`](../../docs/core_catalog/bindings/audio.lm2#L33535):**

  ```lm2
  audio\dsp\liquid_dsp\qpilotsync_create(input__payload_len input__pilot_spacing)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  create packet encoder

  </details>

  **C implementation:** [qpilotsync.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpilotsync.c&lang=en#line-55)

  Source: [qpilotsync.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpilotsync.c&lang=en#line-54) · [liquid.h:6008](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6008) · [LMX adapter: audio.lm2:33526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-33526)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_81549f1e3872716e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6009 (liquid_dsp: qpilotsync_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6009) · [LMX adapter: audio.lm2:33526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-33526)

- [`audio\dsp\qpilotsync_destroy`](../../docs/core_catalog/bindings/audio.lm2#L30311)

  Destroy object, freeing all internal memory

  **Call shape [`qpilotsync_destroy`](../../docs/core_catalog/bindings/audio.lm2#L30311):**

  ```lm2
  audio\dsp\liquid_dsp\qpilotsync_destroy(input__q)
  ```

  **C implementation:** [qpilotsync.c:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpilotsync.c&lang=en#line-131)

  Source: [liquid.h:6020](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6020) · [LMX adapter: audio.lm2:30305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30305) · [liquid.h:6021](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6021) · [LMX adapter: audio.lm2:30305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30305)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e215fe1580c62a70).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6021 (liquid_dsp: qpilotsync_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6021) · [LMX adapter: audio.lm2:30305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30305)

- [`audio\dsp\qpilotsync_execute`](../../docs/core_catalog/bindings/audio.lm2#L19508)

  Recover frame symbols from received frame

  **Call shape [`qpilotsync_execute`](../../docs/core_catalog/bindings/audio.lm2#L19508):**

  ```lm2
  audio\dsp\liquid_dsp\qpilotsync_execute(input__q input__frame input__payload)
  ```

  **C implementation:** [qpilotsync.c:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpilotsync.c&lang=en#line-176)

  Source: [liquid.h:6032](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6032) · [LMX adapter: audio.lm2:19498](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19498) · [liquid.h:6036](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6036) · [LMX adapter: audio.lm2:19498](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19498)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a657aa47a9fa7182).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6036 (liquid_dsp: qpilotsync_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6036) · [LMX adapter: audio.lm2:19498](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19498)

- [`audio\dsp\qpilotsync_get_dphi`](../../docs/core_catalog/bindings/audio.lm2#L30283)

  Get estimate of carrier frequency offset [radians/sample]

  **Call shape [`qpilotsync_get_dphi`](../../docs/core_catalog/bindings/audio.lm2#L30283):**

  ```lm2
  audio\dsp\liquid_dsp\qpilotsync_get_dphi(input__q)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  get estimates

  </details>

  **C implementation:** [qpilotsync.c:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpilotsync.c&lang=en#line-293)

  Source: [qpilotsync.c:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpilotsync.c&lang=en#line-292) · [liquid.h:6040](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6040) · [LMX adapter: audio.lm2:30277](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30277)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_bfeea50a6807e336).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6041 (liquid_dsp: qpilotsync_get_dphi)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6041) · [LMX adapter: audio.lm2:30277](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30277)

- [`audio\dsp\qpilotsync_get_evm`](../../docs/core_catalog/bindings/audio.lm2#L30289)

  get estimate of error vector magnitude [dB]

  **Call shape [`qpilotsync_get_evm`](../../docs/core_catalog/bindings/audio.lm2#L30289):**

  ```lm2
  audio\dsp\liquid_dsp\qpilotsync_get_evm(input__q)
  ```

  **C implementation:** [qpilotsync.c:308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpilotsync.c&lang=en#line-308)

  Source: [liquid.h:6049](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6049) · [LMX adapter: audio.lm2:30277](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30277) · [liquid.h:6050](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6050) · [LMX adapter: audio.lm2:30277](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30277)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a71352b8ed358aa5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6050 (liquid_dsp: qpilotsync_get_evm)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6050) · [LMX adapter: audio.lm2:30277](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30277)

- [`audio\dsp\qpilotsync_get_gain`](../../docs/core_catalog/bindings/audio.lm2#L30295)

  get estimate of signal gain (linear)

  **Call shape [`qpilotsync_get_gain`](../../docs/core_catalog/bindings/audio.lm2#L30295):**

  ```lm2
  audio\dsp\liquid_dsp\qpilotsync_get_gain(input__q)
  ```

  **C implementation:** [qpilotsync.c:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpilotsync.c&lang=en#line-303)

  Source: [liquid.h:6046](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6046) · [LMX adapter: audio.lm2:30277](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30277) · [liquid.h:6047](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6047) · [LMX adapter: audio.lm2:30277](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30277)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_76f6bd2c8e2ff9e8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6047 (liquid_dsp: qpilotsync_get_gain)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6047) · [LMX adapter: audio.lm2:30277](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30277)

- [`audio\dsp\qpilotsync_get_phi`](../../docs/core_catalog/bindings/audio.lm2#L30301)

  Get estimate of carrier phase offset [radians]

  **Call shape [`qpilotsync_get_phi`](../../docs/core_catalog/bindings/audio.lm2#L30301):**

  ```lm2
  audio\dsp\liquid_dsp\qpilotsync_get_phi(input__q)
  ```

  **C implementation:** [qpilotsync.c:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpilotsync.c&lang=en#line-298)

  Source: [liquid.h:6043](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6043) · [LMX adapter: audio.lm2:30277](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30277) · [liquid.h:6044](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6044) · [LMX adapter: audio.lm2:30277](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30277)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f92bb3f426db2998).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6044 (liquid_dsp: qpilotsync_get_phi)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6044) · [LMX adapter: audio.lm2:30277](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30277)

- [`audio\dsp\qpilotsync_print`](../../docs/core_catalog/bindings/audio.lm2#L30317)

  Print packet generator to stdout

  **Call shape [`qpilotsync_print`](../../docs/core_catalog/bindings/audio.lm2#L30317):**

  ```lm2
  audio\dsp\liquid_dsp\qpilotsync_print(input__q)
  ```

  **C implementation:** [qpilotsync.c:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpilotsync.c&lang=en#line-160)

  Source: [liquid.h:6026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6026) · [LMX adapter: audio.lm2:30305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30305) · [liquid.h:6027](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6027) · [LMX adapter: audio.lm2:30305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30305)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_af66e62077e21e08).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6027 (liquid_dsp: qpilotsync_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6027) · [LMX adapter: audio.lm2:30305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30305)

- [`audio\dsp\qpilotsync_recreate`](../../docs/core_catalog/bindings/audio.lm2#L19524)

  Re-create packet synchronizer

  **Call shape [`qpilotsync_recreate`](../../docs/core_catalog/bindings/audio.lm2#L19524):**

  ```lm2
  audio\dsp\liquid_dsp\qpilotsync_recreate(input__q input__payload_len input__pilot_spacing)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  recreate packet encoder

  </details>

  **C implementation:** [qpilotsync.c:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpilotsync.c&lang=en#line-106)

  Source: [qpilotsync.c:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpilotsync.c&lang=en#line-105) · [liquid.h:6012](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6012) · [LMX adapter: audio.lm2:19513](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19513)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_95d25b7c07bcd435).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6013 (liquid_dsp: qpilotsync_recreate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6013) · [LMX adapter: audio.lm2:19513](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19513)

- [`audio\dsp\qpilotsync_reset`](../../docs/core_catalog/bindings/audio.lm2#L30323)

  Reset packet synchronizer to original state

  **Call shape [`qpilotsync_reset`](../../docs/core_catalog/bindings/audio.lm2#L30323):**

  ```lm2
  audio\dsp\liquid_dsp\qpilotsync_reset(input__q)
  ```

  **C implementation:** [qpilotsync.c:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpilotsync.c&lang=en#line-146)

  Source: [liquid.h:6023](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6023) · [LMX adapter: audio.lm2:30305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30305) · [liquid.h:6024](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6024) · [LMX adapter: audio.lm2:30305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30305)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_71973c890bb372a1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:6024 (liquid_dsp: qpilotsync_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6024) · [LMX adapter: audio.lm2:30305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30305)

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

- [`audio\dsp\symsync_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L32216)

  Copy object including all internal objects and state

  **Call shape [`symsync_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L32216):**

  ```lm2
  audio\dsp\liquid_dsp\symsync_crcf_copy(input__q)
  ```

  **C implementation:** [symsync.proto.c:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fsymsync.proto.c&lang=en#line-252)

  Source: [liquid.h:5487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5487) · [LMX adapter: audio.lm2:32209](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32209) · [liquid.h:5553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5553) · [LMX adapter: audio.lm2:32209](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32209)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5fd6328507ee31fd).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5553 (liquid_dsp: symsync_crcf_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5553) · [LMX adapter: audio.lm2:32209](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32209)

- [`audio\dsp\symsync_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L27845)

  Create synchronizer object from external coefficients

  **Call shape [`symsync_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L27845):**

  ```lm2
  audio\dsp\liquid_dsp\symsync_crcf_create(input__k input__M input__h input__h_len)
  ```

  **C implementation:** [symsync.proto.c:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fsymsync.proto.c&lang=en#line-101)

  Source: [liquid.h:5454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5454) · [LMX adapter: audio.lm2:27833](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27833) · [liquid.h:5553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5553) · [LMX adapter: audio.lm2:27833](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27833)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f0df90e2ec458f80).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5553 (liquid_dsp: symsync_crcf_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5553) · [LMX adapter: audio.lm2:27833](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27833)

- [`audio\dsp\symsync_crcf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L27691)

  Create symsync using Kaiser filter interpolator. This is useful when the input signal has its matched filter applied already.

  **Call shape [`symsync_crcf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L27691):**

  ```lm2
  audio\dsp\liquid_dsp\symsync_crcf_create_kaiser(input__k input__m input__beta input__M)
  ```

  **C implementation:** [symsync.proto.c:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fsymsync.proto.c&lang=en#line-214)

  Source: [liquid.h:5476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5476) · [LMX adapter: audio.lm2:27678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27678) · [liquid.h:5553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5553) · [LMX adapter: audio.lm2:27678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27678)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_bc426ede09d44997).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Window function](https://en.wikipedia.org/wiki/Window_function) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5553 (liquid_dsp: symsync_crcf_create_kaiser)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5553) · [LMX adapter: audio.lm2:27678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27678)

- [`audio\dsp\symsync_crcf_create_rnyquist`](../../docs/core_catalog/bindings/audio.lm2#L17319)

  Create square-root Nyquist symbol synchronizer from prototype

  **Call shape [`symsync_crcf_create_rnyquist`](../../docs/core_catalog/bindings/audio.lm2#L17319):**

  ```lm2
  audio\dsp\liquid_dsp\symsync_crcf_create_rnyquist(input__type input__k input__m input__beta input__M)
  ```

  **C implementation:** [symsync.proto.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fsymsync.proto.c&lang=en#line-175)

  Source: [liquid.h:5464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5464) · [LMX adapter: audio.lm2:17305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17305) · [liquid.h:5553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5553) · [LMX adapter: audio.lm2:17305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17305)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_04aceeb1f5c79230).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5553 (liquid_dsp: symsync_crcf_create_rnyquist)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5553) · [LMX adapter: audio.lm2:17305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17305)

- [`audio\dsp\symsync_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L32252)

  Destroy symsync object, freeing all internal memory

  **Call shape [`symsync_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L32252):**

  ```lm2
  audio\dsp\liquid_dsp\symsync_crcf_destroy(input__q)
  ```

  **C implementation:** [symsync.proto.c:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fsymsync.proto.c&lang=en#line-274)

  Source: [liquid.h:5490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5490) · [LMX adapter: audio.lm2:32245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32245) · [liquid.h:5553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5553) · [LMX adapter: audio.lm2:32245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32245)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1c9c2ffa940577eb).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5553 (liquid_dsp: symsync_crcf_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5553) · [LMX adapter: audio.lm2:32245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32245)

- [`audio\dsp\symsync_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L25408)

  Execute synchronizer on input data array

  **Call shape [`symsync_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L25408):**

  ```lm2
  audio\dsp\liquid_dsp\symsync_crcf_execute(input__q input__x input__nx input__y input__ny)
  ```

  **C implementation:** [symsync.proto.c:429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fsymsync.proto.c&lang=en#line-429)

  Source: [liquid.h:5536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5536) · [LMX adapter: audio.lm2:25394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25394) · [liquid.h:5553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5553) · [LMX adapter: audio.lm2:25394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25394)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a915c8e9e96f516c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5553 (liquid_dsp: symsync_crcf_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5553) · [LMX adapter: audio.lm2:25394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25394)

- [`audio\dsp\symsync_crcf_get_del`](../../docs/core_catalog/bindings/audio.lm2#L32227)

  Get synchronizer internal delta step size

  **Call shape [`symsync_crcf_get_del`](../../docs/core_catalog/bindings/audio.lm2#L32227):**

  ```lm2
  audio\dsp\liquid_dsp\symsync_crcf_get_del(input__q)
  ```

  **C implementation:** [symsync.proto.c:409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fsymsync.proto.c&lang=en#line-409)

  Source: [liquid.h:5530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5530) · [LMX adapter: audio.lm2:32220](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32220) · [liquid.h:5553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5553) · [LMX adapter: audio.lm2:32220](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32220)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4f5b816d9dd9bb61).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5553 (liquid_dsp: symsync_crcf_get_del)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5553) · [LMX adapter: audio.lm2:32220](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32220)

- [`audio\dsp\symsync_crcf_get_rate`](../../docs/core_catalog/bindings/audio.lm2#L32234)

  Get synchronizer internal resampling rate

  **Call shape [`symsync_crcf_get_rate`](../../docs/core_catalog/bindings/audio.lm2#L32234):**

  ```lm2
  audio\dsp\liquid_dsp\symsync_crcf_get_rate(input__q)
  ```

  <a id="worked-capi_d277b765b94fd27b"></a>
  **LMX example · `symsync_crcf_get_rate`**

  Measure how far the result of `symsync_crcf_get_rate` lies from `reference`.

  ```lm2
  float: observed := audio\dsp\liquid_dsp\symsync_crcf_get_rate(_q)
  float: difference := observed - reference
  ```

  The sign gives the direction. For 2.5 and 2 the difference is 0.5.

  **C implementation:** [symsync.proto.c:394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fsymsync.proto.c&lang=en#line-394)

  Source: [liquid.h:5524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5524) · [LMX adapter: audio.lm2:32220](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32220) · [liquid.h:5553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5553) · [LMX adapter: audio.lm2:32220](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32220)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d277b765b94fd27b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5553 (liquid_dsp: symsync_crcf_get_rate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5553) · [LMX adapter: audio.lm2:32220](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32220)

- [`audio\dsp\symsync_crcf_get_tau`](../../docs/core_catalog/bindings/audio.lm2#L32241)

  Return instantaneous fractional timing offset estimate

  **Call shape [`symsync_crcf_get_tau`](../../docs/core_catalog/bindings/audio.lm2#L32241):**

  ```lm2
  audio\dsp\liquid_dsp\symsync_crcf_get_tau(input__q)
  ```

  **C implementation:** [symsync.proto.c:388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fsymsync.proto.c&lang=en#line-388)

  Source: [liquid.h:5521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5521) · [LMX adapter: audio.lm2:32220](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32220) · [liquid.h:5553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5553) · [LMX adapter: audio.lm2:32220](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32220)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4a496f7b8460380b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5553 (liquid_dsp: symsync_crcf_get_tau)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5553) · [LMX adapter: audio.lm2:32220](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32220)

- [`audio\dsp\symsync_crcf_is_locked`](../../docs/core_catalog/bindings/audio.lm2#L32260)

  Check the lock state of the symbol synchronizer's loop control, returning 1 if the object is locked, 0 if unlocked.

  **Call shape [`symsync_crcf_is_locked`](../../docs/core_catalog/bindings/audio.lm2#L32260):**

  ```lm2
  audio\dsp\liquid_dsp\symsync_crcf_is_locked(input__q)
  ```

  **C implementation:** [symsync.proto.c:332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fsymsync.proto.c&lang=en#line-332)

  Source: [liquid.h:5505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5505) · [LMX adapter: audio.lm2:32245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32245) · [liquid.h:5553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5553) · [LMX adapter: audio.lm2:32245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32245)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c0846bd16cf44146).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5553 (liquid_dsp: symsync_crcf_is_locked)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5553) · [LMX adapter: audio.lm2:32245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32245)

- [`audio\dsp\symsync_crcf_lock`](../../docs/core_catalog/bindings/audio.lm2#L32267)

  Lock the symbol synchronizer's loop control

  **Call shape [`symsync_crcf_lock`](../../docs/core_catalog/bindings/audio.lm2#L32267):**

  ```lm2
  audio\dsp\liquid_dsp\symsync_crcf_lock(input__q)
  ```

  **C implementation:** [symsync.proto.c:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fsymsync.proto.c&lang=en#line-318)

  Source: [liquid.h:5499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5499) · [LMX adapter: audio.lm2:32245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32245) · [liquid.h:5553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5553) · [LMX adapter: audio.lm2:32245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32245)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_fd4cf0da7c633dec).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5553 (liquid_dsp: symsync_crcf_lock)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5553) · [LMX adapter: audio.lm2:32245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32245)

- [`audio\dsp\symsync_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L32274)

  Print symsync object's parameters to stdout

  **Call shape [`symsync_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L32274):**

  ```lm2
  audio\dsp\liquid_dsp\symsync_crcf_print(input__q)
  ```

  **C implementation:** [symsync.proto.c:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fsymsync.proto.c&lang=en#line-289)

  Source: [liquid.h:5493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5493) · [LMX adapter: audio.lm2:32245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32245) · [liquid.h:5553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5553) · [LMX adapter: audio.lm2:32245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32245)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_17dd0dd29a308893).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5553 (liquid_dsp: symsync_crcf_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5553) · [LMX adapter: audio.lm2:32245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32245)

- [`audio\dsp\symsync_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L32281)

  Reset symsync internal state

  **Call shape [`symsync_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L32281):**

  ```lm2
  audio\dsp\liquid_dsp\symsync_crcf_reset(input__q)
  ```

  **C implementation:** [symsync.proto.c:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fsymsync.proto.c&lang=en#line-297)

  Source: [liquid.h:5496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5496) · [LMX adapter: audio.lm2:32245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32245) · [liquid.h:5553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5553) · [LMX adapter: audio.lm2:32245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32245)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6e920f615ce2e466).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5553 (liquid_dsp: symsync_crcf_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5553) · [LMX adapter: audio.lm2:32245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32245)

- [`audio\dsp\symsync_crcf_set_del`](../../docs/core_catalog/bindings/audio.lm2#L25376)

  Set synchronizer internal delta step size

  **Call shape [`symsync_crcf_set_del`](../../docs/core_catalog/bindings/audio.lm2#L25376):**

  ```lm2
  audio\dsp\liquid_dsp\symsync_crcf_set_del(input__q input__del)
  ```

  **C implementation:** [symsync.proto.c:415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fsymsync.proto.c&lang=en#line-415)

  Source: [liquid.h:5533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5533) · [LMX adapter: audio.lm2:25367](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25367) · [liquid.h:5553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5553) · [LMX adapter: audio.lm2:25367](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25367)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_725d2ed2417b0e33).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5553 (liquid_dsp: symsync_crcf_set_del)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5553) · [LMX adapter: audio.lm2:25367](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25367)

- [`audio\dsp\symsync_crcf_set_lf_bw`](../../docs/core_catalog/bindings/audio.lm2#L25363)

  Set loop-filter bandwidth

  **Call shape [`symsync_crcf_set_lf_bw`](../../docs/core_catalog/bindings/audio.lm2#L25363):**

  ```lm2
  audio\dsp\liquid_dsp\symsync_crcf_set_lf_bw(input__q input__bt)
  ```

  **C implementation:** [symsync.proto.c:358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fsymsync.proto.c&lang=en#line-358)

  Source: [liquid.h:5515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5515) · [LMX adapter: audio.lm2:25355](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25355) · [liquid.h:5553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5553) · [LMX adapter: audio.lm2:25355](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25355)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b0cf4221e684a0f5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5553 (liquid_dsp: symsync_crcf_set_lf_bw)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5553) · [LMX adapter: audio.lm2:25355](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25355)

- [`audio\dsp\symsync_crcf_set_output_rate`](../../docs/core_catalog/bindings/audio.lm2#L25421)

  Set synchronizer output rate (samples/symbol)

  **Call shape [`symsync_crcf_set_output_rate`](../../docs/core_catalog/bindings/audio.lm2#L25421):**

  ```lm2
  audio\dsp\liquid_dsp\symsync_crcf_set_output_rate(input__q input__k_out)
  ```

  **C implementation:** [symsync.proto.c:340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fsymsync.proto.c&lang=en#line-340)

  Source: [liquid.h:5509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5509) · [LMX adapter: audio.lm2:25413](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25413) · [liquid.h:5553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5553) · [LMX adapter: audio.lm2:25413](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25413)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ac9df4d120f1253f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5553 (liquid_dsp: symsync_crcf_set_output_rate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5553) · [LMX adapter: audio.lm2:25413](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25413)

- [`audio\dsp\symsync_crcf_set_rate`](../../docs/core_catalog/bindings/audio.lm2#L25389)

  Set synchronizer internal resampling rate

  **Call shape [`symsync_crcf_set_rate`](../../docs/core_catalog/bindings/audio.lm2#L25389):**

  ```lm2
  audio\dsp\liquid_dsp\symsync_crcf_set_rate(input__q input__rate)
  ```

  **C implementation:** [symsync.proto.c:400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fsymsync.proto.c&lang=en#line-400)

  Source: [liquid.h:5527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5527) · [LMX adapter: audio.lm2:25380](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25380) · [liquid.h:5553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5553) · [LMX adapter: audio.lm2:25380](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25380)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_643e4c482219b823).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5553 (liquid_dsp: symsync_crcf_set_rate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5553) · [LMX adapter: audio.lm2:25380](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25380)

- [`audio\dsp\symsync_crcf_unlock`](../../docs/core_catalog/bindings/audio.lm2#L32288)

  Unlock the symbol synchronizer's loop control

  **Call shape [`symsync_crcf_unlock`](../../docs/core_catalog/bindings/audio.lm2#L32288):**

  ```lm2
  audio\dsp\liquid_dsp\symsync_crcf_unlock(input__q)
  ```

  **C implementation:** [symsync.proto.c:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fsymsync.proto.c&lang=en#line-325)

  Source: [liquid.h:5502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5502) · [LMX adapter: audio.lm2:32245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32245) · [liquid.h:5553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5553) · [LMX adapter: audio.lm2:32245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32245)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c3bfc2e3d4af6cc2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5553 (liquid_dsp: symsync_crcf_unlock)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5553) · [LMX adapter: audio.lm2:32245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32245)

- [`audio\dsp\symsync_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L32310)

  Copy object including all internal objects and state

  **Call shape [`symsync_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L32310):**

  ```lm2
  audio\dsp\liquid_dsp\symsync_rrrf_copy(input__q)
  ```

  **C implementation:** [symsync.proto.c:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fsymsync.proto.c&lang=en#line-252)

  Source: [liquid.h:5487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5487) · [LMX adapter: audio.lm2:32303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32303) · [liquid.h:5548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5548) · [LMX adapter: audio.lm2:32303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32303)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e9da5046ebf1744a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5548 (liquid_dsp: symsync_rrrf_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5548) · [LMX adapter: audio.lm2:32303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32303)

- [`audio\dsp\symsync_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L27861)

  Create synchronizer object from external coefficients

  **Call shape [`symsync_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L27861):**

  ```lm2
  audio\dsp\liquid_dsp\symsync_rrrf_create(input__k input__M input__h input__h_len)
  ```

  **C implementation:** [symsync.proto.c:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fsymsync.proto.c&lang=en#line-101)

  Source: [liquid.h:5454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5454) · [LMX adapter: audio.lm2:27849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27849) · [liquid.h:5548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5548) · [LMX adapter: audio.lm2:27849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27849)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d379217572531598).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5548 (liquid_dsp: symsync_rrrf_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5548) · [LMX adapter: audio.lm2:27849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27849)

- [`audio\dsp\symsync_rrrf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L27708)

  Create symsync using Kaiser filter interpolator. This is useful when the input signal has its matched filter applied already.

  **Call shape [`symsync_rrrf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L27708):**

  ```lm2
  audio\dsp\liquid_dsp\symsync_rrrf_create_kaiser(input__k input__m input__beta input__M)
  ```

  **C implementation:** [symsync.proto.c:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fsymsync.proto.c&lang=en#line-214)

  Source: [liquid.h:5476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5476) · [LMX adapter: audio.lm2:27695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27695) · [liquid.h:5548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5548) · [LMX adapter: audio.lm2:27695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27695)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_13759400bdb6d1dc).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Window function](https://en.wikipedia.org/wiki/Window_function) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5548 (liquid_dsp: symsync_rrrf_create_kaiser)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5548) · [LMX adapter: audio.lm2:27695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27695)

- [`audio\dsp\symsync_rrrf_create_rnyquist`](../../docs/core_catalog/bindings/audio.lm2#L17337)

  Create square-root Nyquist symbol synchronizer from prototype

  **Call shape [`symsync_rrrf_create_rnyquist`](../../docs/core_catalog/bindings/audio.lm2#L17337):**

  ```lm2
  audio\dsp\liquid_dsp\symsync_rrrf_create_rnyquist(input__type input__k input__m input__beta input__M)
  ```

  **C implementation:** [symsync.proto.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fsymsync.proto.c&lang=en#line-175)

  Source: [liquid.h:5464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5464) · [LMX adapter: audio.lm2:17323](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17323) · [liquid.h:5548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5548) · [LMX adapter: audio.lm2:17323](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17323)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2cea63d6dc62e00a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5548 (liquid_dsp: symsync_rrrf_create_rnyquist)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5548) · [LMX adapter: audio.lm2:17323](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17323)

- [`audio\dsp\symsync_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L32346)

  Destroy symsync object, freeing all internal memory

  **Call shape [`symsync_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L32346):**

  ```lm2
  audio\dsp\liquid_dsp\symsync_rrrf_destroy(input__q)
  ```

  **C implementation:** [symsync.proto.c:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fsymsync.proto.c&lang=en#line-274)

  Source: [liquid.h:5490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5490) · [LMX adapter: audio.lm2:32339](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32339) · [liquid.h:5548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5548) · [LMX adapter: audio.lm2:32339](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32339)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_aa86f3d0b7b20206).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5548 (liquid_dsp: symsync_rrrf_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5548) · [LMX adapter: audio.lm2:32339](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32339)

- [`audio\dsp\symsync_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L25479)

  Execute synchronizer on input data array

  **Call shape [`symsync_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L25479):**

  ```lm2
  audio\dsp\liquid_dsp\symsync_rrrf_execute(input__q input__x input__nx input__y input__ny)
  ```

  **C implementation:** [symsync.proto.c:429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fsymsync.proto.c&lang=en#line-429)

  Source: [liquid.h:5536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5536) · [LMX adapter: audio.lm2:25465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25465) · [liquid.h:5548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5548) · [LMX adapter: audio.lm2:25465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25465)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_7cff88f9637eea4d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5548 (liquid_dsp: symsync_rrrf_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5548) · [LMX adapter: audio.lm2:25465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25465)

- [`audio\dsp\symsync_rrrf_get_del`](../../docs/core_catalog/bindings/audio.lm2#L32321)

  Get synchronizer internal delta step size

  **Call shape [`symsync_rrrf_get_del`](../../docs/core_catalog/bindings/audio.lm2#L32321):**

  ```lm2
  audio\dsp\liquid_dsp\symsync_rrrf_get_del(input__q)
  ```

  **C implementation:** [symsync.proto.c:409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fsymsync.proto.c&lang=en#line-409)

  Source: [liquid.h:5530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5530) · [LMX adapter: audio.lm2:32314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32314) · [liquid.h:5548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5548) · [LMX adapter: audio.lm2:32314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32314)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f0e5fd411f0cbb0e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5548 (liquid_dsp: symsync_rrrf_get_del)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5548) · [LMX adapter: audio.lm2:32314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32314)

- [`audio\dsp\symsync_rrrf_get_rate`](../../docs/core_catalog/bindings/audio.lm2#L32328)

  Get synchronizer internal resampling rate

  **Call shape [`symsync_rrrf_get_rate`](../../docs/core_catalog/bindings/audio.lm2#L32328):**

  ```lm2
  audio\dsp\liquid_dsp\symsync_rrrf_get_rate(input__q)
  ```

  **C implementation:** [symsync.proto.c:394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fsymsync.proto.c&lang=en#line-394)

  Source: [liquid.h:5524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5524) · [LMX adapter: audio.lm2:32314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32314) · [liquid.h:5548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5548) · [LMX adapter: audio.lm2:32314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32314)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e26323ca1c52e97b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5548 (liquid_dsp: symsync_rrrf_get_rate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5548) · [LMX adapter: audio.lm2:32314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32314)

- [`audio\dsp\symsync_rrrf_get_tau`](../../docs/core_catalog/bindings/audio.lm2#L32335)

  Return instantaneous fractional timing offset estimate

  **Call shape [`symsync_rrrf_get_tau`](../../docs/core_catalog/bindings/audio.lm2#L32335):**

  ```lm2
  audio\dsp\liquid_dsp\symsync_rrrf_get_tau(input__q)
  ```

  **C implementation:** [symsync.proto.c:388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fsymsync.proto.c&lang=en#line-388)

  Source: [liquid.h:5521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5521) · [LMX adapter: audio.lm2:32314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32314) · [liquid.h:5548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5548) · [LMX adapter: audio.lm2:32314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32314)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_029c58a2ab4063cb).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5548 (liquid_dsp: symsync_rrrf_get_tau)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5548) · [LMX adapter: audio.lm2:32314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32314)

- [`audio\dsp\symsync_rrrf_is_locked`](../../docs/core_catalog/bindings/audio.lm2#L32354)

  Check the lock state of the symbol synchronizer's loop control, returning 1 if the object is locked, 0 if unlocked.

  **Call shape [`symsync_rrrf_is_locked`](../../docs/core_catalog/bindings/audio.lm2#L32354):**

  ```lm2
  audio\dsp\liquid_dsp\symsync_rrrf_is_locked(input__q)
  ```

  **C implementation:** [symsync.proto.c:332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fsymsync.proto.c&lang=en#line-332)

  Source: [liquid.h:5505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5505) · [LMX adapter: audio.lm2:32339](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32339) · [liquid.h:5548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5548) · [LMX adapter: audio.lm2:32339](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32339)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0ce4bb49de10eb2d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5548 (liquid_dsp: symsync_rrrf_is_locked)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5548) · [LMX adapter: audio.lm2:32339](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32339)

- [`audio\dsp\symsync_rrrf_lock`](../../docs/core_catalog/bindings/audio.lm2#L32361)

  Lock the symbol synchronizer's loop control

  **Call shape [`symsync_rrrf_lock`](../../docs/core_catalog/bindings/audio.lm2#L32361):**

  ```lm2
  audio\dsp\liquid_dsp\symsync_rrrf_lock(input__q)
  ```

  **C implementation:** [symsync.proto.c:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fsymsync.proto.c&lang=en#line-318)

  Source: [liquid.h:5499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5499) · [LMX adapter: audio.lm2:32339](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32339) · [liquid.h:5548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5548) · [LMX adapter: audio.lm2:32339](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32339)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0527c5bbbf301f92).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5548 (liquid_dsp: symsync_rrrf_lock)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5548) · [LMX adapter: audio.lm2:32339](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32339)

- [`audio\dsp\symsync_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L32368)

  Print symsync object's parameters to stdout

  **Call shape [`symsync_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L32368):**

  ```lm2
  audio\dsp\liquid_dsp\symsync_rrrf_print(input__q)
  ```

  **C implementation:** [symsync.proto.c:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fsymsync.proto.c&lang=en#line-289)

  Source: [liquid.h:5493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5493) · [LMX adapter: audio.lm2:32339](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32339) · [liquid.h:5548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5548) · [LMX adapter: audio.lm2:32339](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32339)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_093a7be7cc1c06fe).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5548 (liquid_dsp: symsync_rrrf_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5548) · [LMX adapter: audio.lm2:32339](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32339)

- [`audio\dsp\symsync_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L32375)

  Reset symsync internal state

  **Call shape [`symsync_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L32375):**

  ```lm2
  audio\dsp\liquid_dsp\symsync_rrrf_reset(input__q)
  ```

  **C implementation:** [symsync.proto.c:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fsymsync.proto.c&lang=en#line-297)

  Source: [liquid.h:5496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5496) · [LMX adapter: audio.lm2:32339](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32339) · [liquid.h:5548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5548) · [LMX adapter: audio.lm2:32339](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32339)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c728062f1862426d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5548 (liquid_dsp: symsync_rrrf_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5548) · [LMX adapter: audio.lm2:32339](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32339)

- [`audio\dsp\symsync_rrrf_set_del`](../../docs/core_catalog/bindings/audio.lm2#L25447)

  Set synchronizer internal delta step size

  **Call shape [`symsync_rrrf_set_del`](../../docs/core_catalog/bindings/audio.lm2#L25447):**

  ```lm2
  audio\dsp\liquid_dsp\symsync_rrrf_set_del(input__q input__del)
  ```

  **C implementation:** [symsync.proto.c:415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fsymsync.proto.c&lang=en#line-415)

  Source: [liquid.h:5533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5533) · [LMX adapter: audio.lm2:25438](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25438) · [liquid.h:5548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5548) · [LMX adapter: audio.lm2:25438](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25438)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_72a4344ee8c98729).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5548 (liquid_dsp: symsync_rrrf_set_del)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5548) · [LMX adapter: audio.lm2:25438](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25438)

- [`audio\dsp\symsync_rrrf_set_lf_bw`](../../docs/core_catalog/bindings/audio.lm2#L25434)

  Set loop-filter bandwidth

  **Call shape [`symsync_rrrf_set_lf_bw`](../../docs/core_catalog/bindings/audio.lm2#L25434):**

  ```lm2
  audio\dsp\liquid_dsp\symsync_rrrf_set_lf_bw(input__q input__bt)
  ```

  **C implementation:** [symsync.proto.c:358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fsymsync.proto.c&lang=en#line-358)

  Source: [liquid.h:5515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5515) · [LMX adapter: audio.lm2:25426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25426) · [liquid.h:5548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5548) · [LMX adapter: audio.lm2:25426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25426)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3932aa71c7d996b8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5548 (liquid_dsp: symsync_rrrf_set_lf_bw)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5548) · [LMX adapter: audio.lm2:25426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25426)

- [`audio\dsp\symsync_rrrf_set_output_rate`](../../docs/core_catalog/bindings/audio.lm2#L25492)

  Set synchronizer output rate (samples/symbol)

  **Call shape [`symsync_rrrf_set_output_rate`](../../docs/core_catalog/bindings/audio.lm2#L25492):**

  ```lm2
  audio\dsp\liquid_dsp\symsync_rrrf_set_output_rate(input__q input__k_out)
  ```

  **C implementation:** [symsync.proto.c:340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fsymsync.proto.c&lang=en#line-340)

  Source: [liquid.h:5509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5509) · [LMX adapter: audio.lm2:25484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25484) · [liquid.h:5548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5548) · [LMX adapter: audio.lm2:25484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25484)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_14616d772e837ff8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5548 (liquid_dsp: symsync_rrrf_set_output_rate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5548) · [LMX adapter: audio.lm2:25484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25484)

- [`audio\dsp\symsync_rrrf_set_rate`](../../docs/core_catalog/bindings/audio.lm2#L25460)

  Set synchronizer internal resampling rate

  **Call shape [`symsync_rrrf_set_rate`](../../docs/core_catalog/bindings/audio.lm2#L25460):**

  ```lm2
  audio\dsp\liquid_dsp\symsync_rrrf_set_rate(input__q input__rate)
  ```

  **C implementation:** [symsync.proto.c:400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fsymsync.proto.c&lang=en#line-400)

  Source: [liquid.h:5527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5527) · [LMX adapter: audio.lm2:25451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25451) · [liquid.h:5548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5548) · [LMX adapter: audio.lm2:25451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25451)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d15905b96cc6e856).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5548 (liquid_dsp: symsync_rrrf_set_rate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5548) · [LMX adapter: audio.lm2:25451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25451)

- [`audio\dsp\symsync_rrrf_unlock`](../../docs/core_catalog/bindings/audio.lm2#L32382)

  Unlock the symbol synchronizer's loop control

  **Call shape [`symsync_rrrf_unlock`](../../docs/core_catalog/bindings/audio.lm2#L32382):**

  ```lm2
  audio\dsp\liquid_dsp\symsync_rrrf_unlock(input__q)
  ```

  **C implementation:** [symsync.proto.c:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fsymsync.proto.c&lang=en#line-325)

  Source: [liquid.h:5502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5502) · [LMX adapter: audio.lm2:32339](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32339) · [liquid.h:5548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5548) · [LMX adapter: audio.lm2:32339](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32339)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_55bd595eb52eaa11).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5548 (liquid_dsp: symsync_rrrf_unlock)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5548) · [LMX adapter: audio.lm2:32339](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32339)

<a id="family-dsp-symtrack"></a>
### Symbol tracking

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_ftype`, `_k`, `_m`, `_beta` | Prototype type; for pulse-shaping filters, `_k` is samples per symbol, `_m` delay in symbols, `_beta` roll-off, and `_dt`/`_mu` a fractional-sample offset. |
| `_ms` | Modulation scheme used for symbol tracking. |
| `_x`, `_nx`, `_y`, `_ny` | Input signal, length, output symbols and actual output count. |
| `_dphi`, `_phi`, `_bw` | Frequency/phase-error estimates and tracking-loop bandwidth. |

- [`audio\dsp\symtrack_cccf_adjust_frequency`](../../docs/core_catalog/bindings/audio.lm2#L25517)

  Adjust internal NCO by requested frequency

  **Call shape [`symtrack_cccf_adjust_frequency`](../../docs/core_catalog/bindings/audio.lm2#L25517):**

  ```lm2
  audio\dsp\liquid_dsp\symtrack_cccf_adjust_frequency(input__q input__dphi)
  ```

  **C implementation:** [symtrack.proto.c:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymtrack.proto.c&lang=en#line-292)

  Source: [liquid.h:7743](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7743) · [LMX adapter: audio.lm2:25509](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25509) · [liquid.h:7792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7792) · [LMX adapter: audio.lm2:25509](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25509)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_51e988408dfa49cd).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7792 (liquid_dsp: symtrack_cccf_adjust_frequency)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7792) · [LMX adapter: audio.lm2:25509](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25509)

- [`audio\dsp\symtrack_cccf_adjust_phase`](../../docs/core_catalog/bindings/audio.lm2#L25529)

  Adjust internal NCO by requested phase

  **Call shape [`symtrack_cccf_adjust_phase`](../../docs/core_catalog/bindings/audio.lm2#L25529):**

  ```lm2
  audio\dsp\liquid_dsp\symtrack_cccf_adjust_phase(input__q input__phi)
  ```

  **C implementation:** [symtrack.proto.c:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymtrack.proto.c&lang=en#line-299)

  Source: [liquid.h:7749](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7749) · [LMX adapter: audio.lm2:25521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25521) · [liquid.h:7792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7792) · [LMX adapter: audio.lm2:25521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25521)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d9344a52da7aeac5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7792 (liquid_dsp: symtrack_cccf_adjust_phase)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7792) · [LMX adapter: audio.lm2:25521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25521)

- [`audio\dsp\symtrack_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L17264)

  Create symtrack object, specifying parameters for operation

  **Call shape [`symtrack_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L17264):**

  ```lm2
  audio\dsp\liquid_dsp\symtrack_cccf_create(input__ftype input__k input__m input__beta input__ms)
  ```

  **C implementation:** [symtrack.proto.c:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymtrack.proto.c&lang=en#line-88)

  Source: [liquid.h:7683](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7683) · [LMX adapter: audio.lm2:17250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17250) · [liquid.h:7792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7792) · [LMX adapter: audio.lm2:17250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17250)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d58af8489784f09a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7792 (liquid_dsp: symtrack_cccf_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7792) · [LMX adapter: audio.lm2:17250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17250)

- [`audio\dsp\symtrack_cccf_create_default`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b7992053410e7438)

  **Call form `symtrack_cccf_create_default`:** C99 f() does not establish the argument contract

  **C implementation:** [symtrack.proto.c:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymtrack.proto.c&lang=en#line-144)

  Source: [liquid.h:7792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7792) · [LMX description: acoustic_liquid_dsp.lmx:2744](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-2744)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b7992053410e7438).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7792 (liquid_dsp: symtrack_cccf_create_default)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7792) · [LMX description: acoustic_liquid_dsp.lmx:2744](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-2744)

- [`audio\dsp\symtrack_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L32422)

  Destroy symtrack object, freeing all internal memory

  **Call shape [`symtrack_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L32422):**

  ```lm2
  audio\dsp\liquid_dsp\symtrack_cccf_destroy(input__q)
  ```

  **C implementation:** [symtrack.proto.c:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymtrack.proto.c&lang=en#line-155)

  Source: [liquid.h:7704](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7704) · [LMX adapter: audio.lm2:32415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32415) · [liquid.h:7792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7792) · [LMX adapter: audio.lm2:32415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32415)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_210edc8f91629e7e).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7792 (liquid_dsp: symtrack_cccf_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7792) · [LMX adapter: audio.lm2:32415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32415)

- [`audio\dsp\symtrack_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L25559)

  Execute synchronizer on single input sample

  **Call shape [`symtrack_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L25559):**

  ```lm2
  audio\dsp\liquid_dsp\symtrack_cccf_execute(input__q input__x input__y input__ny)
  ```

  **C implementation:** [symtrack.proto.c:331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymtrack.proto.c&lang=en#line-331)

  Source: [liquid.h:7764](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7764) · [LMX adapter: audio.lm2:25547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25547) · [liquid.h:7792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7792) · [LMX adapter: audio.lm2:25547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25547)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_18b5f9f9e3fdf486).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7792 (liquid_dsp: symtrack_cccf_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7792) · [LMX adapter: audio.lm2:25547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25547)

- [`audio\dsp\symtrack_cccf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L25578)

  execute synchronizer on input data array

  **Call shape [`symtrack_cccf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L25578):**

  ```lm2
  audio\dsp\liquid_dsp\symtrack_cccf_execute_block(input__q input__x input__nx input__y input__ny)
  ```

  **C implementation:** [symtrack.proto.c:409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymtrack.proto.c&lang=en#line-409)

  Source: [liquid.h:7774](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7774) · [LMX adapter: audio.lm2:25564](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25564) · [liquid.h:7792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7792) · [LMX adapter: audio.lm2:25564](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25564)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_537aa08235911273).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7792 (liquid_dsp: symtrack_cccf_execute_block)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7792) · [LMX adapter: audio.lm2:25564](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25564)

- [`audio\dsp\symtrack_cccf_get_bandwidth`](../../docs/core_catalog/bindings/audio.lm2#L32404)

  Get symtrack internal bandwidth

  **Call shape [`symtrack_cccf_get_bandwidth`](../../docs/core_catalog/bindings/audio.lm2#L32404):**

  ```lm2
  audio\dsp\liquid_dsp\symtrack_cccf_get_bandwidth(input__q)
  ```

  <a id="worked-capi_30f0ce05a599554a"></a>
  **LMX example · `symtrack_cccf_get_bandwidth`**

  Measure how far the result of `symtrack_cccf_get_bandwidth` lies from `reference`.

  ```lm2
  float: observed := audio\dsp\liquid_dsp\symtrack_cccf_get_bandwidth(_q)
  float: difference := observed - reference
  ```

  The sign gives the direction. For 2.5 and 2 the difference is 0.5.

  **C implementation:** [symtrack.proto.c:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymtrack.proto.c&lang=en#line-286)

  Source: [liquid.h:7734](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7734) · [LMX adapter: audio.lm2:32397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32397) · [liquid.h:7792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7792) · [LMX adapter: audio.lm2:32397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32397)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_30f0ce05a599554a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7792 (liquid_dsp: symtrack_cccf_get_bandwidth)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7792) · [LMX adapter: audio.lm2:32397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32397)

- [`audio\dsp\symtrack_cccf_get_beta`](../../docs/core_catalog/bindings/audio.lm2#L32411)

  Get symtrack filter excess bandwidth factor

  **Call shape [`symtrack_cccf_get_beta`](../../docs/core_catalog/bindings/audio.lm2#L32411):**

  ```lm2
  audio\dsp\liquid_dsp\symtrack_cccf_get_beta(input__q)
  ```

  **C implementation:** [symtrack.proto.c:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymtrack.proto.c&lang=en#line-228)

  Source: [liquid.h:7722](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7722) · [LMX adapter: audio.lm2:32397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32397) · [liquid.h:7792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7792) · [LMX adapter: audio.lm2:32397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32397)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_54eee20d4aeb28bd).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7792 (liquid_dsp: symtrack_cccf_get_beta)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7792) · [LMX adapter: audio.lm2:32397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32397)

- [`audio\dsp\symtrack_cccf_get_ftype`](../../docs/core_catalog/bindings/audio.lm2#L32429)

  Get symtrack filter type

  **Call shape [`symtrack_cccf_get_ftype`](../../docs/core_catalog/bindings/audio.lm2#L32429):**

  ```lm2
  audio\dsp\liquid_dsp\symtrack_cccf_get_ftype(input__q)
  ```

  **C implementation:** [symtrack.proto.c:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymtrack.proto.c&lang=en#line-210)

  Source: [liquid.h:7713](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7713) · [LMX adapter: audio.lm2:32415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32415) · [liquid.h:7792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7792) · [LMX adapter: audio.lm2:32415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32415)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_cb4d0e625ac7cd54).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7792 (liquid_dsp: symtrack_cccf_get_ftype)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7792) · [LMX adapter: audio.lm2:32415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32415)

- [`audio\dsp\symtrack_cccf_get_k`](../../docs/core_catalog/bindings/audio.lm2#L32482)

  Get symtrack samples per symbol

  **Call shape [`symtrack_cccf_get_k`](../../docs/core_catalog/bindings/audio.lm2#L32482):**

  ```lm2
  audio\dsp\liquid_dsp\symtrack_cccf_get_k(input__q)
  ```

  **C implementation:** [symtrack.proto.c:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymtrack.proto.c&lang=en#line-216)

  Source: [liquid.h:7716](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7716) · [LMX adapter: audio.lm2:32475](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32475) · [liquid.h:7792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7792) · [LMX adapter: audio.lm2:32475](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32475)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2c2734fc9d6bf3c6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7792 (liquid_dsp: symtrack_cccf_get_k)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7792) · [LMX adapter: audio.lm2:32475](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32475)

- [`audio\dsp\symtrack_cccf_get_m`](../../docs/core_catalog/bindings/audio.lm2#L32489)

  Get symtrack filter semi-length [symbols]

  **Call shape [`symtrack_cccf_get_m`](../../docs/core_catalog/bindings/audio.lm2#L32489):**

  ```lm2
  audio\dsp\liquid_dsp\symtrack_cccf_get_m(input__q)
  ```

  **C implementation:** [symtrack.proto.c:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymtrack.proto.c&lang=en#line-222)

  Source: [liquid.h:7719](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7719) · [LMX adapter: audio.lm2:32475](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32475) · [liquid.h:7792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7792) · [LMX adapter: audio.lm2:32475](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32475)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_eaac7b157095ed4c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7792 (liquid_dsp: symtrack_cccf_get_m)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7792) · [LMX adapter: audio.lm2:32475](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32475)

- [`audio\dsp\symtrack_cccf_get_modscheme`](../../docs/core_catalog/bindings/audio.lm2#L32436)

  Get symtrack modulation scheme

  **Call shape [`symtrack_cccf_get_modscheme`](../../docs/core_catalog/bindings/audio.lm2#L32436):**

  ```lm2
  audio\dsp\liquid_dsp\symtrack_cccf_get_modscheme(input__q)
  ```

  **C implementation:** [symtrack.proto.c:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymtrack.proto.c&lang=en#line-234)

  Source: [liquid.h:7725](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7725) · [LMX adapter: audio.lm2:32415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32415) · [liquid.h:7792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7792) · [LMX adapter: audio.lm2:32415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32415)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_86ed11983e9a95f2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7792 (liquid_dsp: symtrack_cccf_get_modscheme)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7792) · [LMX adapter: audio.lm2:32415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32415)

- [`audio\dsp\symtrack_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L32443)

  Print symtrack object's parameters

  **Call shape [`symtrack_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L32443):**

  ```lm2
  audio\dsp\liquid_dsp\symtrack_cccf_print(input__q)
  ```

  **C implementation:** [symtrack.proto.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymtrack.proto.c&lang=en#line-170)

  Source: [liquid.h:7707](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7707) · [LMX adapter: audio.lm2:32415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32415) · [liquid.h:7792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7792) · [LMX adapter: audio.lm2:32415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32415)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5e25144eab215c52).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7792 (liquid_dsp: symtrack_cccf_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7792) · [LMX adapter: audio.lm2:32415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32415)

- [`audio\dsp\symtrack_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L32450)

  Reset symtrack internal state

  **Call shape [`symtrack_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L32450):**

  ```lm2
  audio\dsp\liquid_dsp\symtrack_cccf_reset(input__q)
  ```

  **C implementation:** [symtrack.proto.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymtrack.proto.c&lang=en#line-194)

  Source: [liquid.h:7710](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7710) · [LMX adapter: audio.lm2:32415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32415) · [liquid.h:7792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7792) · [LMX adapter: audio.lm2:32415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32415)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6e84ea6524921331).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7792 (liquid_dsp: symtrack_cccf_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7792) · [LMX adapter: audio.lm2:32415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32415)

- [`audio\dsp\symtrack_cccf_set_bandwidth`](../../docs/core_catalog/bindings/audio.lm2#L25505)

  Set symtrack internal bandwidth

  **Call shape [`symtrack_cccf_set_bandwidth`](../../docs/core_catalog/bindings/audio.lm2#L25505):**

  ```lm2
  audio\dsp\liquid_dsp\symtrack_cccf_set_bandwidth(input__q input__bw)
  ```

  **C implementation:** [symtrack.proto.c:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymtrack.proto.c&lang=en#line-256)

  Source: [liquid.h:7737](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7737) · [LMX adapter: audio.lm2:25497](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25497) · [liquid.h:7792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7792) · [LMX adapter: audio.lm2:25497](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25497)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_239d926b047aecdf).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7792 (liquid_dsp: symtrack_cccf_set_bandwidth)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7792) · [LMX adapter: audio.lm2:25497](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25497)

- [`audio\dsp\symtrack_cccf_set_eq_cm`](../../docs/core_catalog/bindings/audio.lm2#L32457)

  Set symtrack equalization strategy to constant modulus (default)

  **Call shape [`symtrack_cccf_set_eq_cm`](../../docs/core_catalog/bindings/audio.lm2#L32457):**

  ```lm2
  audio\dsp\liquid_dsp\symtrack_cccf_set_eq_cm(input__q)
  ```

  **C implementation:** [symtrack.proto.c:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymtrack.proto.c&lang=en#line-306)

  Source: [liquid.h:7755](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7755) · [LMX adapter: audio.lm2:32415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32415) · [liquid.h:7792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7792) · [LMX adapter: audio.lm2:32415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32415)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b308517de9d115ab).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7792 (liquid_dsp: symtrack_cccf_set_eq_cm)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7792) · [LMX adapter: audio.lm2:32415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32415)

- [`audio\dsp\symtrack_cccf_set_eq_dd`](../../docs/core_catalog/bindings/audio.lm2#L32464)

  Set symtrack equalization strategy to decision directed

  **Call shape [`symtrack_cccf_set_eq_dd`](../../docs/core_catalog/bindings/audio.lm2#L32464):**

  ```lm2
  audio\dsp\liquid_dsp\symtrack_cccf_set_eq_dd(input__q)
  ```

  **C implementation:** [symtrack.proto.c:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymtrack.proto.c&lang=en#line-313)

  Source: [liquid.h:7758](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7758) · [LMX adapter: audio.lm2:32415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32415) · [liquid.h:7792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7792) · [LMX adapter: audio.lm2:32415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32415)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_8f454fc2eda98aaf).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7792 (liquid_dsp: symtrack_cccf_set_eq_dd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7792) · [LMX adapter: audio.lm2:32415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32415)

- [`audio\dsp\symtrack_cccf_set_eq_off`](../../docs/core_catalog/bindings/audio.lm2#L32471)

  Disable symtrack equalization

  **Call shape [`symtrack_cccf_set_eq_off`](../../docs/core_catalog/bindings/audio.lm2#L32471):**

  ```lm2
  audio\dsp\liquid_dsp\symtrack_cccf_set_eq_off(input__q)
  ```

  **C implementation:** [symtrack.proto.c:320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymtrack.proto.c&lang=en#line-320)

  Source: [liquid.h:7761](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7761) · [LMX adapter: audio.lm2:32415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32415) · [liquid.h:7792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7792) · [LMX adapter: audio.lm2:32415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32415)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6d016bce7e8bf763).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7792 (liquid_dsp: symtrack_cccf_set_eq_off)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7792) · [LMX adapter: audio.lm2:32415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32415)

- [`audio\dsp\symtrack_cccf_set_modscheme`](../../docs/core_catalog/bindings/audio.lm2#L25542)

  Set symtrack modulation scheme

  **Call shape [`symtrack_cccf_set_modscheme`](../../docs/core_catalog/bindings/audio.lm2#L25542):**

  ```lm2
  audio\dsp\liquid_dsp\symtrack_cccf_set_modscheme(input__q input__ms)
  ```

  **C implementation:** [symtrack.proto.c:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymtrack.proto.c&lang=en#line-240)

  Source: [liquid.h:7728](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7728) · [LMX adapter: audio.lm2:25534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25534) · [liquid.h:7792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7792) · [LMX adapter: audio.lm2:25534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25534)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9c235ae11dd7bdf6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7792 (liquid_dsp: symtrack_cccf_set_modscheme)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7792) · [LMX adapter: audio.lm2:25534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25534)

- [`audio\dsp\symtrack_rrrf_adjust_frequency`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_013eedb0f79a86bb)

  Adjust internal NCO by requested frequency

  **Call form `symtrack_rrrf_adjust_frequency`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

  Source: [liquid.h:7743](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7743) · [LMX description: acoustic_liquid_dsp.lmx:2761](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-2761) · [liquid.h:7786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7786) · [LMX description: acoustic_liquid_dsp.lmx:2761](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-2761)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_013eedb0f79a86bb).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7786 (liquid_dsp: symtrack_rrrf_adjust_frequency)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7786) · [LMX description: acoustic_liquid_dsp.lmx:2761](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-2761)

- [`audio\dsp\symtrack_rrrf_adjust_phase`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2c540e890fb3a738)

  Adjust internal NCO by requested phase

  **Call form `symtrack_rrrf_adjust_phase`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

  Source: [liquid.h:7749](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7749) · [LMX description: acoustic_liquid_dsp.lmx:2762](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-2762) · [liquid.h:7786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7786) · [LMX description: acoustic_liquid_dsp.lmx:2762](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-2762)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2c540e890fb3a738).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7786 (liquid_dsp: symtrack_rrrf_adjust_phase)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7786) · [LMX description: acoustic_liquid_dsp.lmx:2762](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-2762)

- [`audio\dsp\symtrack_rrrf_create`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b1b5ec780ece677c)

  Create symtrack object, specifying parameters for operation

  **Call form `symtrack_rrrf_create`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

  Source: [liquid.h:7683](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7683) · [LMX description: acoustic_liquid_dsp.lmx:2763](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-2763) · [liquid.h:7786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7786) · [LMX description: acoustic_liquid_dsp.lmx:2763](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-2763)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b1b5ec780ece677c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7786 (liquid_dsp: symtrack_rrrf_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7786) · [LMX description: acoustic_liquid_dsp.lmx:2763](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-2763)

- [`audio\dsp\symtrack_rrrf_create_default`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f190add9301b3fa2)

  **Call form `symtrack_rrrf_create_default`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build; C99 f() does not establish the argument contract

  Source: [liquid.h:7786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7786) · [LMX description: acoustic_liquid_dsp.lmx:2764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-2764)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f190add9301b3fa2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7786 (liquid_dsp: symtrack_rrrf_create_default)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7786) · [LMX description: acoustic_liquid_dsp.lmx:2764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-2764)

- [`audio\dsp\symtrack_rrrf_destroy`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_03c689bd644b2f4e)

  Destroy symtrack object, freeing all internal memory

  **Call form `symtrack_rrrf_destroy`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

  Source: [liquid.h:7704](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7704) · [LMX description: acoustic_liquid_dsp.lmx:2765](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-2765) · [liquid.h:7786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7786) · [LMX description: acoustic_liquid_dsp.lmx:2765](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-2765)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_03c689bd644b2f4e).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7786 (liquid_dsp: symtrack_rrrf_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7786) · [LMX description: acoustic_liquid_dsp.lmx:2765](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-2765)

- [`audio\dsp\symtrack_rrrf_execute`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f228807633edba96)

  Execute synchronizer on single input sample

  **Call form `symtrack_rrrf_execute`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

  Source: [liquid.h:7764](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7764) · [LMX description: acoustic_liquid_dsp.lmx:2766](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-2766) · [liquid.h:7786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7786) · [LMX description: acoustic_liquid_dsp.lmx:2766](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-2766)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f228807633edba96).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7786 (liquid_dsp: symtrack_rrrf_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7786) · [LMX description: acoustic_liquid_dsp.lmx:2766](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-2766)

- [`audio\dsp\symtrack_rrrf_execute_block`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_32d68101cf100a11)

  execute synchronizer on input data array

  **Call form `symtrack_rrrf_execute_block`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

  Source: [liquid.h:7774](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7774) · [LMX description: acoustic_liquid_dsp.lmx:2767](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-2767) · [liquid.h:7786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7786) · [LMX description: acoustic_liquid_dsp.lmx:2767](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-2767)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_32d68101cf100a11).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7786 (liquid_dsp: symtrack_rrrf_execute_block)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7786) · [LMX description: acoustic_liquid_dsp.lmx:2767](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-2767)

- [`audio\dsp\symtrack_rrrf_get_bandwidth`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_dfa33606af8d558f)

  Get symtrack internal bandwidth

  **Call form `symtrack_rrrf_get_bandwidth`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

  Source: [liquid.h:7734](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7734) · [LMX description: acoustic_liquid_dsp.lmx:2768](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-2768) · [liquid.h:7786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7786) · [LMX description: acoustic_liquid_dsp.lmx:2768](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-2768)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_dfa33606af8d558f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7786 (liquid_dsp: symtrack_rrrf_get_bandwidth)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7786) · [LMX description: acoustic_liquid_dsp.lmx:2768](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-2768)

- [`audio\dsp\symtrack_rrrf_get_beta`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_eec915961345aa5c)

  Get symtrack filter excess bandwidth factor

  **Call form `symtrack_rrrf_get_beta`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

  Source: [liquid.h:7722](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7722) · [LMX description: acoustic_liquid_dsp.lmx:2769](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-2769) · [liquid.h:7786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7786) · [LMX description: acoustic_liquid_dsp.lmx:2769](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-2769)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_eec915961345aa5c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7786 (liquid_dsp: symtrack_rrrf_get_beta)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7786) · [LMX description: acoustic_liquid_dsp.lmx:2769](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-2769)

- [`audio\dsp\symtrack_rrrf_get_ftype`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c035ff596806c80f)

  Get symtrack filter type

  **Call form `symtrack_rrrf_get_ftype`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

  Source: [liquid.h:7713](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7713) · [LMX description: acoustic_liquid_dsp.lmx:2770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-2770) · [liquid.h:7786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7786) · [LMX description: acoustic_liquid_dsp.lmx:2770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-2770)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c035ff596806c80f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7786 (liquid_dsp: symtrack_rrrf_get_ftype)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7786) · [LMX description: acoustic_liquid_dsp.lmx:2770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-2770)

- [`audio\dsp\symtrack_rrrf_get_k`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0aaf2048b5696631)

  Get symtrack samples per symbol

  **Call form `symtrack_rrrf_get_k`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

  Source: [liquid.h:7716](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7716) · [LMX description: acoustic_liquid_dsp.lmx:2771](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-2771) · [liquid.h:7786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7786) · [LMX description: acoustic_liquid_dsp.lmx:2771](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-2771)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0aaf2048b5696631).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7786 (liquid_dsp: symtrack_rrrf_get_k)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7786) · [LMX description: acoustic_liquid_dsp.lmx:2771](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-2771)

- [`audio\dsp\symtrack_rrrf_get_m`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_645f6a76d355f107)

  Get symtrack filter semi-length [symbols]

  **Call form `symtrack_rrrf_get_m`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

  Source: [liquid.h:7719](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7719) · [LMX description: acoustic_liquid_dsp.lmx:2772](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-2772) · [liquid.h:7786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7786) · [LMX description: acoustic_liquid_dsp.lmx:2772](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-2772)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_645f6a76d355f107).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7786 (liquid_dsp: symtrack_rrrf_get_m)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7786) · [LMX description: acoustic_liquid_dsp.lmx:2772](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-2772)

- [`audio\dsp\symtrack_rrrf_get_modscheme`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_460c4778e9c95902)

  Get symtrack modulation scheme

  **Call form `symtrack_rrrf_get_modscheme`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

  Source: [liquid.h:7725](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7725) · [LMX description: acoustic_liquid_dsp.lmx:2773](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-2773) · [liquid.h:7786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7786) · [LMX description: acoustic_liquid_dsp.lmx:2773](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-2773)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_460c4778e9c95902).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7786 (liquid_dsp: symtrack_rrrf_get_modscheme)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7786) · [LMX description: acoustic_liquid_dsp.lmx:2773](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-2773)

- [`audio\dsp\symtrack_rrrf_print`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e889bd8411cbb7a0)

  Print symtrack object's parameters

  **Call form `symtrack_rrrf_print`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

  Source: [liquid.h:7707](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7707) · [LMX description: acoustic_liquid_dsp.lmx:2774](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-2774) · [liquid.h:7786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7786) · [LMX description: acoustic_liquid_dsp.lmx:2774](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-2774)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e889bd8411cbb7a0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7786 (liquid_dsp: symtrack_rrrf_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7786) · [LMX description: acoustic_liquid_dsp.lmx:2774](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-2774)

- [`audio\dsp\symtrack_rrrf_reset`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f3baf8bfc919497e)

  Reset symtrack internal state

  **Call form `symtrack_rrrf_reset`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

  Source: [liquid.h:7710](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7710) · [LMX description: acoustic_liquid_dsp.lmx:2775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-2775) · [liquid.h:7786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7786) · [LMX description: acoustic_liquid_dsp.lmx:2775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-2775)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f3baf8bfc919497e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7786 (liquid_dsp: symtrack_rrrf_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7786) · [LMX description: acoustic_liquid_dsp.lmx:2775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-2775)

- [`audio\dsp\symtrack_rrrf_set_bandwidth`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4744ad802839fb0b)

  Set symtrack internal bandwidth

  **Call form `symtrack_rrrf_set_bandwidth`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

  Source: [liquid.h:7737](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7737) · [LMX description: acoustic_liquid_dsp.lmx:2776](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-2776) · [liquid.h:7786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7786) · [LMX description: acoustic_liquid_dsp.lmx:2776](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-2776)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4744ad802839fb0b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7786 (liquid_dsp: symtrack_rrrf_set_bandwidth)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7786) · [LMX description: acoustic_liquid_dsp.lmx:2776](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-2776)

- [`audio\dsp\symtrack_rrrf_set_eq_cm`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5f9fe4faab3eb300)

  Set symtrack equalization strategy to constant modulus (default)

  **Call form `symtrack_rrrf_set_eq_cm`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

  Source: [liquid.h:7755](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7755) · [LMX description: acoustic_liquid_dsp.lmx:2777](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-2777) · [liquid.h:7786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7786) · [LMX description: acoustic_liquid_dsp.lmx:2777](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-2777)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5f9fe4faab3eb300).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7786 (liquid_dsp: symtrack_rrrf_set_eq_cm)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7786) · [LMX description: acoustic_liquid_dsp.lmx:2777](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-2777)

- [`audio\dsp\symtrack_rrrf_set_eq_dd`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_04187354ecb3ee8a)

  Set symtrack equalization strategy to decision directed

  **Call form `symtrack_rrrf_set_eq_dd`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

  Source: [liquid.h:7758](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7758) · [LMX description: acoustic_liquid_dsp.lmx:2778](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-2778) · [liquid.h:7786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7786) · [LMX description: acoustic_liquid_dsp.lmx:2778](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-2778)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_04187354ecb3ee8a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7786 (liquid_dsp: symtrack_rrrf_set_eq_dd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7786) · [LMX description: acoustic_liquid_dsp.lmx:2778](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-2778)

- [`audio\dsp\symtrack_rrrf_set_eq_off`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3d53b22cc449aad5)

  Disable symtrack equalization

  **Call form `symtrack_rrrf_set_eq_off`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

  Source: [liquid.h:7761](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7761) · [LMX description: acoustic_liquid_dsp.lmx:2779](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-2779) · [liquid.h:7786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7786) · [LMX description: acoustic_liquid_dsp.lmx:2779](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-2779)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3d53b22cc449aad5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7786 (liquid_dsp: symtrack_rrrf_set_eq_off)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7786) · [LMX description: acoustic_liquid_dsp.lmx:2779](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-2779)

- [`audio\dsp\symtrack_rrrf_set_modscheme`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2bf56faadc73a478)

  Set symtrack modulation scheme

  **Call form `symtrack_rrrf_set_modscheme`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

  Source: [liquid.h:7728](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7728) · [LMX description: acoustic_liquid_dsp.lmx:2780](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-2780) · [liquid.h:7786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7786) · [LMX description: acoustic_liquid_dsp.lmx:2780](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-2780)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2bf56faadc73a478).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7786 (liquid_dsp: symtrack_rrrf_set_modscheme)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7786) · [LMX description: acoustic_liquid_dsp.lmx:2780](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-2780)

[All operator groups](../operators.en.md) · [Signal processing](audio-dsp.en.md)
