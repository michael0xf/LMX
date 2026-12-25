# Synchronization and channel estimation

Synchronization and channel estimation — the liquid-dsp library.

[All operator groups](../operators.en.md) · [Signal processing](audio-dsp.en.md)

An **adapter** is an LMX method that passes arguments to an external library function. Tables use that function's parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `audio.dsp`.

Synchronization recovers symbol timing, frequency and phase from a received stream. Detectors locate a known sequence, equalizers compensate for a channel, and tracking objects update estimates as samples arrive.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| liquid-dsp | [Help](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lm2) · [Example](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#example) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L4719) | Streaming filters, modulation, resampling and signal-processing primitives. |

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

- [`audio.dsp\bpresync_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L21162)

  Create pre-demod synchronizer from external sequence

  **Call shape [`bpresync_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L21162):**

  ```lm2
  audio.dsp\liquid_dsp\bpresync_cccf_create(input__v input__n input__dphi_max input__m)
  ```

  **C implementation:** [bpresync.proto.c:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fbpresync.proto.c&lang=en#line-65)

  Source: [liquid.h:6954](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6954) · [LMX adapter: audio.lm2:21150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21150) · [liquid.h:6994](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6994) · [LMX adapter: audio.lm2:21150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21150)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b72b9486b19f72b7).

  <a id="reading-method-capi_b72b9486b19f72b7"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\bpresync_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5421)

  Destroy pre-demod synchronizer, freeing all internal memory

  **Call shape [`bpresync_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5421):**

  ```lm2
  audio.dsp\liquid_dsp\bpresync_cccf_destroy(input__q)
  ```

  **C implementation:** [bpresync.proto.c:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fbpresync.proto.c&lang=en#line-120)

  Source: [liquid.h:6964](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6964) · [LMX adapter: audio.lm2:5415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5415) · [liquid.h:6994](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6994) · [LMX adapter: audio.lm2:5415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5415)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2630c8336d6e79b8).

  <a id="reading-method-capi_2630c8336d6e79b8"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\bpresync_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L10382)

  Correlate original sequence with internal input buffer

  **Call shape [`bpresync_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L10382):**

  ```lm2
  audio.dsp\liquid_dsp\bpresync_cccf_execute(input__q input__rxy input__dphi_hat)
  ```

  **C implementation:** [bpresync.proto.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fbpresync.proto.c&lang=en#line-179)

  Source: [liquid.h:6979](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6979) · [LMX adapter: audio.lm2:10372](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10372) · [liquid.h:6994](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6994) · [LMX adapter: audio.lm2:10372](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10372)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3859d2e19d7e1a17).

  <a id="reading-method-capi_3859d2e19d7e1a17"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\bpresync_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L5427)

  Print pre-demod synchronizer internal state

  **Call shape [`bpresync_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L5427):**

  ```lm2
  audio.dsp\liquid_dsp\bpresync_cccf_print(input__q)
  ```

  **C implementation:** [bpresync.proto.c:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fbpresync.proto.c&lang=en#line-147)

  Source: [liquid.h:6967](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6967) · [LMX adapter: audio.lm2:5415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5415) · [liquid.h:6994](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6994) · [LMX adapter: audio.lm2:5415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5415)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5e83cd36f765b2c5).

  <a id="reading-method-capi_5e83cd36f765b2c5"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\bpresync_cccf_push`](../../docs/core_catalog/bindings/audio.lm2#L10367)

  Push input sample into pre-demod synchronizer

  **Call shape [`bpresync_cccf_push`](../../docs/core_catalog/bindings/audio.lm2#L10367):**

  ```lm2
  audio.dsp\liquid_dsp\bpresync_cccf_push(input__q input__x)
  ```

  **C implementation:** [bpresync.proto.c:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fbpresync.proto.c&lang=en#line-166)

  Source: [liquid.h:6973](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6973) · [LMX adapter: audio.lm2:10359](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10359) · [liquid.h:6994](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6994) · [LMX adapter: audio.lm2:10359](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10359)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_507a345f6a4d9f57).

  <a id="reading-method-capi_507a345f6a4d9f57"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\bpresync_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L5433)

  Reset pre-demod synchronizer internal state

  **Call shape [`bpresync_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L5433):**

  ```lm2
  audio.dsp\liquid_dsp\bpresync_cccf_reset(input__q)
  ```

  **C implementation:** [bpresync.proto.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fbpresync.proto.c&lang=en#line-153)

  Source: [liquid.h:6970](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6970) · [LMX adapter: audio.lm2:5415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5415) · [liquid.h:6994](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6994) · [LMX adapter: audio.lm2:5415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5415)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_06828fabe3bb92ed).

  <a id="reading-method-capi_06828fabe3bb92ed"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\bsync_cccf_correlate`](../../docs/core_catalog/bindings/audio.lm2#L10451)

  Correlate input signal against internal sequence

  **Call shape [`bsync_cccf_correlate`](../../docs/core_catalog/bindings/audio.lm2#L10451):**

  ```lm2
  audio.dsp\liquid_dsp\bsync_cccf_correlate(input__q input__x input__y)
  ```

  **C implementation:** [bsync.proto.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fbsync.proto.c&lang=en#line-152)

  Source: [liquid.h:6914](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6914) · [LMX adapter: audio.lm2:10441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10441) · [liquid.h:6932](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6932) · [LMX adapter: audio.lm2:10441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10441)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b973f5655fb7f6db).

  <a id="reading-method-capi_b973f5655fb7f6db"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\bsync_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L25361)

  Create bsync object given an input correlation sequence

  **Call shape [`bsync_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L25361):**

  ```lm2
  audio.dsp\liquid_dsp\bsync_cccf_create(input__n input__v)
  ```

  **C implementation:** [bsync.proto.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fbsync.proto.c&lang=en#line-49)

  Source: [liquid.h:6894](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6894) · [LMX adapter: audio.lm2:25353](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25353) · [liquid.h:6932](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6932) · [LMX adapter: audio.lm2:25353](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25353)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6018f0e4133a1474).

  <a id="reading-method-capi_6018f0e4133a1474"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\bsync_cccf_create_msequence`](../../docs/core_catalog/bindings/audio.lm2#L30471)

  Create binary synchronizer from m-sequence

  **Call shape [`bsync_cccf_create_msequence`](../../docs/core_catalog/bindings/audio.lm2#L30471):**

  ```lm2
  audio.dsp\liquid_dsp\bsync_cccf_create_msequence(input__g input__k)
  ```

  **C implementation:** [bsync.proto.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fbsync.proto.c&lang=en#line-76)

  Source: [liquid.h:6900](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6900) · [LMX adapter: audio.lm2:30464](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30464) · [liquid.h:6932](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6932) · [LMX adapter: audio.lm2:30464](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30464)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e5a10e9af5f4b717).

  <a id="reading-method-capi_e5a10e9af5f4b717"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\bsync_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5545)

  Destroy binary synchronizer object, freeing all internal memory

  **Call shape [`bsync_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5545):**

  ```lm2
  audio.dsp\liquid_dsp\bsync_cccf_destroy(input__q)
  ```

  **C implementation:** [bsync.proto.c:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fbsync.proto.c&lang=en#line-131)

  Source: [liquid.h:6906](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6906) · [LMX adapter: audio.lm2:5539](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5539) · [liquid.h:6932](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6932) · [LMX adapter: audio.lm2:5539](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5539)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_57945e8805010aef).

  <a id="reading-method-capi_57945e8805010aef"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\bsync_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L5551)

  Print object internals to stdout

  **Call shape [`bsync_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L5551):**

  ```lm2
  audio.dsp\liquid_dsp\bsync_cccf_print(input__q)
  ```

  **C implementation:** [bsync.proto.c:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fbsync.proto.c&lang=en#line-146)

  Source: [liquid.h:6910](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6910) · [LMX adapter: audio.lm2:5539](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5539) · [liquid.h:6932](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6932) · [LMX adapter: audio.lm2:5539](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5539)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_cb3d60da35f2dd92).

  <a id="reading-method-capi_cb3d60da35f2dd92"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\bsync_crcf_correlate`](../../docs/core_catalog/bindings/audio.lm2#L10466)

  Correlate input signal against internal sequence

  **Call shape [`bsync_crcf_correlate`](../../docs/core_catalog/bindings/audio.lm2#L10466):**

  ```lm2
  audio.dsp\liquid_dsp\bsync_crcf_correlate(input__q input__x input__y)
  ```

  **C implementation:** [bsync.proto.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fbsync.proto.c&lang=en#line-152)

  Source: [liquid.h:6914](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6914) · [LMX adapter: audio.lm2:10456](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10456) · [liquid.h:6927](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6927) · [LMX adapter: audio.lm2:10456](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10456)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0ff6be8c1fb60d54).

  <a id="reading-method-capi_0ff6be8c1fb60d54"></a>

  [Explore: How checksums help detect damaged data](../read.html?doc=html/reading/checksums.en.md&lang=en)

- [`audio.dsp\bsync_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L25083)

  Create bsync object given an input correlation sequence

  **Call shape [`bsync_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L25083):**

  ```lm2
  audio.dsp\liquid_dsp\bsync_crcf_create(input__n input__v)
  ```

  **C implementation:** [bsync.proto.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fbsync.proto.c&lang=en#line-49)

  Source: [liquid.h:6894](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6894) · [LMX adapter: audio.lm2:25075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25075) · [liquid.h:6927](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6927) · [LMX adapter: audio.lm2:25075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25075)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f3e07d049b77da36).

  <a id="reading-method-capi_f3e07d049b77da36"></a>

  [Explore: How checksums help detect damaged data](../read.html?doc=html/reading/checksums.en.md&lang=en)

- [`audio.dsp\bsync_crcf_create_msequence`](../../docs/core_catalog/bindings/audio.lm2#L30482)

  Create binary synchronizer from m-sequence

  **Call shape [`bsync_crcf_create_msequence`](../../docs/core_catalog/bindings/audio.lm2#L30482):**

  ```lm2
  audio.dsp\liquid_dsp\bsync_crcf_create_msequence(input__g input__k)
  ```

  **C implementation:** [bsync.proto.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fbsync.proto.c&lang=en#line-76)

  Source: [liquid.h:6900](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6900) · [LMX adapter: audio.lm2:30475](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30475) · [liquid.h:6927](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6927) · [LMX adapter: audio.lm2:30475](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30475)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_203d5a5b8ed5d3e8).

  <a id="reading-method-capi_203d5a5b8ed5d3e8"></a>

  [Explore: How checksums help detect damaged data](../read.html?doc=html/reading/checksums.en.md&lang=en)

- [`audio.dsp\bsync_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5562)

  Destroy binary synchronizer object, freeing all internal memory

  **Call shape [`bsync_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5562):**

  ```lm2
  audio.dsp\liquid_dsp\bsync_crcf_destroy(input__q)
  ```

  **C implementation:** [bsync.proto.c:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fbsync.proto.c&lang=en#line-131)

  Source: [liquid.h:6906](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6906) · [LMX adapter: audio.lm2:5556](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5556) · [liquid.h:6927](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6927) · [LMX adapter: audio.lm2:5556](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5556)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_8c415cc41eecaa37).

  <a id="reading-method-capi_8c415cc41eecaa37"></a>

  [Explore: How checksums help detect damaged data](../read.html?doc=html/reading/checksums.en.md&lang=en)

- [`audio.dsp\bsync_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L5568)

  Print object internals to stdout

  **Call shape [`bsync_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L5568):**

  ```lm2
  audio.dsp\liquid_dsp\bsync_crcf_print(input__q)
  ```

  **C implementation:** [bsync.proto.c:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fbsync.proto.c&lang=en#line-146)

  Source: [liquid.h:6910](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6910) · [LMX adapter: audio.lm2:5556](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5556) · [liquid.h:6927](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6927) · [LMX adapter: audio.lm2:5556](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5556)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9f303c5d0a1db0d3).

  <a id="reading-method-capi_9f303c5d0a1db0d3"></a>

  [Explore: How checksums help detect damaged data](../read.html?doc=html/reading/checksums.en.md&lang=en)

- [`audio.dsp\bsync_rrrf_correlate`](../../docs/core_catalog/bindings/audio.lm2#L10481)

  Correlate input signal against internal sequence

  **Call shape [`bsync_rrrf_correlate`](../../docs/core_catalog/bindings/audio.lm2#L10481):**

  ```lm2
  audio.dsp\liquid_dsp\bsync_rrrf_correlate(input__q input__x input__y)
  ```

  **C implementation:** [bsync.proto.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fbsync.proto.c&lang=en#line-152)

  Source: [liquid.h:6914](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6914) · [LMX adapter: audio.lm2:10471](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10471) · [liquid.h:6922](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6922) · [LMX adapter: audio.lm2:10471](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10471)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c2cc6ec4d3306b5c).

  <a id="reading-method-capi_c2cc6ec4d3306b5c"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\bsync_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L25095)

  Create bsync object given an input correlation sequence

  **Call shape [`bsync_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L25095):**

  ```lm2
  audio.dsp\liquid_dsp\bsync_rrrf_create(input__n input__v)
  ```

  **C implementation:** [bsync.proto.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fbsync.proto.c&lang=en#line-49)

  Source: [liquid.h:6894](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6894) · [LMX adapter: audio.lm2:25087](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25087) · [liquid.h:6922](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6922) · [LMX adapter: audio.lm2:25087](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25087)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_39063e5ff6a5396b).

  <a id="reading-method-capi_39063e5ff6a5396b"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\bsync_rrrf_create_msequence`](../../docs/core_catalog/bindings/audio.lm2#L30493)

  Create binary synchronizer from m-sequence

  **Call shape [`bsync_rrrf_create_msequence`](../../docs/core_catalog/bindings/audio.lm2#L30493):**

  ```lm2
  audio.dsp\liquid_dsp\bsync_rrrf_create_msequence(input__g input__k)
  ```

  **C implementation:** [bsync.proto.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fbsync.proto.c&lang=en#line-76)

  Source: [liquid.h:6900](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6900) · [LMX adapter: audio.lm2:30486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30486) · [liquid.h:6922](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6922) · [LMX adapter: audio.lm2:30486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30486)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_902389296fac4691).

  <a id="reading-method-capi_902389296fac4691"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\bsync_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5579)

  Destroy binary synchronizer object, freeing all internal memory

  **Call shape [`bsync_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5579):**

  ```lm2
  audio.dsp\liquid_dsp\bsync_rrrf_destroy(input__q)
  ```

  **C implementation:** [bsync.proto.c:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fbsync.proto.c&lang=en#line-131)

  Source: [liquid.h:6906](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6906) · [LMX adapter: audio.lm2:5573](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5573) · [liquid.h:6922](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6922) · [LMX adapter: audio.lm2:5573](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5573)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_7f4c93fb0309ade5).

  <a id="reading-method-capi_7f4c93fb0309ade5"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\bsync_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L5585)

  Print object internals to stdout

  **Call shape [`bsync_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L5585):**

  ```lm2
  audio.dsp\liquid_dsp\bsync_rrrf_print(input__q)
  ```

  **C implementation:** [bsync.proto.c:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fbsync.proto.c&lang=en#line-146)

  Source: [liquid.h:6910](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6910) · [LMX adapter: audio.lm2:5573](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5573) · [liquid.h:6922](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6922) · [LMX adapter: audio.lm2:5573](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5573)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_64f09c3a744d57f7).

  <a id="reading-method-capi_64f09c3a744d57f7"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\detector_cccf_correlate`](../../docs/core_catalog/bindings/audio.lm2#L11001)

  Run sample through pre-demod detector's correlator. Returns '1' if signal was detected, '0' otherwise

  **Call shape [`detector_cccf_correlate`](../../docs/core_catalog/bindings/audio.lm2#L11001):**

  ```lm2
  audio.dsp\liquid_dsp\detector_cccf_correlate(input__q input__x input__tau_hat input__dphi_hat input__gamma_hat)
  ```

  **C implementation:** [detector_cccf.c:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fdetector_cccf.c&lang=en#line-245)

  Source: [liquid.h:7300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7300) · [LMX adapter: audio.lm2:10989](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10989) · [liquid.h:7307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7307) · [LMX adapter: audio.lm2:10989](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10989)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_8213f8410808fa26).

  <a id="reading-method-capi_8213f8410808fa26"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\detector_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L21128)

  create pre-demod detector

  **Call shape [`detector_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L21128):**

  ```lm2
  audio.dsp\liquid_dsp\detector_cccf_create(input__s input__n input__threshold input__dphi_max)
  ```

  **C implementation:** [detector_cccf.c:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fdetector_cccf.c&lang=en#line-108)

  Source: [liquid.h:7281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7281) · [LMX adapter: audio.lm2:21117](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21117) · [liquid.h:7286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7286) · [LMX adapter: audio.lm2:21117](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21117)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_321948f21bfcb401).

  <a id="reading-method-capi_321948f21bfcb401"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\detector_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6157)

  destroy pre-demod detector object

  **Call shape [`detector_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6157):**

  ```lm2
  audio.dsp\liquid_dsp\detector_cccf_destroy(input__q)
  ```

  **C implementation:** [detector_cccf.c:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fdetector_cccf.c&lang=en#line-178)

  Source: [liquid.h:7291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7291) · [LMX adapter: audio.lm2:6152](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6152) · [liquid.h:7292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7292) · [LMX adapter: audio.lm2:6152](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6152)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f8d9721db756dff7).

  <a id="reading-method-capi_f8d9721db756dff7"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\detector_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L6163)

  print pre-demod detector internal state

  **Call shape [`detector_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L6163):**

  ```lm2
  audio.dsp\liquid_dsp\detector_cccf_print(input__q)
  ```

  **C implementation:** [detector_cccf.c:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fdetector_cccf.c&lang=en#line-209)

  Source: [liquid.h:7294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7294) · [LMX adapter: audio.lm2:6152](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6152) · [liquid.h:7295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7295) · [LMX adapter: audio.lm2:6152](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6152)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9336e38f2b43437c).

  <a id="reading-method-capi_9336e38f2b43437c"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\detector_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L6169)

  reset pre-demod detector internal state

  **Call shape [`detector_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L6169):**

  ```lm2
  audio.dsp\liquid_dsp\detector_cccf_reset(input__q)
  ```

  **C implementation:** [detector_cccf.c:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fdetector_cccf.c&lang=en#line-219)

  Source: [liquid.h:7297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7297) · [LMX adapter: audio.lm2:6152](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6152) · [liquid.h:7298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7298) · [LMX adapter: audio.lm2:6152](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6152)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a3f7f96e32232d7d).

  <a id="reading-method-capi_a3f7f96e32232d7d"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\presync_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L21178)

  Create pre-demod synchronizer from external sequence

  **Call shape [`presync_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L21178):**

  ```lm2
  audio.dsp\liquid_dsp\presync_cccf_create(input__v input__n input__dphi_max input__m)
  ```

  **C implementation:** [presync.proto.c:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fpresync.proto.c&lang=en#line-65)

  Source: [liquid.h:6954](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6954) · [LMX adapter: audio.lm2:21166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21166) · [liquid.h:6988](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6988) · [LMX adapter: audio.lm2:21166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21166)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c5e5a9705bd2a591).

  <a id="reading-method-capi_c5e5a9705bd2a591"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\presync_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L27851)

  Destroy pre-demod synchronizer, freeing all internal memory

  **Call shape [`presync_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L27851):**

  ```lm2
  audio.dsp\liquid_dsp\presync_cccf_destroy(input__q)
  ```

  **C implementation:** [presync.proto.c:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fpresync.proto.c&lang=en#line-122)

  Source: [liquid.h:6964](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6964) · [LMX adapter: audio.lm2:27845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27845) · [liquid.h:6988](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6988) · [LMX adapter: audio.lm2:27845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27845)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_49d1e75577c95638).

  <a id="reading-method-capi_49d1e75577c95638"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\presync_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L17849)

  Correlate original sequence with internal input buffer

  **Call shape [`presync_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L17849):**

  ```lm2
  audio.dsp\liquid_dsp\presync_cccf_execute(input__q input__rxy input__dphi_hat)
  ```

  **C implementation:** [presync.proto.c:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fpresync.proto.c&lang=en#line-178)

  Source: [liquid.h:6979](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6979) · [LMX adapter: audio.lm2:17839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17839) · [liquid.h:6988](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6988) · [LMX adapter: audio.lm2:17839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17839)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_575feaef4283d497).

  <a id="reading-method-capi_575feaef4283d497"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\presync_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L27857)

  Print pre-demod synchronizer internal state

  **Call shape [`presync_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L27857):**

  ```lm2
  audio.dsp\liquid_dsp\presync_cccf_print(input__q)
  ```

  **C implementation:** [presync.proto.c:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fpresync.proto.c&lang=en#line-149)

  Source: [liquid.h:6967](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6967) · [LMX adapter: audio.lm2:27845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27845) · [liquid.h:6988](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6988) · [LMX adapter: audio.lm2:27845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27845)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c871d0aa43433448).

  <a id="reading-method-capi_c871d0aa43433448"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\presync_cccf_push`](../../docs/core_catalog/bindings/audio.lm2#L17834)

  Push input sample into pre-demod synchronizer

  **Call shape [`presync_cccf_push`](../../docs/core_catalog/bindings/audio.lm2#L17834):**

  ```lm2
  audio.dsp\liquid_dsp\presync_cccf_push(input__q input__x)
  ```

  **C implementation:** [presync.proto.c:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fpresync.proto.c&lang=en#line-165)

  Source: [liquid.h:6973](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6973) · [LMX adapter: audio.lm2:17826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17826) · [liquid.h:6988](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6988) · [LMX adapter: audio.lm2:17826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17826)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0286fb99bbe588c9).

  <a id="reading-method-capi_0286fb99bbe588c9"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\presync_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L27863)

  Reset pre-demod synchronizer internal state

  **Call shape [`presync_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L27863):**

  ```lm2
  audio.dsp\liquid_dsp\presync_cccf_reset(input__q)
  ```

  **C implementation:** [presync.proto.c:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fpresync.proto.c&lang=en#line-155)

  Source: [liquid.h:6970](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6970) · [LMX adapter: audio.lm2:27845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27845) · [liquid.h:6988](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6988) · [LMX adapter: audio.lm2:27845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27845)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5cec560319d9be8a).

  <a id="reading-method-capi_5cec560319d9be8a"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\qdetector_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L27875)

  Copy object including all internal objects and state

  **Call shape [`qdetector_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L27875):**

  ```lm2
  audio.dsp\liquid_dsp\qdetector_cccf_copy(input__q)
  ```

  **C implementation:** [qdetector.proto.c:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdetector.proto.c&lang=en#line-267)

  Source: [liquid.h:7065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7065) · [LMX adapter: audio.lm2:27868](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27868) · [liquid.h:7132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7132) · [LMX adapter: audio.lm2:27868](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27868)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_329cff5881e56f92).

  <a id="reading-method-capi_329cff5881e56f92"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\qdetector_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L21024)

  Create detector with generic sequence

  **Call shape [`qdetector_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L21024):**

  ```lm2
  audio.dsp\liquid_dsp\qdetector_cccf_create(input__s input__s_len)
  ```

  **C implementation:** [qdetector.proto.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdetector.proto.c&lang=en#line-83)

  Source: [liquid.h:7013](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7013) · [LMX adapter: audio.lm2:21016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21016) · [liquid.h:7132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7132) · [LMX adapter: audio.lm2:21016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21016)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c52f92d2ade75c8c).

  <a id="reading-method-capi_c52f92d2ade75c8c"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\qdetector_cccf_create_linear`](../../docs/core_catalog/bindings/audio.lm2#L21198)

  Create detector from sequence of symbols using internal linear interpolator

  **Call shape [`qdetector_cccf_create_linear`](../../docs/core_catalog/bindings/audio.lm2#L21198):**

  ```lm2
  audio.dsp\liquid_dsp\qdetector_cccf_create_linear(input__sequence input__sequence_len input__ftype input__k input__m input__beta)
  ```

  **C implementation:** [qdetector.proto.c:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdetector.proto.c&lang=en#line-142)

  Source: [liquid.h:7019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7019) · [LMX adapter: audio.lm2:21183](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21183) · [liquid.h:7132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7132) · [LMX adapter: audio.lm2:21183](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21183)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_89c9c8e5079ef4dd).

  <a id="reading-method-capi_89c9c8e5079ef4dd"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\qdetector_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L27950)

  Destroy synchronizer object and free all internal memory

  **Call shape [`qdetector_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L27950):**

  ```lm2
  audio.dsp\liquid_dsp\qdetector_cccf_destroy(input__q)
  ```

  **C implementation:** [qdetector.proto.c:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdetector.proto.c&lang=en#line-306)

  Source: [liquid.h:7068](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7068) · [LMX adapter: audio.lm2:27943](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27943) · [liquid.h:7132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7132) · [LMX adapter: audio.lm2:27943](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27943)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_fa0e7262efc165e3).

  <a id="reading-method-capi_fa0e7262efc165e3"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\qdetector_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L17904)

  run detector, looking for sequence; return pointer to aligned, buffered samples

  **Call shape [`qdetector_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L17904):**

  ```lm2
  audio.dsp\liquid_dsp\qdetector_cccf_execute(input__q input__x)
  ```

  **C implementation:** [qdetector.proto.c:352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdetector.proto.c&lang=en#line-352)

  Source: [liquid.h:7077](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7077) · [LMX adapter: audio.lm2:17895](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17895) · [liquid.h:7132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7132) · [LMX adapter: audio.lm2:17895](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17895)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0a1d56b57e8d92ea).

  <a id="reading-method-capi_0a1d56b57e8d92ea"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\qdetector_cccf_get_buf_len`](../../docs/core_catalog/bindings/audio.lm2#L27975)

  Get length of output buffer once detection occurs

  **Call shape [`qdetector_cccf_get_buf_len`](../../docs/core_catalog/bindings/audio.lm2#L27975):**

  ```lm2
  audio.dsp\liquid_dsp\qdetector_cccf_get_buf_len(input__q)
  ```

  **C implementation:** [qdetector.proto.c:449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdetector.proto.c&lang=en#line-449)

  Source: [liquid.h:7114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7114) · [LMX adapter: audio.lm2:27968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27968) · [liquid.h:7132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7132) · [LMX adapter: audio.lm2:27968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27968)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b4ab626edf6462b6).

  <a id="reading-method-capi_b4ab626edf6462b6"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\qdetector_cccf_get_dphi`](../../docs/core_catalog/bindings/audio.lm2#L27897)

  Get carrier frequency offset estimate of detected frame

  **Call shape [`qdetector_cccf_get_dphi`](../../docs/core_catalog/bindings/audio.lm2#L27897):**

  ```lm2
  audio.dsp\liquid_dsp\qdetector_cccf_get_dphi(input__q)
  ```

  **C implementation:** [qdetector.proto.c:473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdetector.proto.c&lang=en#line-473)

  Source: [liquid.h:7126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7126) · [LMX adapter: audio.lm2:27890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27890) · [liquid.h:7132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7132) · [LMX adapter: audio.lm2:27890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27890)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_448c06d7a5d0cd4e).

  <a id="reading-method-capi_448c06d7a5d0cd4e"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\qdetector_cccf_get_gamma`](../../docs/core_catalog/bindings/audio.lm2#L27904)

  Get channel gain of detected frame

  **Call shape [`qdetector_cccf_get_gamma`](../../docs/core_catalog/bindings/audio.lm2#L27904):**

  ```lm2
  audio.dsp\liquid_dsp\qdetector_cccf_get_gamma(input__q)
  ```

  **C implementation:** [qdetector.proto.c:467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdetector.proto.c&lang=en#line-467)

  Source: [liquid.h:7123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7123) · [LMX adapter: audio.lm2:27890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27890) · [liquid.h:7132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7132) · [LMX adapter: audio.lm2:27890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27890)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a0caef7aab2e14ba).

  <a id="reading-method-capi_a0caef7aab2e14ba"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\qdetector_cccf_get_phi`](../../docs/core_catalog/bindings/audio.lm2#L27911)

  Get carrier phase offset estimate of detected frame

  **Call shape [`qdetector_cccf_get_phi`](../../docs/core_catalog/bindings/audio.lm2#L27911):**

  ```lm2
  audio.dsp\liquid_dsp\qdetector_cccf_get_phi(input__q)
  ```

  **C implementation:** [qdetector.proto.c:479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdetector.proto.c&lang=en#line-479)

  Source: [liquid.h:7129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7129) · [LMX adapter: audio.lm2:27890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27890) · [liquid.h:7132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7132) · [LMX adapter: audio.lm2:27890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27890)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_36519120f26b0abe).

  <a id="reading-method-capi_36519120f26b0abe"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\qdetector_cccf_get_range`](../../docs/core_catalog/bindings/audio.lm2#L27918)

  Get carrier offset search range

  **Call shape [`qdetector_cccf_get_range`](../../docs/core_catalog/bindings/audio.lm2#L27918):**

  ```lm2
  audio.dsp\liquid_dsp\qdetector_cccf_get_range(input__q)
  ```

  **C implementation:** [qdetector.proto.c:398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdetector.proto.c&lang=en#line-398)

  Source: [liquid.h:7089](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7089) · [LMX adapter: audio.lm2:27890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27890) · [liquid.h:7132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7132) · [LMX adapter: audio.lm2:27890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27890)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2b13fe197638a4a4).

  <a id="reading-method-capi_2b13fe197638a4a4"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\qdetector_cccf_get_rxy`](../../docs/core_catalog/bindings/audio.lm2#L27925)

  Get correlator output of detected frame

  **Call shape [`qdetector_cccf_get_rxy`](../../docs/core_catalog/bindings/audio.lm2#L27925):**

  ```lm2
  audio.dsp\liquid_dsp\qdetector_cccf_get_rxy(input__q)
  ```

  **C implementation:** [qdetector.proto.c:455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdetector.proto.c&lang=en#line-455)

  Source: [liquid.h:7117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7117) · [LMX adapter: audio.lm2:27890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27890) · [liquid.h:7132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7132) · [LMX adapter: audio.lm2:27890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27890)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_023a6cec69512fa3).

  <a id="reading-method-capi_023a6cec69512fa3"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\qdetector_cccf_get_seq_len`](../../docs/core_catalog/bindings/audio.lm2#L27982)

  Get length of original sequence

  **Call shape [`qdetector_cccf_get_seq_len`](../../docs/core_catalog/bindings/audio.lm2#L27982):**

  ```lm2
  audio.dsp\liquid_dsp\qdetector_cccf_get_seq_len(input__q)
  ```

  **C implementation:** [qdetector.proto.c:437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdetector.proto.c&lang=en#line-437)

  Source: [liquid.h:7108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7108) · [LMX adapter: audio.lm2:27968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27968) · [liquid.h:7132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7132) · [LMX adapter: audio.lm2:27968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27968)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_562efd4a9c1ab5e0).

  <a id="reading-method-capi_562efd4a9c1ab5e0"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\qdetector_cccf_get_sequence`](../../docs/core_catalog/bindings/audio.lm2#L27886)

  Get pointer to original sequence

  **Call shape [`qdetector_cccf_get_sequence`](../../docs/core_catalog/bindings/audio.lm2#L27886):**

  ```lm2
  audio.dsp\liquid_dsp\qdetector_cccf_get_sequence(input__q)
  ```

  **C implementation:** [qdetector.proto.c:443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdetector.proto.c&lang=en#line-443)

  Source: [liquid.h:7111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7111) · [LMX adapter: audio.lm2:27879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27879) · [liquid.h:7132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7132) · [LMX adapter: audio.lm2:27879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27879)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9e4d98a10d35cbfc).

  <a id="reading-method-capi_9e4d98a10d35cbfc"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\qdetector_cccf_get_tau`](../../docs/core_catalog/bindings/audio.lm2#L27932)

  Get fractional timing offset estimate of detected frame

  **Call shape [`qdetector_cccf_get_tau`](../../docs/core_catalog/bindings/audio.lm2#L27932):**

  ```lm2
  audio.dsp\liquid_dsp\qdetector_cccf_get_tau(input__q)
  ```

  **C implementation:** [qdetector.proto.c:461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdetector.proto.c&lang=en#line-461)

  Source: [liquid.h:7120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7120) · [LMX adapter: audio.lm2:27890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27890) · [liquid.h:7132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7132) · [LMX adapter: audio.lm2:27890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27890)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_66aab2f14ba3ca9e).

  <a id="reading-method-capi_66aab2f14ba3ca9e"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\qdetector_cccf_get_threshold`](../../docs/core_catalog/bindings/audio.lm2#L27939)

  get detection threshold

  **Call shape [`qdetector_cccf_get_threshold`](../../docs/core_catalog/bindings/audio.lm2#L27939):**

  ```lm2
  audio.dsp\liquid_dsp\qdetector_cccf_get_threshold(input__q)
  ```

  **C implementation:** [qdetector.proto.c:380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdetector.proto.c&lang=en#line-380)

  Source: [liquid.h:7081](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7081) · [LMX adapter: audio.lm2:27890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27890) · [liquid.h:7132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7132) · [LMX adapter: audio.lm2:27890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27890)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0d16cccacdcb137a).

  <a id="reading-method-capi_0d16cccacdcb137a"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\qdetector_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L27957)

  Print synchronizer object information to stdout

  **Call shape [`qdetector_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L27957):**

  ```lm2
  audio.dsp\liquid_dsp\qdetector_cccf_print(input__q)
  ```

  **C implementation:** [qdetector.proto.c:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdetector.proto.c&lang=en#line-325)

  Source: [liquid.h:7074](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7074) · [LMX adapter: audio.lm2:27943](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27943) · [liquid.h:7132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7132) · [LMX adapter: audio.lm2:27943](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27943)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_82601babd4ec3e42).

  <a id="reading-method-capi_82601babd4ec3e42"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\qdetector_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L27964)

  Reset synchronizer object's internal buffer

  **Call shape [`qdetector_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L27964):**

  ```lm2
  audio.dsp\liquid_dsp\qdetector_cccf_reset(input__q)
  ```

  **C implementation:** [qdetector.proto.c:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdetector.proto.c&lang=en#line-338)

  Source: [liquid.h:7071](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7071) · [LMX adapter: audio.lm2:27943](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27943) · [liquid.h:7132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7132) · [LMX adapter: audio.lm2:27943](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27943)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_30421fd1015e7ddf).

  <a id="reading-method-capi_30421fd1015e7ddf"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\qdetector_cccf_set_range`](../../docs/core_catalog/bindings/audio.lm2#L17864)

  Set carrier offset search range; note that the larger this value is, the more clock cycles execute() will require. This value is actually a percentage of the input sample rate: fmax = 2 * pi * _dphi_max/Fs relative to sample rate [radians/sample]

  **Call shape [`qdetector_cccf_set_range`](../../docs/core_catalog/bindings/audio.lm2#L17864):**

  ```lm2
  audio.dsp\liquid_dsp\qdetector_cccf_set_range(input__q input__dphi_max)
  ```

  **C implementation:** [qdetector.proto.c:404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdetector.proto.c&lang=en#line-404)

  Source: [liquid.h:7092](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7092) · [LMX adapter: audio.lm2:17854](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17854) · [liquid.h:7132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7132) · [LMX adapter: audio.lm2:17854](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17854)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c5eb626418125c19).

  <a id="reading-method-capi_c5eb626418125c19"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\qdetector_cccf_set_range_index`](../../docs/core_catalog/bindings/audio.lm2#L17890)

  Set carrier offset search range based on the FFT offset index 0 <= _index_max < sequence_len

  **Call shape [`qdetector_cccf_set_range_index`](../../docs/core_catalog/bindings/audio.lm2#L17890):**

  ```lm2
  audio.dsp\liquid_dsp\qdetector_cccf_set_range_index(input__q input__index_max)
  ```

  **C implementation:** [qdetector.proto.c:419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdetector.proto.c&lang=en#line-419)

  Source: [liquid.h:7101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7101) · [LMX adapter: audio.lm2:17882](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17882) · [liquid.h:7132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7132) · [LMX adapter: audio.lm2:17882](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17882)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_8ce278c1bb49bb45).

  <a id="reading-method-capi_8ce278c1bb49bb45"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\qdetector_cccf_set_threshold`](../../docs/core_catalog/bindings/audio.lm2#L17877)

  Set detection threshold (should be between 0 and 1, good starting point is 0.5)

  **Call shape [`qdetector_cccf_set_threshold`](../../docs/core_catalog/bindings/audio.lm2#L17877):**

  ```lm2
  audio.dsp\liquid_dsp\qdetector_cccf_set_threshold(input__q input__threshold)
  ```

  **C implementation:** [qdetector.proto.c:386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdetector.proto.c&lang=en#line-386)

  Source: [liquid.h:7084](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7084) · [LMX adapter: audio.lm2:17868](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17868) · [liquid.h:7132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7132) · [LMX adapter: audio.lm2:17868](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17868)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_144cdf83e0b23ef0).

  <a id="reading-method-capi_144cdf83e0b23ef0"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\qdsync_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L27994)

  Copy object recursively including all internal objects and state

  **Call shape [`qdsync_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L27994):**

  ```lm2
  audio.dsp\liquid_dsp\qdsync_cccf_copy(input__q)
  ```

  **C implementation:** [qdsync.proto.c:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdsync.proto.c&lang=en#line-158)

  Source: [liquid.h:7201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7201) · [LMX adapter: audio.lm2:27987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27987) · [liquid.h:7270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7270) · [LMX adapter: audio.lm2:27987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27987)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e55ed936a38cd1e7).

  <a id="reading-method-capi_e55ed936a38cd1e7"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\qdsync_cccf_create_linear`](../../docs/core_catalog/bindings/audio.lm2#L21222)

  create detector with generic sequence

  **Call shape [`qdsync_cccf_create_linear`](../../docs/core_catalog/bindings/audio.lm2#L21222):**

  ```lm2
  audio.dsp\liquid_dsp\qdsync_cccf_create_linear(input__s input__s_len input__ftype input__k input__m input__beta input__callback input__context)
  ```

  **C implementation:** [qdsync.proto.c:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdsync.proto.c&lang=en#line-116)

  Source: [liquid.h:7159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7159) · [LMX adapter: audio.lm2:21203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21203) · [liquid.h:7270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7270) · [LMX adapter: audio.lm2:21203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21203)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_570dad119e72ff93).

  <a id="reading-method-capi_570dad119e72ff93"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\qdsync_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L28069)

  Destroy synchronizer object and free all internal memory

  **Call shape [`qdsync_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L28069):**

  ```lm2
  audio.dsp\liquid_dsp\qdsync_cccf_destroy(input__q)
  ```

  **C implementation:** [qdsync.proto.c:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdsync.proto.c&lang=en#line-184)

  Source: [liquid.h:7204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7204) · [LMX adapter: audio.lm2:28062](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28062) · [liquid.h:7270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7270) · [LMX adapter: audio.lm2:28062](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28062)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f472d0f98c4874b9).

  <a id="reading-method-capi_f472d0f98c4874b9"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\qdsync_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L17975)

  execute block of samples

  **Call shape [`qdsync_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L17975):**

  ```lm2
  audio.dsp\liquid_dsp\qdsync_cccf_execute(input__q input__buf input__buf_len)
  ```

  **C implementation:** [qdsync.proto.c:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdsync.proto.c&lang=en#line-303)

  Source: [liquid.h:7241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7241) · [LMX adapter: audio.lm2:17964](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17964) · [liquid.h:7270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7270) · [LMX adapter: audio.lm2:17964](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17964)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_67afc407811c1721).

  <a id="reading-method-capi_67afc407811c1721"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\qdsync_cccf_get_dphi`](../../docs/core_catalog/bindings/audio.lm2#L28016)

  Get synchronizer frequency offset estimate after frame was detected

  **Call shape [`qdsync_cccf_get_dphi`](../../docs/core_catalog/bindings/audio.lm2#L28016):**

  ```lm2
  audio.dsp\liquid_dsp\qdsync_cccf_get_dphi(input__q)
  ```

  **C implementation:** [qdsync.proto.c:361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdsync.proto.c&lang=en#line-361)

  Source: [liquid.h:7264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7264) · [LMX adapter: audio.lm2:28009](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28009) · [liquid.h:7270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7270) · [LMX adapter: audio.lm2:28009](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28009)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_75c6ffe48c7d7373).

  <a id="reading-method-capi_75c6ffe48c7d7373"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\qdsync_cccf_get_gamma`](../../docs/core_catalog/bindings/audio.lm2#L28023)

  Get synchronizer channel gain after frame was detected

  **Call shape [`qdsync_cccf_get_gamma`](../../docs/core_catalog/bindings/audio.lm2#L28023):**

  ```lm2
  audio.dsp\liquid_dsp\qdsync_cccf_get_gamma(input__q)
  ```

  **C implementation:** [qdsync.proto.c:355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdsync.proto.c&lang=en#line-355)

  Source: [liquid.h:7261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7261) · [LMX adapter: audio.lm2:28009](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28009) · [liquid.h:7270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7270) · [LMX adapter: audio.lm2:28009](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28009)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6cfcbb4cd6549adb).

  <a id="reading-method-capi_6cfcbb4cd6549adb"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\qdsync_cccf_get_phi`](../../docs/core_catalog/bindings/audio.lm2#L28030)

  Get synchronizer phase offset estimate after frame was detected

  **Call shape [`qdsync_cccf_get_phi`](../../docs/core_catalog/bindings/audio.lm2#L28030):**

  ```lm2
  audio.dsp\liquid_dsp\qdsync_cccf_get_phi(input__q)
  ```

  **C implementation:** [qdsync.proto.c:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdsync.proto.c&lang=en#line-367)

  Source: [liquid.h:7267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7267) · [LMX adapter: audio.lm2:28009](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28009) · [liquid.h:7270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7270) · [LMX adapter: audio.lm2:28009](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28009)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_fb8d04912662de16).

  <a id="reading-method-capi_fb8d04912662de16"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\qdsync_cccf_get_range`](../../docs/core_catalog/bindings/audio.lm2#L28037)

  Get carrier offset search range

  **Call shape [`qdsync_cccf_get_range`](../../docs/core_catalog/bindings/audio.lm2#L28037):**

  ```lm2
  audio.dsp\liquid_dsp\qdsync_cccf_get_range(input__q)
  ```

  **C implementation:** [qdsync.proto.c:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdsync.proto.c&lang=en#line-235)

  Source: [liquid.h:7223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7223) · [LMX adapter: audio.lm2:28009](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28009) · [liquid.h:7270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7270) · [LMX adapter: audio.lm2:28009](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28009)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_70bef32bd911f750).

  <a id="reading-method-capi_70bef32bd911f750"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\qdsync_cccf_get_rxy`](../../docs/core_catalog/bindings/audio.lm2#L28044)

  Get synchronizer correlator output after frame was detected

  **Call shape [`qdsync_cccf_get_rxy`](../../docs/core_catalog/bindings/audio.lm2#L28044):**

  ```lm2
  audio.dsp\liquid_dsp\qdsync_cccf_get_rxy(input__q)
  ```

  **C implementation:** [qdsync.proto.c:343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdsync.proto.c&lang=en#line-343)

  Source: [liquid.h:7255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7255) · [LMX adapter: audio.lm2:28009](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28009) · [liquid.h:7270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7270) · [LMX adapter: audio.lm2:28009](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28009)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_423bbf2bbbd4cb67).

  <a id="reading-method-capi_423bbf2bbbd4cb67"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\qdsync_cccf_get_seq_len`](../../docs/core_catalog/bindings/audio.lm2#L28108)

  Get length of original sequence

  **Call shape [`qdsync_cccf_get_seq_len`](../../docs/core_catalog/bindings/audio.lm2#L28108):**

  ```lm2
  audio.dsp\liquid_dsp\qdsync_cccf_get_seq_len(input__q)
  ```

  <a id="worked-capi_b8d7d3c32e0f6b9e"></a>
  **LMX example · `qdsync_cccf_get_seq_len`**

  Compare the result of `qdsync_cccf_get_seq_len` with a threshold of 16, including the boundary.

  ```lm2
  measured :uint audio.dsp\liquid_dsp\qdsync_cccf_get_seq_len(_q)
  atLeast16 :int (measured >= 16)
  ```

  The test is false for 15 and true for 16. The measured value remains available.

  **C implementation:** [qdsync.proto.c:331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdsync.proto.c&lang=en#line-331)

  Source: [liquid.h:7249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7249) · [LMX adapter: audio.lm2:28101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28101) · [liquid.h:7270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7270) · [LMX adapter: audio.lm2:28101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28101)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b8d7d3c32e0f6b9e).

  <a id="reading-method-capi_b8d7d3c32e0f6b9e"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\qdsync_cccf_get_sequence`](../../docs/core_catalog/bindings/audio.lm2#L28005)

  Get pointer to original sequence

  **Call shape [`qdsync_cccf_get_sequence`](../../docs/core_catalog/bindings/audio.lm2#L28005):**

  ```lm2
  audio.dsp\liquid_dsp\qdsync_cccf_get_sequence(input__q)
  ```

  **C implementation:** [qdsync.proto.c:337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdsync.proto.c&lang=en#line-337)

  Source: [liquid.h:7252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7252) · [LMX adapter: audio.lm2:27998](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27998) · [liquid.h:7270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7270) · [LMX adapter: audio.lm2:27998](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27998)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b1dfbf4fbe177359).

  <a id="reading-method-capi_b1dfbf4fbe177359"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\qdsync_cccf_get_tau`](../../docs/core_catalog/bindings/audio.lm2#L28051)

  Get synchronizer fractional timing offset after frame was detected

  **Call shape [`qdsync_cccf_get_tau`](../../docs/core_catalog/bindings/audio.lm2#L28051):**

  ```lm2
  audio.dsp\liquid_dsp\qdsync_cccf_get_tau(input__q)
  ```

  **C implementation:** [qdsync.proto.c:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdsync.proto.c&lang=en#line-349)

  Source: [liquid.h:7258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7258) · [LMX adapter: audio.lm2:28009](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28009) · [liquid.h:7270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7270) · [LMX adapter: audio.lm2:28009](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28009)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_aa15db59a97ffce5).

  <a id="reading-method-capi_aa15db59a97ffce5"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\qdsync_cccf_get_threshold`](../../docs/core_catalog/bindings/audio.lm2#L28058)

  Get detection threshold

  **Call shape [`qdsync_cccf_get_threshold`](../../docs/core_catalog/bindings/audio.lm2#L28058):**

  ```lm2
  audio.dsp\liquid_dsp\qdsync_cccf_get_threshold(input__q)
  ```

  **C implementation:** [qdsync.proto.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdsync.proto.c&lang=en#line-223)

  Source: [liquid.h:7216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7216) · [LMX adapter: audio.lm2:28009](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28009) · [liquid.h:7270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7270) · [LMX adapter: audio.lm2:28009](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28009)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d6bab1f3d2e9a33b).

  <a id="reading-method-capi_d6bab1f3d2e9a33b"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\qdsync_cccf_is_detected`](../../docs/core_catalog/bindings/audio.lm2#L28076)

  Return flag indicating if sequence has been detected or not

  **Call shape [`qdsync_cccf_is_detected`](../../docs/core_catalog/bindings/audio.lm2#L28076):**

  ```lm2
  audio.dsp\liquid_dsp\qdsync_cccf_is_detected(input__q)
  ```

  **C implementation:** [qdsync.proto.c:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdsync.proto.c&lang=en#line-217)

  Source: [liquid.h:7213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7213) · [LMX adapter: audio.lm2:28062](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28062) · [liquid.h:7270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7270) · [LMX adapter: audio.lm2:28062](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28062)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9c2230f69cc49fde).

  <a id="reading-method-capi_9c2230f69cc49fde"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\qdsync_cccf_is_open`](../../docs/core_catalog/bindings/audio.lm2#L28083)

  Return flag indicating if synchronizer actively running.

  **Call shape [`qdsync_cccf_is_open`](../../docs/core_catalog/bindings/audio.lm2#L28083):**

  ```lm2
  audio.dsp\liquid_dsp\qdsync_cccf_is_open(input__q)
  ```

  **C implementation:** [qdsync.proto.c:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdsync.proto.c&lang=en#line-325)

  Source: [liquid.h:7246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7246) · [LMX adapter: audio.lm2:28062](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28062) · [liquid.h:7270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7270) · [LMX adapter: audio.lm2:28062](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28062)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f2f5a3c454e69ecb).

  <a id="reading-method-capi_f2f5a3c454e69ecb"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\qdsync_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L28090)

  Print synchronizer object information to stdout

  **Call shape [`qdsync_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L28090):**

  ```lm2
  audio.dsp\liquid_dsp\qdsync_cccf_print(input__q)
  ```

  **C implementation:** [qdsync.proto.c:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdsync.proto.c&lang=en#line-209)

  Source: [liquid.h:7210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7210) · [LMX adapter: audio.lm2:28062](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28062) · [liquid.h:7270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7270) · [LMX adapter: audio.lm2:28062](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28062)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f43d6e8ff03c640d).

  <a id="reading-method-capi_f43d6e8ff03c640d"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\qdsync_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L28097)

  Reset synchronizer object's internal buffer

  **Call shape [`qdsync_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L28097):**

  ```lm2
  audio.dsp\liquid_dsp\qdsync_cccf_reset(input__q)
  ```

  **C implementation:** [qdsync.proto.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdsync.proto.c&lang=en#line-199)

  Source: [liquid.h:7207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7207) · [LMX adapter: audio.lm2:28062](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28062) · [liquid.h:7270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7270) · [LMX adapter: audio.lm2:28062](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28062)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1201cb515c4fa5f5).

  <a id="reading-method-capi_1201cb515c4fa5f5"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\qdsync_cccf_set_buf_len`](../../docs/core_catalog/bindings/audio.lm2#L17989)

  Set callback buffer size (the number of symbol provided to the callback whenever it is invoked).

  **Call shape [`qdsync_cccf_set_buf_len`](../../docs/core_catalog/bindings/audio.lm2#L17989):**

  ```lm2
  audio.dsp\liquid_dsp\qdsync_cccf_set_buf_len(input__q input__buf_len)
  ```

  **C implementation:** [qdsync.proto.c:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdsync.proto.c&lang=en#line-262)

  Source: [liquid.h:7237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7237) · [LMX adapter: audio.lm2:17980](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17980) · [liquid.h:7270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7270) · [LMX adapter: audio.lm2:17980](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17980)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_7d0bac9a3bfbac4d).

  <a id="reading-method-capi_7d0bac9a3bfbac4d"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\qdsync_cccf_set_callback`](../../docs/core_catalog/bindings/audio.lm2#L17945)

  Set user-defined callback method

  **Call shape [`qdsync_cccf_set_callback`](../../docs/core_catalog/bindings/audio.lm2#L17945):**

  ```lm2
  audio.dsp\liquid_dsp\qdsync_cccf_set_callback(input__q input__callback)
  ```

  **C implementation:** [qdsync.proto.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdsync.proto.c&lang=en#line-247)

  Source: [liquid.h:7230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7230) · [LMX adapter: audio.lm2:17936](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17936) · [liquid.h:7270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7270) · [LMX adapter: audio.lm2:17936](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17936)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_47f6141016fd22f0).

  <a id="reading-method-capi_47f6141016fd22f0"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\qdsync_cccf_set_context`](../../docs/core_catalog/bindings/audio.lm2#L17959)

  Set user-defined context value

  **Call shape [`qdsync_cccf_set_context`](../../docs/core_catalog/bindings/audio.lm2#L17959):**

  ```lm2
  audio.dsp\liquid_dsp\qdsync_cccf_set_context(input__q input__context)
  ```

  **C implementation:** [qdsync.proto.c:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdsync.proto.c&lang=en#line-254)

  Source: [liquid.h:7234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7234) · [LMX adapter: audio.lm2:17950](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17950) · [liquid.h:7270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7270) · [LMX adapter: audio.lm2:17950](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17950)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3ee3940cfbad0f1b).

  <a id="reading-method-capi_3ee3940cfbad0f1b"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\qdsync_cccf_set_range`](../../docs/core_catalog/bindings/audio.lm2#L17918)

  Set carrier offset search range

  **Call shape [`qdsync_cccf_set_range`](../../docs/core_catalog/bindings/audio.lm2#L17918):**

  ```lm2
  audio.dsp\liquid_dsp\qdsync_cccf_set_range(input__q input__dphi_max)
  ```

  **C implementation:** [qdsync.proto.c:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdsync.proto.c&lang=en#line-241)

  Source: [liquid.h:7226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7226) · [LMX adapter: audio.lm2:17909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17909) · [liquid.h:7270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7270) · [LMX adapter: audio.lm2:17909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17909)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0173283a895d9822).

  <a id="reading-method-capi_0173283a895d9822"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\qdsync_cccf_set_threshold`](../../docs/core_catalog/bindings/audio.lm2#L17931)

  Set detection threshold

  **Call shape [`qdsync_cccf_set_threshold`](../../docs/core_catalog/bindings/audio.lm2#L17931):**

  ```lm2
  audio.dsp\liquid_dsp\qdsync_cccf_set_threshold(input__q input__threshold)
  ```

  **C implementation:** [qdsync.proto.c:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqdsync.proto.c&lang=en#line-229)

  Source: [liquid.h:7219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7219) · [LMX adapter: audio.lm2:17922](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17922) · [liquid.h:7270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7270) · [LMX adapter: audio.lm2:17922](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17922)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_62402598f98ef6af).

  <a id="reading-method-capi_62402598f98ef6af"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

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

- [`audio.dsp\channel_cccf_add_carrier_offset`](../../docs/core_catalog/bindings/audio.lm2#L10639)

  Include carrier offset impairment

  **Call shape [`channel_cccf_add_carrier_offset`](../../docs/core_catalog/bindings/audio.lm2#L10639):**

  ```lm2
  audio.dsp\liquid_dsp\channel_cccf_add_carrier_offset(input__q input__frequency input__phase)
  ```

  **C implementation:** [channel.proto.c:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fchannel%2Fsrc%2Fchannel.proto.c&lang=en#line-160)

  Source: [liquid.h:1177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1177) · [LMX adapter: audio.lm2:10630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10630) · [liquid.h:1219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1219) · [LMX adapter: audio.lm2:10630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10630)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f2190b78f82b0496).

  <a id="reading-method-capi_f2190b78f82b0496"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\channel_cccf_add_multipath`](../../docs/core_catalog/bindings/audio.lm2#L10695)

  Include multi-path channel impairment

  **Call shape [`channel_cccf_add_multipath`](../../docs/core_catalog/bindings/audio.lm2#L10695):**

  ```lm2
  audio.dsp\liquid_dsp\channel_cccf_add_multipath(input__q input__h input__h_len)
  ```

  **C implementation:** [channel.proto.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fchannel%2Fsrc%2Fchannel.proto.c&lang=en#line-181)

  Source: [liquid.h:1185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1185) · [LMX adapter: audio.lm2:10685](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10685) · [liquid.h:1219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1219) · [LMX adapter: audio.lm2:10685](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10685)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_988161c142581230).

  <a id="reading-method-capi_988161c142581230"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\channel_cccf_add_shadowing`](../../docs/core_catalog/bindings/audio.lm2#L10665)

  Include slowly-varying shadowing impairment

  **Call shape [`channel_cccf_add_shadowing`](../../docs/core_catalog/bindings/audio.lm2#L10665):**

  ```lm2
  audio.dsp\liquid_dsp\channel_cccf_add_shadowing(input__q input__sigma input__fd)
  ```

  **C implementation:** [channel.proto.c:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fchannel%2Fsrc%2Fchannel.proto.c&lang=en#line-228)

  Source: [liquid.h:1193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1193) · [LMX adapter: audio.lm2:10656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10656) · [liquid.h:1219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1219) · [LMX adapter: audio.lm2:10656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10656)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9d0c29442434f9de).

  <a id="reading-method-capi_9d0c29442434f9de"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\channel_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L5742)

  Copy object including all internal objects and state

  **Call shape [`channel_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L5742):**

  ```lm2
  audio.dsp\liquid_dsp\channel_cccf_copy(input__q)
  ```

  **C implementation:** [channel.proto.c:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fchannel%2Fsrc%2Fchannel.proto.c&lang=en#line-84)

  Source: [liquid.h:1160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1160) · [LMX adapter: audio.lm2:5736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5736) · [liquid.h:1219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1219) · [LMX adapter: audio.lm2:5736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5736)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b886a1e9c09e3126).

  <a id="reading-method-capi_b886a1e9c09e3126"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\channel_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L27433)

  Create channel object with default parameters

  **Call shape [`channel_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L27433):**

  ```lm2
  audio.dsp\liquid_dsp\channel_cccf_create()
  ```

  **C implementation:** [channel.proto.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fchannel%2Fsrc%2Fchannel.proto.c&lang=en#line-61)

  Source: [liquid.h:1157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1157) · [LMX adapter: audio.lm2:27427](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27427) · [liquid.h:1219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1219) · [LMX adapter: audio.lm2:27427](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27427)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_337005c3888af451).

  <a id="reading-method-capi_337005c3888af451"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\channel_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5752)

  Destroy channel object, freeing all internal memory

  **Call shape [`channel_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5752):**

  ```lm2
  audio.dsp\liquid_dsp\channel_cccf_destroy(input__q)
  ```

  **C implementation:** [channel.proto.c:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fchannel%2Fsrc%2Fchannel.proto.c&lang=en#line-110)

  Source: [liquid.h:1163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1163) · [LMX adapter: audio.lm2:5746](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5746) · [liquid.h:1219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1219) · [LMX adapter: audio.lm2:5746](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5746)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f162f45ea768aaf3).

  <a id="reading-method-capi_f162f45ea768aaf3"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\channel_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L10680)

  Apply channel impairments on single input sample

  **Call shape [`channel_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L10680):**

  ```lm2
  audio.dsp\liquid_dsp\channel_cccf_execute(input__q input__x input__y)
  ```

  **C implementation:** [channel.proto.c:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fchannel%2Fsrc%2Fchannel.proto.c&lang=en#line-260)

  Source: [liquid.h:1201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1201) · [LMX adapter: audio.lm2:10670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10670) · [liquid.h:1219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1219) · [LMX adapter: audio.lm2:10670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10670)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_be6eaeb34ce1c5a8).

  <a id="reading-method-capi_be6eaeb34ce1c5a8"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\channel_cccf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L10712)

  Apply channel impairments on block of samples

  **Call shape [`channel_cccf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L10712):**

  ```lm2
  audio.dsp\liquid_dsp\channel_cccf_execute_block(input__q input__x input__n input__y)
  ```

  **C implementation:** [channel.proto.c:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fchannel%2Fsrc%2Fchannel.proto.c&lang=en#line-305)

  Source: [liquid.h:1209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1209) · [LMX adapter: audio.lm2:10700](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10700) · [liquid.h:1219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1219) · [LMX adapter: audio.lm2:10700](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10700)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_60900a55f0680b98).

  <a id="reading-method-capi_60900a55f0680b98"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\channel_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L5758)

  Print channel object internals to standard output

  **Call shape [`channel_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L5758):**

  ```lm2
  audio.dsp\liquid_dsp\channel_cccf_print(input__q)
  ```

  **C implementation:** [channel.proto.c:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fchannel%2Fsrc%2Fchannel.proto.c&lang=en#line-125)

  Source: [liquid.h:1166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1166) · [LMX adapter: audio.lm2:5746](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5746) · [liquid.h:1219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1219) · [LMX adapter: audio.lm2:5746](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5746)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_62772c12fb83d4e7).

  <a id="reading-method-capi_62772c12fb83d4e7"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\tvmpch_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L30318)

  Copy object including all internal objects and state

  **Call shape [`tvmpch_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L30318):**

  ```lm2
  audio.dsp\liquid_dsp\tvmpch_cccf_copy(input__q)
  ```

  <a id="worked-capi_89a6bcdeba4e30c0"></a>
  **LMX example · `tvmpch_cccf_copy`**

  Collect the inputs of `tvmpch_cccf_copy` in one method description.

  ```lm2
  ReadTvmpchCccfCopy:
      _q :audio.dsp\liquid_dsp\tvmpch_cccf
      return: audio.dsp\liquid_dsp\tvmpch_cccf
      run:
          return: audio.dsp\liquid_dsp\tvmpch_cccf_copy(_q)
  ```

  Calling `run` yields a `tvmpch_cccf` value that another method of the same input type can receive.

  **C implementation:** [tvmpch.proto.c:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fchannel%2Fsrc%2Ftvmpch.proto.c&lang=en#line-86)

  Source: [liquid.h:1252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1252) · [LMX adapter: audio.lm2:30312](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30312) · [liquid.h:1294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1294) · [LMX adapter: audio.lm2:30312](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30312)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_89a6bcdeba4e30c0).

  <a id="reading-method-capi_89a6bcdeba4e30c0"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\tvmpch_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L24508)

  Create time-varying multi-path channel emulator object, specifying the number of coefficients, the standard deviation of coefficients, and the coherence time. The larger the standard deviation, the more dramatic the frequency response of the channel. The shorter the coherent time, the faster the channel effects.

  **Call shape [`tvmpch_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L24508):**

  ```lm2
  audio.dsp\liquid_dsp\tvmpch_cccf_create(input__n input__std input__tau)
  ```

  **C implementation:** [tvmpch.proto.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fchannel%2Fsrc%2Ftvmpch.proto.c&lang=en#line-49)

  Source: [liquid.h:1240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1240) · [LMX adapter: audio.lm2:24497](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24497) · [liquid.h:1294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1294) · [LMX adapter: audio.lm2:24497](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24497)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_fe871e3700e63ea0).

  <a id="reading-method-capi_fe871e3700e63ea0"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\tvmpch_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L30328)

  Destroy channel object, freeing all internal memory

  **Call shape [`tvmpch_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L30328):**

  ```lm2
  audio.dsp\liquid_dsp\tvmpch_cccf_destroy(input__q)
  ```

  **C implementation:** [tvmpch.proto.c:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fchannel%2Fsrc%2Ftvmpch.proto.c&lang=en#line-107)

  Source: [liquid.h:1255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1255) · [LMX adapter: audio.lm2:30322](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30322) · [liquid.h:1294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1294) · [LMX adapter: audio.lm2:30322](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30322)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_21ec7f6af842854f).

  <a id="reading-method-capi_21ec7f6af842854f"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\tvmpch_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L24232)

  Compute output sample

  **Call shape [`tvmpch_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L24232):**

  ```lm2
  audio.dsp\liquid_dsp\tvmpch_cccf_execute(input__q input__y)
  ```

  **C implementation:** [tvmpch.proto.c:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fchannel%2Fsrc%2Ftvmpch.proto.c&lang=en#line-156)

  Source: [liquid.h:1270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1270) · [LMX adapter: audio.lm2:24224](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24224) · [liquid.h:1294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1294) · [LMX adapter: audio.lm2:24224](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24224)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f20e4046871cad18).

  <a id="reading-method-capi_f20e4046871cad18"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\tvmpch_cccf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L24249)

  Apply channel impairments on a block of samples

  **Call shape [`tvmpch_cccf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L24249):**

  ```lm2
  audio.dsp\liquid_dsp\tvmpch_cccf_execute_block(input__q input__x input__n input__y)
  ```

  **C implementation:** [tvmpch.proto.c:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fchannel%2Fsrc%2Ftvmpch.proto.c&lang=en#line-183)

  Source: [liquid.h:1284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1284) · [LMX adapter: audio.lm2:24237](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24237) · [liquid.h:1294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1294) · [LMX adapter: audio.lm2:24237](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24237)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_bccc9206e926b160).

  <a id="reading-method-capi_bccc9206e926b160"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\tvmpch_cccf_execute_one`](../../docs/core_catalog/bindings/audio.lm2#L24219)

  Execute filter on one sample, equivalent to push() and execute()

  **Call shape [`tvmpch_cccf_execute_one`](../../docs/core_catalog/bindings/audio.lm2#L24219):**

  ```lm2
  audio.dsp\liquid_dsp\tvmpch_cccf_execute_one(input__q input__x input__y)
  ```

  **C implementation:** [tvmpch.proto.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fchannel%2Fsrc%2Ftvmpch.proto.c&lang=en#line-169)

  Source: [liquid.h:1276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1276) · [LMX adapter: audio.lm2:24209](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24209) · [liquid.h:1294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1294) · [LMX adapter: audio.lm2:24209](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24209)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3f22ee6ac517a5be).

  <a id="reading-method-capi_3f22ee6ac517a5be"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\tvmpch_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L30334)

  Print channel object internals to standard output

  **Call shape [`tvmpch_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L30334):**

  ```lm2
  audio.dsp\liquid_dsp\tvmpch_cccf_print(input__q)
  ```

  **C implementation:** [tvmpch.proto.c:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fchannel%2Fsrc%2Ftvmpch.proto.c&lang=en#line-123)

  Source: [liquid.h:1261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1261) · [LMX adapter: audio.lm2:30322](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30322) · [liquid.h:1294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1294) · [LMX adapter: audio.lm2:30322](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30322)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b53f10b3b544bef7).

  <a id="reading-method-capi_b53f10b3b544bef7"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\tvmpch_cccf_push`](../../docs/core_catalog/bindings/audio.lm2#L24204)

  Push sample into emulator

  **Call shape [`tvmpch_cccf_push`](../../docs/core_catalog/bindings/audio.lm2#L24204):**

  ```lm2
  audio.dsp\liquid_dsp\tvmpch_cccf_push(input__q input__x)
  ```

  **C implementation:** [tvmpch.proto.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fchannel%2Fsrc%2Ftvmpch.proto.c&lang=en#line-139)

  Source: [liquid.h:1264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1264) · [LMX adapter: audio.lm2:24196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24196) · [liquid.h:1294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1294) · [LMX adapter: audio.lm2:24196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24196)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1338cf98c8e9d126).

  <a id="reading-method-capi_1338cf98c8e9d126"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\tvmpch_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L30340)

  Reset channel object's state, clearing internal buffers

  **Call shape [`tvmpch_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L30340):**

  ```lm2
  audio.dsp\liquid_dsp\tvmpch_cccf_reset(input__q)
  ```

  **C implementation:** [tvmpch.proto.c:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fchannel%2Fsrc%2Ftvmpch.proto.c&lang=en#line-116)

  Source: [liquid.h:1258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1258) · [LMX adapter: audio.lm2:30322](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30322) · [liquid.h:1294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1294) · [LMX adapter: audio.lm2:30322](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30322)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_22eaf685f3130ccd).

  <a id="reading-method-capi_22eaf685f3130ccd"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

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

- [`audio.dsp\eqlms_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L6446)

  Copy object including all internal objects and state

  **Call shape [`eqlms_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L6446):**

  ```lm2
  audio.dsp\liquid_dsp\eqlms_cccf_copy(input__q)
  ```

  **C implementation:** [eqlms.proto.c:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=en#line-182)

  Source: [liquid.h:1483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1483) · [LMX adapter: audio.lm2:6440](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6440) · [liquid.h:1597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1597) · [LMX adapter: audio.lm2:6440](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6440)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f501d0f28ce7c5d2).

  <a id="reading-method-capi_f501d0f28ce7c5d2"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\eqlms_cccf_copy_coefficients`](../../docs/core_catalog/bindings/audio.lm2#L11444)

  Copy internal coefficients to external buffer

  **Call shape [`eqlms_cccf_copy_coefficients`](../../docs/core_catalog/bindings/audio.lm2#L11444):**

  ```lm2
  audio.dsp\liquid_dsp\eqlms_cccf_copy_coefficients(input__q input__w)
  ```

  **C implementation:** [eqlms.proto.c:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=en#line-286)

  Source: [liquid.h:1510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1510) · [LMX adapter: audio.lm2:11436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11436) · [liquid.h:1597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1597) · [LMX adapter: audio.lm2:11436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11436)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0bb6125a6237586c).

  <a id="reading-method-capi_0bb6125a6237586c"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\eqlms_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L20987)

  Create LMS EQ initialized with external coefficients

  **Call shape [`eqlms_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L20987):**

  ```lm2
  audio.dsp\liquid_dsp\eqlms_cccf_create(input__h input__n)
  ```

  **C implementation:** [eqlms.proto.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=en#line-54)

  Source: [liquid.h:1446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1446) · [LMX adapter: audio.lm2:20979](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20979) · [liquid.h:1597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1597) · [LMX adapter: audio.lm2:20979](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20979)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_af5053002b6ff9a2).

  <a id="reading-method-capi_af5053002b6ff9a2"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\eqlms_cccf_create_lowpass`](../../docs/core_catalog/bindings/audio.lm2#L24327)

  Create LMS EQ initialized with low-pass filter

  **Call shape [`eqlms_cccf_create_lowpass`](../../docs/core_catalog/bindings/audio.lm2#L24327):**

  ```lm2
  audio.dsp\liquid_dsp\eqlms_cccf_create_lowpass(input__n input__fc)
  ```

  **C implementation:** [eqlms.proto.c:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=en#line-129)

  Source: [liquid.h:1469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1469) · [LMX adapter: audio.lm2:24319](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24319) · [liquid.h:1597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1597) · [LMX adapter: audio.lm2:24319](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24319)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0a0cc9b8eedfc4de).

  <a id="reading-method-capi_0a0cc9b8eedfc4de"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\eqlms_cccf_create_rnyquist`](../../docs/core_catalog/bindings/audio.lm2#L15899)

  Create LMS EQ initialized with square-root Nyquist prototype filter as initial set of coefficients. This is useful for applications where the baseline matched filter is a good starting point, but where equalization is needed to properly remove inter-symbol interference. The filter length is \(2 k m + 1\)

  **Call shape [`eqlms_cccf_create_rnyquist`](../../docs/core_catalog/bindings/audio.lm2#L15899):**

  ```lm2
  audio.dsp\liquid_dsp\eqlms_cccf_create_rnyquist(input__type input__k input__m input__beta input__dt)
  ```

  **C implementation:** [eqlms.proto.c:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=en#line-94)

  Source: [liquid.h:1452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1452) · [LMX adapter: audio.lm2:15885](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15885) · [liquid.h:1597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1597) · [LMX adapter: audio.lm2:15885](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15885)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_446924f22dd7eff6).

  <a id="reading-method-capi_446924f22dd7eff6"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\eqlms_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6466)

  Destroy equalizer object, freeing all internal memory

  **Call shape [`eqlms_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6466):**

  ```lm2
  audio.dsp\liquid_dsp\eqlms_cccf_destroy(input__q)
  ```

  **C implementation:** [eqlms.proto.c:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=en#line-208)

  Source: [liquid.h:1486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1486) · [LMX adapter: audio.lm2:6460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6460) · [liquid.h:1597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1597) · [LMX adapter: audio.lm2:6460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6460)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_67eef4e5d11b92e2).

  <a id="reading-method-capi_67eef4e5d11b92e2"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\eqlms_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L11466)

  Execute internal dot product and return result

  **Call shape [`eqlms_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L11466):**

  ```lm2
  audio.dsp\liquid_dsp\eqlms_cccf_execute(input__q input__y)
  ```

  **C implementation:** [eqlms.proto.c:329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=en#line-329)

  Source: [liquid.h:1538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1538) · [LMX adapter: audio.lm2:11458](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11458) · [liquid.h:1597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1597) · [LMX adapter: audio.lm2:11458](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11458)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_354649e3639e1986).

  <a id="reading-method-capi_354649e3639e1986"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\eqlms_cccf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L11548)

  Execute equalizer with block of samples using constant modulus algorithm, operating on a decimation rate of _k samples.

  **Call shape [`eqlms_cccf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L11548):**

  ```lm2
  audio.dsp\liquid_dsp\eqlms_cccf_execute_block(input__q input__k input__x input__n input__y)
  ```

  **C implementation:** [eqlms.proto.c:378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=en#line-378)

  Source: [liquid.h:1554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1554) · [LMX adapter: audio.lm2:11533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11533) · [liquid.h:1597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1597) · [LMX adapter: audio.lm2:11533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11533)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_329803bbd68752d9).

  <a id="reading-method-capi_329803bbd68752d9"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\eqlms_cccf_get_bw`](../../docs/core_catalog/bindings/audio.lm2#L6456)

  Get equalizer learning rate

  **Call shape [`eqlms_cccf_get_bw`](../../docs/core_catalog/bindings/audio.lm2#L6456):**

  ```lm2
  audio.dsp\liquid_dsp\eqlms_cccf_get_bw(input__q)
  ```

  **C implementation:** [eqlms.proto.c:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=en#line-246)

  Source: [liquid.h:1495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1495) · [LMX adapter: audio.lm2:6450](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6450) · [liquid.h:1597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1597) · [LMX adapter: audio.lm2:6450](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6450)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0f881cd246a0e0f2).

  <a id="reading-method-capi_0f881cd246a0e0f2"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\eqlms_cccf_get_coefficients`](../../docs/core_catalog/bindings/audio.lm2#L6488)

  Get pointer to coefficients array

  **Call shape [`eqlms_cccf_get_coefficients`](../../docs/core_catalog/bindings/audio.lm2#L6488):**

  ```lm2
  audio.dsp\liquid_dsp\eqlms_cccf_get_coefficients(input__q)
  ```

  **C implementation:** [eqlms.proto.c:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=en#line-271)

  Source: [liquid.h:1507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1507) · [LMX adapter: audio.lm2:6482](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6482) · [liquid.h:1597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1597) · [LMX adapter: audio.lm2:6482](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6482)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_930b6202c7dee0f7).

  <a id="reading-method-capi_930b6202c7dee0f7"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\eqlms_cccf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L6498)

  Get length of equalizer object (number of internal coefficients)

  **Call shape [`eqlms_cccf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L6498):**

  ```lm2
  audio.dsp\liquid_dsp\eqlms_cccf_get_length(input__q)
  ```

  <a id="worked-capi_c1e46b98bf73d443"></a>
  **LMX example · `eqlms_cccf_get_length`**

  Compare the result of `eqlms_cccf_get_length` with a threshold of 16, including the boundary.

  ```lm2
  measured :uint audio.dsp\liquid_dsp\eqlms_cccf_get_length(_q)
  atLeast16 :int (measured >= 16)
  ```

  The test is false for 15 and true for 16. The measured value remains available.

  **C implementation:** [eqlms.proto.c:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=en#line-265)

  Source: [liquid.h:1504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1504) · [LMX adapter: audio.lm2:6492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6492) · [liquid.h:1597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1597) · [LMX adapter: audio.lm2:6492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6492)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c1e46b98bf73d443).

  <a id="reading-method-capi_c1e46b98bf73d443"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\eqlms_cccf_get_weights`](../../docs/core_catalog/bindings/audio.lm2#L11454)

  **Call shape [`eqlms_cccf_get_weights`](../../docs/core_catalog/bindings/audio.lm2#L11454):**

  ```lm2
  audio.dsp\liquid_dsp\eqlms_cccf_get_weights(input__q input__w)
  ```

  **C implementation:** [eqlms.proto.c:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=en#line-277)

  Source: [liquid.h:1597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1597) · [LMX adapter: audio.lm2:11448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11448)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6f3f917aeca4bf47).

  <a id="reading-method-capi_6f3f917aeca4bf47"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\eqlms_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L6472)

  Print equalizer internal state

  **Call shape [`eqlms_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L6472):**

  ```lm2
  audio.dsp\liquid_dsp\eqlms_cccf_print(input__q)
  ```

  **C implementation:** [eqlms.proto.c:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=en#line-239)

  Source: [liquid.h:1492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1492) · [LMX adapter: audio.lm2:6460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6460) · [liquid.h:1597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1597) · [LMX adapter: audio.lm2:6460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6460)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a1d5268cb586b7d9).

  <a id="reading-method-capi_a1d5268cb586b7d9"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\eqlms_cccf_push`](../../docs/core_catalog/bindings/audio.lm2#L11417)

  Push sample into equalizer internal buffer

  **Call shape [`eqlms_cccf_push`](../../docs/core_catalog/bindings/audio.lm2#L11417):**

  ```lm2
  audio.dsp\liquid_dsp\eqlms_cccf_push(input__q input__x)
  ```

  **C implementation:** [eqlms.proto.c:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=en#line-298)

  Source: [liquid.h:1524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1524) · [LMX adapter: audio.lm2:11409](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11409) · [liquid.h:1597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1597) · [LMX adapter: audio.lm2:11409](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11409)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d03aeb2c66f997d1).

  <a id="reading-method-capi_d03aeb2c66f997d1"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\eqlms_cccf_push_block`](../../docs/core_catalog/bindings/audio.lm2#L11528)

  Push block of samples into internal buffer of equalizer object

  **Call shape [`eqlms_cccf_push_block`](../../docs/core_catalog/bindings/audio.lm2#L11528):**

  ```lm2
  audio.dsp\liquid_dsp\eqlms_cccf_push_block(input__q input__x input__n)
  ```

  **C implementation:** [eqlms.proto.c:316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=en#line-316)

  Source: [liquid.h:1530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1530) · [LMX adapter: audio.lm2:11518](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11518) · [liquid.h:1597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1597) · [LMX adapter: audio.lm2:11518](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11518)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2d87f7a6e204841d).

  <a id="reading-method-capi_2d87f7a6e204841d"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\eqlms_cccf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L11514)

  Recreate LMS EQ initialized with external coefficients

  **Call shape [`eqlms_cccf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L11514):**

  ```lm2
  audio.dsp\liquid_dsp\eqlms_cccf_recreate(input__q input__h input__n)
  ```

  **C implementation:** [eqlms.proto.c:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=en#line-156)

  Source: [liquid.h:1475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1475) · [LMX adapter: audio.lm2:11504](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11504) · [liquid.h:1597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1597) · [LMX adapter: audio.lm2:11504](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11504)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3b43b63c26da5800).

  <a id="reading-method-capi_3b43b63c26da5800"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\eqlms_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L6478)

  Reset equalizer object, clearing internal state

  **Call shape [`eqlms_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L6478):**

  ```lm2
  audio.dsp\liquid_dsp\eqlms_cccf_reset(input__q)
  ```

  **C implementation:** [eqlms.proto.c:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=en#line-221)

  Source: [liquid.h:1489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1489) · [LMX adapter: audio.lm2:6460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6460) · [liquid.h:1597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1597) · [LMX adapter: audio.lm2:6460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6460)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_77c7a5860807d1a4).

  <a id="reading-method-capi_77c7a5860807d1a4"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\eqlms_cccf_set_bw`](../../docs/core_catalog/bindings/audio.lm2#L11392)

  Set equalizer learning rate

  **Call shape [`eqlms_cccf_set_bw`](../../docs/core_catalog/bindings/audio.lm2#L11392):**

  ```lm2
  audio.dsp\liquid_dsp\eqlms_cccf_set_bw(input__q input__lambda)
  ```

  **C implementation:** [eqlms.proto.c:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=en#line-254)

  Source: [liquid.h:1498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1498) · [LMX adapter: audio.lm2:11384](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11384) · [liquid.h:1597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1597) · [LMX adapter: audio.lm2:11384](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11384)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6af1d4706904b293).

  <a id="reading-method-capi_6af1d4706904b293"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\eqlms_cccf_step`](../../docs/core_catalog/bindings/audio.lm2#L11431)

  Step through one cycle of equalizer training

  **Call shape [`eqlms_cccf_step`](../../docs/core_catalog/bindings/audio.lm2#L11431):**

  ```lm2
  audio.dsp\liquid_dsp\eqlms_cccf_step(input__q input__d input__d_hat)
  ```

  **C implementation:** [eqlms.proto.c:413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=en#line-413)

  Source: [liquid.h:1568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1568) · [LMX adapter: audio.lm2:11422](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11422) · [liquid.h:1597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1597) · [LMX adapter: audio.lm2:11422](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11422)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5812188efaac50a7).

  <a id="reading-method-capi_5812188efaac50a7"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\eqlms_cccf_step_blind`](../../docs/core_catalog/bindings/audio.lm2#L11405)

  Step through one cycle of equalizer training (blind)

  **Call shape [`eqlms_cccf_step_blind`](../../docs/core_catalog/bindings/audio.lm2#L11405):**

  ```lm2
  audio.dsp\liquid_dsp\eqlms_cccf_step_blind(input__q input__d_hat)
  ```

  **C implementation:** [eqlms.proto.c:465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=en#line-465)

  Source: [liquid.h:1576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1576) · [LMX adapter: audio.lm2:11397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11397) · [liquid.h:1597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1597) · [LMX adapter: audio.lm2:11397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11397)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6360e11dcfa32f32).

  <a id="reading-method-capi_6360e11dcfa32f32"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\eqlms_cccf_train`](../../docs/core_catalog/bindings/audio.lm2#L11483)

  **Call shape [`eqlms_cccf_train`](../../docs/core_catalog/bindings/audio.lm2#L11483):**

  ```lm2
  audio.dsp\liquid_dsp\eqlms_cccf_train(input__q input__w input__x input__d input__n)
  ```

  **C implementation:** [eqlms.proto.c:483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=en#line-483)

  Source: [liquid.h:1597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1597) · [LMX adapter: audio.lm2:11471](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11471)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4c216a6f231ffbca).

  <a id="reading-method-capi_4c216a6f231ffbca"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\eqlms_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L6509)

  Copy object including all internal objects and state

  **Call shape [`eqlms_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L6509):**

  ```lm2
  audio.dsp\liquid_dsp\eqlms_rrrf_copy(input__q)
  ```

  **C implementation:** [eqlms.proto.c:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=en#line-182)

  Source: [liquid.h:1483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1483) · [LMX adapter: audio.lm2:6503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6503) · [liquid.h:1596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1596) · [LMX adapter: audio.lm2:6503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6503)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c03dc2640d69bed6).

  <a id="reading-method-capi_c03dc2640d69bed6"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\eqlms_rrrf_copy_coefficients`](../../docs/core_catalog/bindings/audio.lm2#L11612)

  Copy internal coefficients to external buffer

  **Call shape [`eqlms_rrrf_copy_coefficients`](../../docs/core_catalog/bindings/audio.lm2#L11612):**

  ```lm2
  audio.dsp\liquid_dsp\eqlms_rrrf_copy_coefficients(input__q input__w)
  ```

  **C implementation:** [eqlms.proto.c:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=en#line-286)

  Source: [liquid.h:1510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1510) · [LMX adapter: audio.lm2:11604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11604) · [liquid.h:1596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1596) · [LMX adapter: audio.lm2:11604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11604)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9cec3770a5b8dd71).

  <a id="reading-method-capi_9cec3770a5b8dd71"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\eqlms_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L19284)

  Create LMS EQ initialized with external coefficients

  **Call shape [`eqlms_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L19284):**

  ```lm2
  audio.dsp\liquid_dsp\eqlms_rrrf_create(input__h input__n)
  ```

  **C implementation:** [eqlms.proto.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=en#line-54)

  Source: [liquid.h:1446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1446) · [LMX adapter: audio.lm2:19276](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19276) · [liquid.h:1596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1596) · [LMX adapter: audio.lm2:19276](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19276)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d3769134ed93f92a).

  <a id="reading-method-capi_d3769134ed93f92a"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\eqlms_rrrf_create_lowpass`](../../docs/core_catalog/bindings/audio.lm2#L24339)

  Create LMS EQ initialized with low-pass filter

  **Call shape [`eqlms_rrrf_create_lowpass`](../../docs/core_catalog/bindings/audio.lm2#L24339):**

  ```lm2
  audio.dsp\liquid_dsp\eqlms_rrrf_create_lowpass(input__n input__fc)
  ```

  **C implementation:** [eqlms.proto.c:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=en#line-129)

  Source: [liquid.h:1469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1469) · [LMX adapter: audio.lm2:24331](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24331) · [liquid.h:1596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1596) · [LMX adapter: audio.lm2:24331](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24331)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_69d1b5ba8590a818).

  <a id="reading-method-capi_69d1b5ba8590a818"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\eqlms_rrrf_create_rnyquist`](../../docs/core_catalog/bindings/audio.lm2#L15917)

  Create LMS EQ initialized with square-root Nyquist prototype filter as initial set of coefficients. This is useful for applications where the baseline matched filter is a good starting point, but where equalization is needed to properly remove inter-symbol interference. The filter length is \(2 k m + 1\)

  **Call shape [`eqlms_rrrf_create_rnyquist`](../../docs/core_catalog/bindings/audio.lm2#L15917):**

  ```lm2
  audio.dsp\liquid_dsp\eqlms_rrrf_create_rnyquist(input__type input__k input__m input__beta input__dt)
  ```

  **C implementation:** [eqlms.proto.c:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=en#line-94)

  Source: [liquid.h:1452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1452) · [LMX adapter: audio.lm2:15903](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15903) · [liquid.h:1596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1596) · [LMX adapter: audio.lm2:15903](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15903)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_df082cb0be0c3097).

  <a id="reading-method-capi_df082cb0be0c3097"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\eqlms_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6539)

  Destroy equalizer object, freeing all internal memory

  **Call shape [`eqlms_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6539):**

  ```lm2
  audio.dsp\liquid_dsp\eqlms_rrrf_destroy(input__q)
  ```

  **C implementation:** [eqlms.proto.c:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=en#line-208)

  Source: [liquid.h:1486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1486) · [LMX adapter: audio.lm2:6533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6533) · [liquid.h:1596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1596) · [LMX adapter: audio.lm2:6533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6533)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_fa6f89b69cd0bc7d).

  <a id="reading-method-capi_fa6f89b69cd0bc7d"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\eqlms_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L11634)

  Execute internal dot product and return result

  **Call shape [`eqlms_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L11634):**

  ```lm2
  audio.dsp\liquid_dsp\eqlms_rrrf_execute(input__q input__y)
  ```

  **C implementation:** [eqlms.proto.c:329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=en#line-329)

  Source: [liquid.h:1538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1538) · [LMX adapter: audio.lm2:11626](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11626) · [liquid.h:1596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1596) · [LMX adapter: audio.lm2:11626](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11626)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_74edfabcb0a4e956).

  <a id="reading-method-capi_74edfabcb0a4e956"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\eqlms_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L11715)

  Execute equalizer with block of samples using constant modulus algorithm, operating on a decimation rate of _k samples.

  **Call shape [`eqlms_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L11715):**

  ```lm2
  audio.dsp\liquid_dsp\eqlms_rrrf_execute_block(input__q input__k input__x input__n input__y)
  ```

  **C implementation:** [eqlms.proto.c:378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=en#line-378)

  Source: [liquid.h:1554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1554) · [LMX adapter: audio.lm2:11700](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11700) · [liquid.h:1596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1596) · [LMX adapter: audio.lm2:11700](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11700)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b09e44743da408f5).

  <a id="reading-method-capi_b09e44743da408f5"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\eqlms_rrrf_get_bw`](../../docs/core_catalog/bindings/audio.lm2#L6529)

  Get equalizer learning rate

  **Call shape [`eqlms_rrrf_get_bw`](../../docs/core_catalog/bindings/audio.lm2#L6529):**

  ```lm2
  audio.dsp\liquid_dsp\eqlms_rrrf_get_bw(input__q)
  ```

  **C implementation:** [eqlms.proto.c:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=en#line-246)

  Source: [liquid.h:1495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1495) · [LMX adapter: audio.lm2:6523](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6523) · [liquid.h:1596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1596) · [LMX adapter: audio.lm2:6523](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6523)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_8041ed3ec34992ba).

  <a id="reading-method-capi_8041ed3ec34992ba"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\eqlms_rrrf_get_coefficients`](../../docs/core_catalog/bindings/audio.lm2#L6519)

  Get pointer to coefficients array

  **Call shape [`eqlms_rrrf_get_coefficients`](../../docs/core_catalog/bindings/audio.lm2#L6519):**

  ```lm2
  audio.dsp\liquid_dsp\eqlms_rrrf_get_coefficients(input__q)
  ```

  **C implementation:** [eqlms.proto.c:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=en#line-271)

  Source: [liquid.h:1507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1507) · [LMX adapter: audio.lm2:6513](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6513) · [liquid.h:1596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1596) · [LMX adapter: audio.lm2:6513](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6513)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6b5de5d815aa3271).

  <a id="reading-method-capi_6b5de5d815aa3271"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\eqlms_rrrf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L6561)

  Get length of equalizer object (number of internal coefficients)

  **Call shape [`eqlms_rrrf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L6561):**

  ```lm2
  audio.dsp\liquid_dsp\eqlms_rrrf_get_length(input__q)
  ```

  **C implementation:** [eqlms.proto.c:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=en#line-265)

  Source: [liquid.h:1504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1504) · [LMX adapter: audio.lm2:6555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6555) · [liquid.h:1596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1596) · [LMX adapter: audio.lm2:6555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6555)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_75126d338d4b41fa).

  <a id="reading-method-capi_75126d338d4b41fa"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\eqlms_rrrf_get_weights`](../../docs/core_catalog/bindings/audio.lm2#L11622)

  **Call shape [`eqlms_rrrf_get_weights`](../../docs/core_catalog/bindings/audio.lm2#L11622):**

  ```lm2
  audio.dsp\liquid_dsp\eqlms_rrrf_get_weights(input__q input__w)
  ```

  **C implementation:** [eqlms.proto.c:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=en#line-277)

  Source: [liquid.h:1596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1596) · [LMX adapter: audio.lm2:11616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11616)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_286fd150f8045d4d).

  <a id="reading-method-capi_286fd150f8045d4d"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\eqlms_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L6545)

  Print equalizer internal state

  **Call shape [`eqlms_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L6545):**

  ```lm2
  audio.dsp\liquid_dsp\eqlms_rrrf_print(input__q)
  ```

  **C implementation:** [eqlms.proto.c:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=en#line-239)

  Source: [liquid.h:1492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1492) · [LMX adapter: audio.lm2:6533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6533) · [liquid.h:1596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1596) · [LMX adapter: audio.lm2:6533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6533)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_480cc310dade619c).

  <a id="reading-method-capi_480cc310dade619c"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\eqlms_rrrf_push`](../../docs/core_catalog/bindings/audio.lm2#L11585)

  Push sample into equalizer internal buffer

  **Call shape [`eqlms_rrrf_push`](../../docs/core_catalog/bindings/audio.lm2#L11585):**

  ```lm2
  audio.dsp\liquid_dsp\eqlms_rrrf_push(input__q input__x)
  ```

  **C implementation:** [eqlms.proto.c:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=en#line-298)

  Source: [liquid.h:1524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1524) · [LMX adapter: audio.lm2:11577](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11577) · [liquid.h:1596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1596) · [LMX adapter: audio.lm2:11577](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11577)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3327822c2d21bb02).

  <a id="reading-method-capi_3327822c2d21bb02"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\eqlms_rrrf_push_block`](../../docs/core_catalog/bindings/audio.lm2#L11695)

  Push block of samples into internal buffer of equalizer object

  **Call shape [`eqlms_rrrf_push_block`](../../docs/core_catalog/bindings/audio.lm2#L11695):**

  ```lm2
  audio.dsp\liquid_dsp\eqlms_rrrf_push_block(input__q input__x input__n)
  ```

  **C implementation:** [eqlms.proto.c:316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=en#line-316)

  Source: [liquid.h:1530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1530) · [LMX adapter: audio.lm2:11685](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11685) · [liquid.h:1596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1596) · [LMX adapter: audio.lm2:11685](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11685)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_617002db2bdc5626).

  <a id="reading-method-capi_617002db2bdc5626"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\eqlms_rrrf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L11681)

  Recreate LMS EQ initialized with external coefficients

  **Call shape [`eqlms_rrrf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L11681):**

  ```lm2
  audio.dsp\liquid_dsp\eqlms_rrrf_recreate(input__q input__h input__n)
  ```

  **C implementation:** [eqlms.proto.c:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=en#line-156)

  Source: [liquid.h:1475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1475) · [LMX adapter: audio.lm2:11671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11671) · [liquid.h:1596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1596) · [LMX adapter: audio.lm2:11671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11671)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_74d2e8e8b252d728).

  <a id="reading-method-capi_74d2e8e8b252d728"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\eqlms_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L6551)

  Reset equalizer object, clearing internal state

  **Call shape [`eqlms_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L6551):**

  ```lm2
  audio.dsp\liquid_dsp\eqlms_rrrf_reset(input__q)
  ```

  **C implementation:** [eqlms.proto.c:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=en#line-221)

  Source: [liquid.h:1489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1489) · [LMX adapter: audio.lm2:6533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6533) · [liquid.h:1596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1596) · [LMX adapter: audio.lm2:6533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6533)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_71897b3e9ab1273a).

  <a id="reading-method-capi_71897b3e9ab1273a"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\eqlms_rrrf_set_bw`](../../docs/core_catalog/bindings/audio.lm2#L11573)

  Set equalizer learning rate

  **Call shape [`eqlms_rrrf_set_bw`](../../docs/core_catalog/bindings/audio.lm2#L11573):**

  ```lm2
  audio.dsp\liquid_dsp\eqlms_rrrf_set_bw(input__q input__lambda)
  ```

  **C implementation:** [eqlms.proto.c:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=en#line-254)

  Source: [liquid.h:1498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1498) · [LMX adapter: audio.lm2:11565](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11565) · [liquid.h:1596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1596) · [LMX adapter: audio.lm2:11565](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11565)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_cc18cd10ffe93fd2).

  <a id="reading-method-capi_cc18cd10ffe93fd2"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\eqlms_rrrf_step`](../../docs/core_catalog/bindings/audio.lm2#L11599)

  Step through one cycle of equalizer training

  **Call shape [`eqlms_rrrf_step`](../../docs/core_catalog/bindings/audio.lm2#L11599):**

  ```lm2
  audio.dsp\liquid_dsp\eqlms_rrrf_step(input__q input__d input__d_hat)
  ```

  **C implementation:** [eqlms.proto.c:413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=en#line-413)

  Source: [liquid.h:1568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1568) · [LMX adapter: audio.lm2:11590](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11590) · [liquid.h:1596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1596) · [LMX adapter: audio.lm2:11590](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11590)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a612cfd58c118f03).

  <a id="reading-method-capi_a612cfd58c118f03"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\eqlms_rrrf_step_blind`](../../docs/core_catalog/bindings/audio.lm2#L11561)

  Step through one cycle of equalizer training (blind)

  **Call shape [`eqlms_rrrf_step_blind`](../../docs/core_catalog/bindings/audio.lm2#L11561):**

  ```lm2
  audio.dsp\liquid_dsp\eqlms_rrrf_step_blind(input__q input__d_hat)
  ```

  **C implementation:** [eqlms.proto.c:465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=en#line-465)

  Source: [liquid.h:1576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1576) · [LMX adapter: audio.lm2:11553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11553) · [liquid.h:1596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1596) · [LMX adapter: audio.lm2:11553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11553)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6ad8e416c7e02b1d).

  <a id="reading-method-capi_6ad8e416c7e02b1d"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\eqlms_rrrf_train`](../../docs/core_catalog/bindings/audio.lm2#L11650)

  **Call shape [`eqlms_rrrf_train`](../../docs/core_catalog/bindings/audio.lm2#L11650):**

  ```lm2
  audio.dsp\liquid_dsp\eqlms_rrrf_train(input__q input__w input__x input__d input__n)
  ```

  **C implementation:** [eqlms.proto.c:483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=en#line-483)

  Source: [liquid.h:1596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1596) · [LMX adapter: audio.lm2:11639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11639)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_42602e0e9b0b52a4).

  <a id="reading-method-capi_42602e0e9b0b52a4"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\eqrls_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L6572)

  Copy object including all internal objects and state

  **Call shape [`eqrls_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L6572):**

  ```lm2
  audio.dsp\liquid_dsp\eqrls_cccf_copy(input__q)
  ```

  **C implementation:** [eqrls.proto.c:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqrls.proto.c&lang=en#line-131)

  Source: [liquid.h:1626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1626) · [LMX adapter: audio.lm2:6566](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6566) · [liquid.h:1682](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1682) · [LMX adapter: audio.lm2:6566](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6566)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4971111ccb24fdbe).

  <a id="reading-method-capi_4971111ccb24fdbe"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\eqrls_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L20999)

  Create RLS EQ initialized with external coefficients

  **Call shape [`eqrls_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L20999):**

  ```lm2
  audio.dsp\liquid_dsp\eqrls_cccf_create(input__h input__n)
  ```

  **C implementation:** [eqrls.proto.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqrls.proto.c&lang=en#line-55)

  Source: [liquid.h:1612](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1612) · [LMX adapter: audio.lm2:20991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20991) · [liquid.h:1682](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1682) · [LMX adapter: audio.lm2:20991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20991)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d65e0f1cd1b88713).

  <a id="reading-method-capi_d65e0f1cd1b88713"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\eqrls_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6592)

  Destroy equalizer object, freeing all internal memory

  **Call shape [`eqrls_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6592):**

  ```lm2
  audio.dsp\liquid_dsp\eqrls_cccf_destroy(input__q)
  ```

  **C implementation:** [eqrls.proto.c:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqrls.proto.c&lang=en#line-160)

  Source: [liquid.h:1629](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1629) · [LMX adapter: audio.lm2:6586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6586) · [liquid.h:1682](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1682) · [LMX adapter: audio.lm2:6586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6586)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_dd000d87a6ee27ab).

  <a id="reading-method-capi_dd000d87a6ee27ab"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\eqrls_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L11780)

  Execute internal dot product and return result

  **Call shape [`eqrls_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L11780):**

  ```lm2
  audio.dsp\liquid_dsp\eqrls_cccf_execute(input__q input__y)
  ```

  **C implementation:** [eqrls.proto.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqrls.proto.c&lang=en#line-247)

  Source: [liquid.h:1652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1652) · [LMX adapter: audio.lm2:11772](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11772) · [liquid.h:1682](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1682) · [LMX adapter: audio.lm2:11772](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11772)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c1d804eec48d383c).

  <a id="reading-method-capi_c1d804eec48d383c"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\eqrls_cccf_get_bw`](../../docs/core_catalog/bindings/audio.lm2#L6582)

  Get equalizer learning rate

  **Call shape [`eqrls_cccf_get_bw`](../../docs/core_catalog/bindings/audio.lm2#L6582):**

  ```lm2
  audio.dsp\liquid_dsp\eqrls_cccf_get_bw(input__q)
  ```

  **C implementation:** [eqrls.proto.c:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqrls.proto.c&lang=en#line-214)

  Source: [liquid.h:1638](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1638) · [LMX adapter: audio.lm2:6576](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6576) · [liquid.h:1682](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1682) · [LMX adapter: audio.lm2:6576](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6576)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_961147c0dda5f33a).

  <a id="reading-method-capi_961147c0dda5f33a"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\eqrls_cccf_get_weights`](../../docs/core_catalog/bindings/audio.lm2#L11768)

  Get equalizer's internal coefficients

  **Call shape [`eqrls_cccf_get_weights`](../../docs/core_catalog/bindings/audio.lm2#L11768):**

  ```lm2
  audio.dsp\liquid_dsp\eqrls_cccf_get_weights(input__q input__w)
  ```

  **C implementation:** [eqrls.proto.c:329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqrls.proto.c&lang=en#line-329)

  Source: [liquid.h:1663](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1663) · [LMX adapter: audio.lm2:11760](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11760) · [liquid.h:1682](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1682) · [LMX adapter: audio.lm2:11760](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11760)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_80be9f5459eb94b4).

  <a id="reading-method-capi_80be9f5459eb94b4"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\eqrls_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L6598)

  Print equalizer internal state

  **Call shape [`eqrls_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L6598):**

  ```lm2
  audio.dsp\liquid_dsp\eqrls_cccf_print(input__q)
  ```

  **C implementation:** [eqrls.proto.c:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqrls.proto.c&lang=en#line-183)

  Source: [liquid.h:1635](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1635) · [LMX adapter: audio.lm2:6586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6586) · [liquid.h:1682](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1682) · [LMX adapter: audio.lm2:6586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6586)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b0f5f58ae4cb5c62).

  <a id="reading-method-capi_b0f5f58ae4cb5c62"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\eqrls_cccf_push`](../../docs/core_catalog/bindings/audio.lm2#L11741)

  Push sample into equalizer internal buffer

  **Call shape [`eqrls_cccf_push`](../../docs/core_catalog/bindings/audio.lm2#L11741):**

  ```lm2
  audio.dsp\liquid_dsp\eqrls_cccf_push(input__q input__x)
  ```

  **C implementation:** [eqrls.proto.c:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqrls.proto.c&lang=en#line-236)

  Source: [liquid.h:1647](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1647) · [LMX adapter: audio.lm2:11733](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11733) · [liquid.h:1682](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1682) · [LMX adapter: audio.lm2:11733](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11733)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_cc7f6956362af21a).

  <a id="reading-method-capi_cc7f6956362af21a"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\eqrls_cccf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L11812)

  Re-create EQ initialized with external coefficients

  **Call shape [`eqrls_cccf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L11812):**

  ```lm2
  audio.dsp\liquid_dsp\eqrls_cccf_recreate(input__q input__h input__n)
  ```

  **C implementation:** [eqrls.proto.c:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqrls.proto.c&lang=en#line-105)

  Source: [liquid.h:1618](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1618) · [LMX adapter: audio.lm2:11802](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11802) · [liquid.h:1682](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1682) · [LMX adapter: audio.lm2:11802](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11802)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6d3ed6fd1fe018b1).

  <a id="reading-method-capi_6d3ed6fd1fe018b1"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\eqrls_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L6604)

  Reset equalizer object, clearing internal state

  **Call shape [`eqrls_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L6604):**

  ```lm2
  audio.dsp\liquid_dsp\eqrls_cccf_reset(input__q)
  ```

  **C implementation:** [eqrls.proto.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqrls.proto.c&lang=en#line-191)

  Source: [liquid.h:1632](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1632) · [LMX adapter: audio.lm2:6586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6586) · [liquid.h:1682](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1682) · [LMX adapter: audio.lm2:6586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6586)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f8a2b22703ea8824).

  <a id="reading-method-capi_f8a2b22703ea8824"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\eqrls_cccf_set_bw`](../../docs/core_catalog/bindings/audio.lm2#L11728)

  Set equalizer learning rate

  **Call shape [`eqrls_cccf_set_bw`](../../docs/core_catalog/bindings/audio.lm2#L11728):**

  ```lm2
  audio.dsp\liquid_dsp\eqrls_cccf_set_bw(input__q input__mu)
  ```

  **C implementation:** [eqrls.proto.c:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqrls.proto.c&lang=en#line-222)

  Source: [liquid.h:1641](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1641) · [LMX adapter: audio.lm2:11720](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11720) · [liquid.h:1682](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1682) · [LMX adapter: audio.lm2:11720](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11720)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_70f652686adc6da2).

  <a id="reading-method-capi_70f652686adc6da2"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\eqrls_cccf_step`](../../docs/core_catalog/bindings/audio.lm2#L11755)

  Step through one cycle of equalizer training

  **Call shape [`eqrls_cccf_step`](../../docs/core_catalog/bindings/audio.lm2#L11755):**

  ```lm2
  audio.dsp\liquid_dsp\eqrls_cccf_step(input__q input__d input__d_hat)
  ```

  **C implementation:** [eqrls.proto.c:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqrls.proto.c&lang=en#line-262)

  Source: [liquid.h:1657](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1657) · [LMX adapter: audio.lm2:11746](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11746) · [liquid.h:1682](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1682) · [LMX adapter: audio.lm2:11746](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11746)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_386f730c8809f923).

  <a id="reading-method-capi_386f730c8809f923"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\eqrls_cccf_train`](../../docs/core_catalog/bindings/audio.lm2#L11797)

  Train equalizer object on group of samples

  **Call shape [`eqrls_cccf_train`](../../docs/core_catalog/bindings/audio.lm2#L11797):**

  ```lm2
  audio.dsp\liquid_dsp\eqrls_cccf_train(input__q input__w input__x input__d input__n)
  ```

  **C implementation:** [eqrls.proto.c:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqrls.proto.c&lang=en#line-345)

  Source: [liquid.h:1669](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1669) · [LMX adapter: audio.lm2:11785](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11785) · [liquid.h:1682](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1682) · [LMX adapter: audio.lm2:11785](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11785)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_02e7313ab1671ab3).

  <a id="reading-method-capi_02e7313ab1671ab3"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\eqrls_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L6615)

  Copy object including all internal objects and state

  **Call shape [`eqrls_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L6615):**

  ```lm2
  audio.dsp\liquid_dsp\eqrls_rrrf_copy(input__q)
  ```

  **C implementation:** [eqrls.proto.c:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqrls.proto.c&lang=en#line-131)

  Source: [liquid.h:1626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1626) · [LMX adapter: audio.lm2:6609](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6609) · [liquid.h:1681](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1681) · [LMX adapter: audio.lm2:6609](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6609)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_19bb26f5cf77495c).

  <a id="reading-method-capi_19bb26f5cf77495c"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\eqrls_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L19296)

  Create RLS EQ initialized with external coefficients

  **Call shape [`eqrls_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L19296):**

  ```lm2
  audio.dsp\liquid_dsp\eqrls_rrrf_create(input__h input__n)
  ```

  **C implementation:** [eqrls.proto.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqrls.proto.c&lang=en#line-55)

  Source: [liquid.h:1612](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1612) · [LMX adapter: audio.lm2:19288](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19288) · [liquid.h:1681](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1681) · [LMX adapter: audio.lm2:19288](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19288)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_79415f0aa264534d).

  <a id="reading-method-capi_79415f0aa264534d"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\eqrls_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6635)

  Destroy equalizer object, freeing all internal memory

  **Call shape [`eqrls_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6635):**

  ```lm2
  audio.dsp\liquid_dsp\eqrls_rrrf_destroy(input__q)
  ```

  **C implementation:** [eqrls.proto.c:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqrls.proto.c&lang=en#line-160)

  Source: [liquid.h:1629](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1629) · [LMX adapter: audio.lm2:6629](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6629) · [liquid.h:1681](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1681) · [LMX adapter: audio.lm2:6629](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6629)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_819cce0f8e6d47ce).

  <a id="reading-method-capi_819cce0f8e6d47ce"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\eqrls_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L11876)

  Execute internal dot product and return result

  **Call shape [`eqrls_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L11876):**

  ```lm2
  audio.dsp\liquid_dsp\eqrls_rrrf_execute(input__q input__y)
  ```

  **C implementation:** [eqrls.proto.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqrls.proto.c&lang=en#line-247)

  Source: [liquid.h:1652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1652) · [LMX adapter: audio.lm2:11868](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11868) · [liquid.h:1681](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1681) · [LMX adapter: audio.lm2:11868](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11868)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a2ae5da8bc761748).

  <a id="reading-method-capi_a2ae5da8bc761748"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\eqrls_rrrf_get_bw`](../../docs/core_catalog/bindings/audio.lm2#L6625)

  Get equalizer learning rate

  **Call shape [`eqrls_rrrf_get_bw`](../../docs/core_catalog/bindings/audio.lm2#L6625):**

  ```lm2
  audio.dsp\liquid_dsp\eqrls_rrrf_get_bw(input__q)
  ```

  **C implementation:** [eqrls.proto.c:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqrls.proto.c&lang=en#line-214)

  Source: [liquid.h:1638](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1638) · [LMX adapter: audio.lm2:6619](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6619) · [liquid.h:1681](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1681) · [LMX adapter: audio.lm2:6619](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6619)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b61e517c2bec2be8).

  <a id="reading-method-capi_b61e517c2bec2be8"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\eqrls_rrrf_get_weights`](../../docs/core_catalog/bindings/audio.lm2#L11864)

  Get equalizer's internal coefficients

  **Call shape [`eqrls_rrrf_get_weights`](../../docs/core_catalog/bindings/audio.lm2#L11864):**

  ```lm2
  audio.dsp\liquid_dsp\eqrls_rrrf_get_weights(input__q input__w)
  ```

  **C implementation:** [eqrls.proto.c:329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqrls.proto.c&lang=en#line-329)

  Source: [liquid.h:1663](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1663) · [LMX adapter: audio.lm2:11856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11856) · [liquid.h:1681](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1681) · [LMX adapter: audio.lm2:11856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11856)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_995146e29544380d).

  <a id="reading-method-capi_995146e29544380d"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\eqrls_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L6641)

  Print equalizer internal state

  **Call shape [`eqrls_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L6641):**

  ```lm2
  audio.dsp\liquid_dsp\eqrls_rrrf_print(input__q)
  ```

  **C implementation:** [eqrls.proto.c:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqrls.proto.c&lang=en#line-183)

  Source: [liquid.h:1635](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1635) · [LMX adapter: audio.lm2:6629](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6629) · [liquid.h:1681](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1681) · [LMX adapter: audio.lm2:6629](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6629)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d00bac2af0818e21).

  <a id="reading-method-capi_d00bac2af0818e21"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\eqrls_rrrf_push`](../../docs/core_catalog/bindings/audio.lm2#L11837)

  Push sample into equalizer internal buffer

  **Call shape [`eqrls_rrrf_push`](../../docs/core_catalog/bindings/audio.lm2#L11837):**

  ```lm2
  audio.dsp\liquid_dsp\eqrls_rrrf_push(input__q input__x)
  ```

  **C implementation:** [eqrls.proto.c:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqrls.proto.c&lang=en#line-236)

  Source: [liquid.h:1647](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1647) · [LMX adapter: audio.lm2:11829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11829) · [liquid.h:1681](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1681) · [LMX adapter: audio.lm2:11829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11829)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_14e730e4d1c4020e).

  <a id="reading-method-capi_14e730e4d1c4020e"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\eqrls_rrrf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L11908)

  Re-create EQ initialized with external coefficients

  **Call shape [`eqrls_rrrf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L11908):**

  ```lm2
  audio.dsp\liquid_dsp\eqrls_rrrf_recreate(input__q input__h input__n)
  ```

  **C implementation:** [eqrls.proto.c:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqrls.proto.c&lang=en#line-105)

  Source: [liquid.h:1618](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1618) · [LMX adapter: audio.lm2:11898](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11898) · [liquid.h:1681](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1681) · [LMX adapter: audio.lm2:11898](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11898)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d7f769670288b0c8).

  <a id="reading-method-capi_d7f769670288b0c8"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\eqrls_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L6647)

  Reset equalizer object, clearing internal state

  **Call shape [`eqrls_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L6647):**

  ```lm2
  audio.dsp\liquid_dsp\eqrls_rrrf_reset(input__q)
  ```

  **C implementation:** [eqrls.proto.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqrls.proto.c&lang=en#line-191)

  Source: [liquid.h:1632](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1632) · [LMX adapter: audio.lm2:6629](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6629) · [liquid.h:1681](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1681) · [LMX adapter: audio.lm2:6629](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6629)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1d9a1d305a9da943).

  <a id="reading-method-capi_1d9a1d305a9da943"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\eqrls_rrrf_set_bw`](../../docs/core_catalog/bindings/audio.lm2#L11825)

  Set equalizer learning rate

  **Call shape [`eqrls_rrrf_set_bw`](../../docs/core_catalog/bindings/audio.lm2#L11825):**

  ```lm2
  audio.dsp\liquid_dsp\eqrls_rrrf_set_bw(input__q input__mu)
  ```

  **C implementation:** [eqrls.proto.c:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqrls.proto.c&lang=en#line-222)

  Source: [liquid.h:1641](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1641) · [LMX adapter: audio.lm2:11817](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11817) · [liquid.h:1681](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1681) · [LMX adapter: audio.lm2:11817](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11817)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_12b657db7cd2ea65).

  <a id="reading-method-capi_12b657db7cd2ea65"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\eqrls_rrrf_step`](../../docs/core_catalog/bindings/audio.lm2#L11851)

  Step through one cycle of equalizer training

  **Call shape [`eqrls_rrrf_step`](../../docs/core_catalog/bindings/audio.lm2#L11851):**

  ```lm2
  audio.dsp\liquid_dsp\eqrls_rrrf_step(input__q input__d input__d_hat)
  ```

  **C implementation:** [eqrls.proto.c:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqrls.proto.c&lang=en#line-262)

  Source: [liquid.h:1657](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1657) · [LMX adapter: audio.lm2:11842](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11842) · [liquid.h:1681](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1681) · [LMX adapter: audio.lm2:11842](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11842)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_42b9b7dbac6011e8).

  <a id="reading-method-capi_42b9b7dbac6011e8"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\eqrls_rrrf_train`](../../docs/core_catalog/bindings/audio.lm2#L11893)

  Train equalizer object on group of samples

  **Call shape [`eqrls_rrrf_train`](../../docs/core_catalog/bindings/audio.lm2#L11893):**

  ```lm2
  audio.dsp\liquid_dsp\eqrls_rrrf_train(input__q input__w input__x input__d input__n)
  ```

  **C implementation:** [eqrls.proto.c:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqrls.proto.c&lang=en#line-345)

  Source: [liquid.h:1669](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1669) · [LMX adapter: audio.lm2:11881](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11881) · [liquid.h:1681](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1681) · [LMX adapter: audio.lm2:11881](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11881)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f894de95f9f69f4d).

  <a id="reading-method-capi_f894de95f9f69f4d"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

<a id="family-dsp-pilot"></a>
### Pilot symbols

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_payload_len`, `_pilot_spacing` | Payload symbol count and pilot spacing. |
| `_payload`, `_frame` | Payload symbols and pilot-bearing frame; the generator inserts pilots, the synchronizer recovers payload symbols. |

- [`audio.dsp\qpilot_num_pilots`](../../docs/core_catalog/bindings/audio.lm2#L31183)

  pilot generator/synchronizer for packet burst recovery

  **Call shape [`qpilot_num_pilots`](../../docs/core_catalog/bindings/audio.lm2#L31183):**

  ```lm2
  audio.dsp\liquid_dsp\qpilot_num_pilots(input__payload_len input__pilot_spacing)
  ```

  <a id="worked-capi_a10607e0bdf2f85c"></a>
  **LMX example · `qpilot_num_pilots`**

  Add pilots at a spacing of 8 to a 64-symbol payload.

  ```lm2
  uint:
      payload := 64
      spacing := 8
      pilots := audio.dsp\liquid_dsp\qpilot_num_pilots(payload spacing)
      total := payload + pilots
  ```

  The full frame includes both payload and pilot symbols.

  <details>
  <summary>Details from the library documentation</summary>

  get number of pilots in frame

  get number of pilots in frame

  </details>

  **C implementation:** [qpilotgen.c:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpilotgen.c&lang=en#line-34)

  Source: [qpilotgen.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpilotgen.c&lang=en#line-33) · [liquid.h:5955](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5955) · [LMX adapter: audio.lm2:31167](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31167)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a10607e0bdf2f85c).

  <a id="reading-method-capi_a10607e0bdf2f85c"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\qpilotgen_copy`](../../docs/core_catalog/bindings/audio.lm2#L28237)

  Copy object including all internal objects and state

  **Call shape [`qpilotgen_copy`](../../docs/core_catalog/bindings/audio.lm2#L28237):**

  ```lm2
  audio.dsp\liquid_dsp\qpilotgen_copy(input__q)
  ```

  **C implementation:** [qpilotgen.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpilotgen.c&lang=en#line-121)

  Source: [qpilotgen.c:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpilotgen.c&lang=en#line-120) · [liquid.h:5981](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5981) · [LMX adapter: audio.lm2:28231](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28231)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9fefb8f68bcdf842).

  <a id="reading-method-capi_9fefb8f68bcdf842"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\qpilotgen_create`](../../docs/core_catalog/bindings/audio.lm2#L31195)

  Create packet encoder object

  **Call shape [`qpilotgen_create`](../../docs/core_catalog/bindings/audio.lm2#L31195):**

  ```lm2
  audio.dsp\liquid_dsp\qpilotgen_create(input__payload_len input__pilot_spacing)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  create packet encoder

  </details>

  **C implementation:** [qpilotgen.c:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpilotgen.c&lang=en#line-60)

  Source: [qpilotgen.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpilotgen.c&lang=en#line-59) · [liquid.h:5972](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5972) · [LMX adapter: audio.lm2:31187](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31187)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_14ca1b0a873ea700).

  <a id="reading-method-capi_14ca1b0a873ea700"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\qpilotgen_destroy`](../../docs/core_catalog/bindings/audio.lm2#L28247)

  Destroy object, freeing all internal memory

  **Call shape [`qpilotgen_destroy`](../../docs/core_catalog/bindings/audio.lm2#L28247):**

  ```lm2
  audio.dsp\liquid_dsp\qpilotgen_destroy(input__q)
  ```

  **C implementation:** [qpilotgen.c:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpilotgen.c&lang=en#line-131)

  Source: [liquid.h:5984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5984) · [LMX adapter: audio.lm2:28241](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28241) · [liquid.h:5985](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5985) · [LMX adapter: audio.lm2:28241](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28241)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3864201695c2b91c).

  <a id="reading-method-capi_3864201695c2b91c"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\qpilotgen_execute`](../../docs/core_catalog/bindings/audio.lm2#L18149)

  Insert pilot symbols on input sequence

  **Call shape [`qpilotgen_execute`](../../docs/core_catalog/bindings/audio.lm2#L18149):**

  ```lm2
  audio.dsp\liquid_dsp\qpilotgen_execute(input__q input__payload input__frame)
  ```

  **C implementation:** [qpilotgen.c:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpilotgen.c&lang=en#line-159)

  Source: [liquid.h:5996](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5996) · [LMX adapter: audio.lm2:18140](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-18140) · [liquid.h:6000](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6000) · [LMX adapter: audio.lm2:18140](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-18140)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_26b5a663d8de8961).

  <a id="reading-method-capi_26b5a663d8de8961"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\qpilotgen_print`](../../docs/core_catalog/bindings/audio.lm2#L28253)

  Print packet generator to stdout

  **Call shape [`qpilotgen_print`](../../docs/core_catalog/bindings/audio.lm2#L28253):**

  ```lm2
  audio.dsp\liquid_dsp\qpilotgen_print(input__q)
  ```

  **C implementation:** [qpilotgen.c:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpilotgen.c&lang=en#line-143)

  Source: [liquid.h:5990](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5990) · [LMX adapter: audio.lm2:28241](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28241) · [liquid.h:5991](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5991) · [LMX adapter: audio.lm2:28241](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28241)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_24fb32d15ad93cde).

  <a id="reading-method-capi_24fb32d15ad93cde"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\qpilotgen_recreate`](../../docs/core_catalog/bindings/audio.lm2#L18164)

  Re-create packet encoder object

  **Call shape [`qpilotgen_recreate`](../../docs/core_catalog/bindings/audio.lm2#L18164):**

  ```lm2
  audio.dsp\liquid_dsp\qpilotgen_recreate(input__q input__payload_len input__pilot_spacing)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  recreate packet encoder

  </details>

  **C implementation:** [qpilotgen.c:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpilotgen.c&lang=en#line-106)

  Source: [qpilotgen.c:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpilotgen.c&lang=en#line-105) · [liquid.h:5976](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5976) · [LMX adapter: audio.lm2:18154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-18154)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_24c8820539cf7679).

  <a id="reading-method-capi_24c8820539cf7679"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\qpilotgen_reset`](../../docs/core_catalog/bindings/audio.lm2#L28259)

  Reset packet generator to original state

  **Call shape [`qpilotgen_reset`](../../docs/core_catalog/bindings/audio.lm2#L28259):**

  ```lm2
  audio.dsp\liquid_dsp\qpilotgen_reset(input__q)
  ```

  **C implementation:** [qpilotgen.c:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpilotgen.c&lang=en#line-138)

  Source: [liquid.h:5987](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5987) · [LMX adapter: audio.lm2:28241](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28241) · [liquid.h:5988](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5988) · [LMX adapter: audio.lm2:28241](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28241)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3557e0dd01abfdf3).

  <a id="reading-method-capi_3557e0dd01abfdf3"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\qpilotsync_copy`](../../docs/core_catalog/bindings/audio.lm2#L28280)

  Copy object including all internal objects and state

  **Call shape [`qpilotsync_copy`](../../docs/core_catalog/bindings/audio.lm2#L28280):**

  ```lm2
  audio.dsp\liquid_dsp\qpilotsync_copy(input__q)
  ```

  **C implementation:** [qpilotsync.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpilotsync.c&lang=en#line-121)

  Source: [qpilotsync.c:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpilotsync.c&lang=en#line-120) · [liquid.h:6017](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6017) · [LMX adapter: audio.lm2:28274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28274)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2228b7fb965f03f7).

  <a id="reading-method-capi_2228b7fb965f03f7"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\qpilotsync_create`](../../docs/core_catalog/bindings/audio.lm2#L31207)

  Create packet synchronizer

  **Call shape [`qpilotsync_create`](../../docs/core_catalog/bindings/audio.lm2#L31207):**

  ```lm2
  audio.dsp\liquid_dsp\qpilotsync_create(input__payload_len input__pilot_spacing)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  create packet encoder

  </details>

  **C implementation:** [qpilotsync.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpilotsync.c&lang=en#line-55)

  Source: [qpilotsync.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpilotsync.c&lang=en#line-54) · [liquid.h:6008](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6008) · [LMX adapter: audio.lm2:31199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31199)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_81549f1e3872716e).

  <a id="reading-method-capi_81549f1e3872716e"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\qpilotsync_destroy`](../../docs/core_catalog/bindings/audio.lm2#L28318)

  Destroy object, freeing all internal memory

  **Call shape [`qpilotsync_destroy`](../../docs/core_catalog/bindings/audio.lm2#L28318):**

  ```lm2
  audio.dsp\liquid_dsp\qpilotsync_destroy(input__q)
  ```

  **C implementation:** [qpilotsync.c:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpilotsync.c&lang=en#line-131)

  Source: [liquid.h:6020](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6020) · [LMX adapter: audio.lm2:28312](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28312) · [liquid.h:6021](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6021) · [LMX adapter: audio.lm2:28312](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28312)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e215fe1580c62a70).

  <a id="reading-method-capi_e215fe1580c62a70"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\qpilotsync_execute`](../../docs/core_catalog/bindings/audio.lm2#L18178)

  Recover frame symbols from received frame

  **Call shape [`qpilotsync_execute`](../../docs/core_catalog/bindings/audio.lm2#L18178):**

  ```lm2
  audio.dsp\liquid_dsp\qpilotsync_execute(input__q input__frame input__payload)
  ```

  **C implementation:** [qpilotsync.c:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpilotsync.c&lang=en#line-176)

  Source: [liquid.h:6032](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6032) · [LMX adapter: audio.lm2:18169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-18169) · [liquid.h:6036](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6036) · [LMX adapter: audio.lm2:18169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-18169)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a657aa47a9fa7182).

  <a id="reading-method-capi_a657aa47a9fa7182"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\qpilotsync_get_dphi`](../../docs/core_catalog/bindings/audio.lm2#L28290)

  Get estimate of carrier frequency offset [radians/sample]

  **Call shape [`qpilotsync_get_dphi`](../../docs/core_catalog/bindings/audio.lm2#L28290):**

  ```lm2
  audio.dsp\liquid_dsp\qpilotsync_get_dphi(input__q)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  get estimates

  </details>

  **C implementation:** [qpilotsync.c:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpilotsync.c&lang=en#line-293)

  Source: [qpilotsync.c:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpilotsync.c&lang=en#line-292) · [liquid.h:6040](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6040) · [LMX adapter: audio.lm2:28284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28284)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_bfeea50a6807e336).

  <a id="reading-method-capi_bfeea50a6807e336"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\qpilotsync_get_evm`](../../docs/core_catalog/bindings/audio.lm2#L28296)

  get estimate of error vector magnitude [dB]

  **Call shape [`qpilotsync_get_evm`](../../docs/core_catalog/bindings/audio.lm2#L28296):**

  ```lm2
  audio.dsp\liquid_dsp\qpilotsync_get_evm(input__q)
  ```

  **C implementation:** [qpilotsync.c:308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpilotsync.c&lang=en#line-308)

  Source: [liquid.h:6049](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6049) · [LMX adapter: audio.lm2:28284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28284) · [liquid.h:6050](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6050) · [LMX adapter: audio.lm2:28284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28284)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a71352b8ed358aa5).

  <a id="reading-method-capi_a71352b8ed358aa5"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\qpilotsync_get_gain`](../../docs/core_catalog/bindings/audio.lm2#L28302)

  get estimate of signal gain (linear)

  **Call shape [`qpilotsync_get_gain`](../../docs/core_catalog/bindings/audio.lm2#L28302):**

  ```lm2
  audio.dsp\liquid_dsp\qpilotsync_get_gain(input__q)
  ```

  **C implementation:** [qpilotsync.c:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpilotsync.c&lang=en#line-303)

  Source: [liquid.h:6046](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6046) · [LMX adapter: audio.lm2:28284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28284) · [liquid.h:6047](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6047) · [LMX adapter: audio.lm2:28284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28284)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_76f6bd2c8e2ff9e8).

  <a id="reading-method-capi_76f6bd2c8e2ff9e8"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\qpilotsync_get_phi`](../../docs/core_catalog/bindings/audio.lm2#L28308)

  Get estimate of carrier phase offset [radians]

  **Call shape [`qpilotsync_get_phi`](../../docs/core_catalog/bindings/audio.lm2#L28308):**

  ```lm2
  audio.dsp\liquid_dsp\qpilotsync_get_phi(input__q)
  ```

  **C implementation:** [qpilotsync.c:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpilotsync.c&lang=en#line-298)

  Source: [liquid.h:6043](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6043) · [LMX adapter: audio.lm2:28284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28284) · [liquid.h:6044](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6044) · [LMX adapter: audio.lm2:28284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28284)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f92bb3f426db2998).

  <a id="reading-method-capi_f92bb3f426db2998"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\qpilotsync_print`](../../docs/core_catalog/bindings/audio.lm2#L28324)

  Print packet generator to stdout

  **Call shape [`qpilotsync_print`](../../docs/core_catalog/bindings/audio.lm2#L28324):**

  ```lm2
  audio.dsp\liquid_dsp\qpilotsync_print(input__q)
  ```

  **C implementation:** [qpilotsync.c:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpilotsync.c&lang=en#line-160)

  Source: [liquid.h:6026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6026) · [LMX adapter: audio.lm2:28312](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28312) · [liquid.h:6027](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6027) · [LMX adapter: audio.lm2:28312](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28312)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_af66e62077e21e08).

  <a id="reading-method-capi_af66e62077e21e08"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\qpilotsync_recreate`](../../docs/core_catalog/bindings/audio.lm2#L18193)

  Re-create packet synchronizer

  **Call shape [`qpilotsync_recreate`](../../docs/core_catalog/bindings/audio.lm2#L18193):**

  ```lm2
  audio.dsp\liquid_dsp\qpilotsync_recreate(input__q input__payload_len input__pilot_spacing)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  recreate packet encoder

  </details>

  **C implementation:** [qpilotsync.c:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpilotsync.c&lang=en#line-106)

  Source: [qpilotsync.c:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpilotsync.c&lang=en#line-105) · [liquid.h:6012](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6012) · [LMX adapter: audio.lm2:18183](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-18183)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_95d25b7c07bcd435).

  <a id="reading-method-capi_95d25b7c07bcd435"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\qpilotsync_reset`](../../docs/core_catalog/bindings/audio.lm2#L28330)

  Reset packet synchronizer to original state

  **Call shape [`qpilotsync_reset`](../../docs/core_catalog/bindings/audio.lm2#L28330):**

  ```lm2
  audio.dsp\liquid_dsp\qpilotsync_reset(input__q)
  ```

  **C implementation:** [qpilotsync.c:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fqpilotsync.c&lang=en#line-146)

  Source: [liquid.h:6023](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6023) · [LMX adapter: audio.lm2:28312](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28312) · [liquid.h:6024](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-6024) · [LMX adapter: audio.lm2:28312](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28312)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_71973c890bb372a1).

  <a id="reading-method-capi_71973c890bb372a1"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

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

- [`audio.dsp\symsync_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L29983)

  Copy object including all internal objects and state

  **Call shape [`symsync_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L29983):**

  ```lm2
  audio.dsp\liquid_dsp\symsync_crcf_copy(input__q)
  ```

  **C implementation:** [symsync.proto.c:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fsymsync.proto.c&lang=en#line-252)

  Source: [liquid.h:5487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5487) · [LMX adapter: audio.lm2:29976](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29976) · [liquid.h:5553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5553) · [LMX adapter: audio.lm2:29976](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29976)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5fd6328507ee31fd).

  <a id="reading-method-capi_5fd6328507ee31fd"></a>

  [Explore: How checksums help detect damaged data](../read.html?doc=html/reading/checksums.en.md&lang=en)

- [`audio.dsp\symsync_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L26173)

  Create synchronizer object from external coefficients

  **Call shape [`symsync_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L26173):**

  ```lm2
  audio.dsp\liquid_dsp\symsync_crcf_create(input__k input__M input__h input__h_len)
  ```

  **C implementation:** [symsync.proto.c:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fsymsync.proto.c&lang=en#line-101)

  Source: [liquid.h:5454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5454) · [LMX adapter: audio.lm2:26162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26162) · [liquid.h:5553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5553) · [LMX adapter: audio.lm2:26162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26162)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f0df90e2ec458f80).

  <a id="reading-method-capi_f0df90e2ec458f80"></a>

  [Explore: How checksums help detect damaged data](../read.html?doc=html/reading/checksums.en.md&lang=en)

- [`audio.dsp\symsync_crcf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L26033)

  Create symsync using Kaiser filter interpolator. This is useful when the input signal has its matched filter applied already.

  **Call shape [`symsync_crcf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L26033):**

  ```lm2
  audio.dsp\liquid_dsp\symsync_crcf_create_kaiser(input__k input__m input__beta input__M)
  ```

  **C implementation:** [symsync.proto.c:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fsymsync.proto.c&lang=en#line-214)

  Source: [liquid.h:5476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5476) · [LMX adapter: audio.lm2:26021](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26021) · [liquid.h:5553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5553) · [LMX adapter: audio.lm2:26021](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26021)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_bc426ede09d44997).

  <a id="reading-method-capi_bc426ede09d44997"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\symsync_crcf_create_rnyquist`](../../docs/core_catalog/bindings/audio.lm2#L16055)

  Create square-root Nyquist symbol synchronizer from prototype

  **Call shape [`symsync_crcf_create_rnyquist`](../../docs/core_catalog/bindings/audio.lm2#L16055):**

  ```lm2
  audio.dsp\liquid_dsp\symsync_crcf_create_rnyquist(input__type input__k input__m input__beta input__M)
  ```

  **C implementation:** [symsync.proto.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fsymsync.proto.c&lang=en#line-175)

  Source: [liquid.h:5464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5464) · [LMX adapter: audio.lm2:16042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16042) · [liquid.h:5553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5553) · [LMX adapter: audio.lm2:16042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16042)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_04aceeb1f5c79230).

  <a id="reading-method-capi_04aceeb1f5c79230"></a>

  [Explore: How checksums help detect damaged data](../read.html?doc=html/reading/checksums.en.md&lang=en)

- [`audio.dsp\symsync_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L30019)

  Destroy symsync object, freeing all internal memory

  **Call shape [`symsync_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L30019):**

  ```lm2
  audio.dsp\liquid_dsp\symsync_crcf_destroy(input__q)
  ```

  **C implementation:** [symsync.proto.c:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fsymsync.proto.c&lang=en#line-274)

  Source: [liquid.h:5490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5490) · [LMX adapter: audio.lm2:30012](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30012) · [liquid.h:5553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5553) · [LMX adapter: audio.lm2:30012](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30012)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1c9c2ffa940577eb).

  <a id="reading-method-capi_1c9c2ffa940577eb"></a>

  [Explore: How checksums help detect damaged data](../read.html?doc=html/reading/checksums.en.md&lang=en)

- [`audio.dsp\symsync_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L23863)

  Execute synchronizer on input data array

  **Call shape [`symsync_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L23863):**

  ```lm2
  audio.dsp\liquid_dsp\symsync_crcf_execute(input__q input__x input__nx input__y input__ny)
  ```

  **C implementation:** [symsync.proto.c:429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fsymsync.proto.c&lang=en#line-429)

  Source: [liquid.h:5536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5536) · [LMX adapter: audio.lm2:23849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23849) · [liquid.h:5553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5553) · [LMX adapter: audio.lm2:23849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23849)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a915c8e9e96f516c).

  <a id="reading-method-capi_a915c8e9e96f516c"></a>

  [Explore: How checksums help detect damaged data](../read.html?doc=html/reading/checksums.en.md&lang=en)

- [`audio.dsp\symsync_crcf_get_del`](../../docs/core_catalog/bindings/audio.lm2#L29994)

  Get synchronizer internal delta step size

  **Call shape [`symsync_crcf_get_del`](../../docs/core_catalog/bindings/audio.lm2#L29994):**

  ```lm2
  audio.dsp\liquid_dsp\symsync_crcf_get_del(input__q)
  ```

  **C implementation:** [symsync.proto.c:409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fsymsync.proto.c&lang=en#line-409)

  Source: [liquid.h:5530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5530) · [LMX adapter: audio.lm2:29987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29987) · [liquid.h:5553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5553) · [LMX adapter: audio.lm2:29987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29987)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4f5b816d9dd9bb61).

  <a id="reading-method-capi_4f5b816d9dd9bb61"></a>

  [Explore: How checksums help detect damaged data](../read.html?doc=html/reading/checksums.en.md&lang=en)

- [`audio.dsp\symsync_crcf_get_rate`](../../docs/core_catalog/bindings/audio.lm2#L30001)

  Get synchronizer internal resampling rate

  **Call shape [`symsync_crcf_get_rate`](../../docs/core_catalog/bindings/audio.lm2#L30001):**

  ```lm2
  audio.dsp\liquid_dsp\symsync_crcf_get_rate(input__q)
  ```

  <a id="worked-capi_d277b765b94fd27b"></a>
  **LMX example · `symsync_crcf_get_rate`**

  Measure how far the result of `symsync_crcf_get_rate` lies from `reference`.

  ```lm2
  float:
      observed := audio.dsp\liquid_dsp\symsync_crcf_get_rate(_q)
      difference := observed - reference
  ```

  The sign gives the direction. For 2.5 and 2 the difference is 0.5.

  **C implementation:** [symsync.proto.c:394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fsymsync.proto.c&lang=en#line-394)

  Source: [liquid.h:5524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5524) · [LMX adapter: audio.lm2:29987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29987) · [liquid.h:5553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5553) · [LMX adapter: audio.lm2:29987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29987)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d277b765b94fd27b).

  <a id="reading-method-capi_d277b765b94fd27b"></a>

  [Explore: How checksums help detect damaged data](../read.html?doc=html/reading/checksums.en.md&lang=en)

- [`audio.dsp\symsync_crcf_get_tau`](../../docs/core_catalog/bindings/audio.lm2#L30008)

  Return instantaneous fractional timing offset estimate

  **Call shape [`symsync_crcf_get_tau`](../../docs/core_catalog/bindings/audio.lm2#L30008):**

  ```lm2
  audio.dsp\liquid_dsp\symsync_crcf_get_tau(input__q)
  ```

  **C implementation:** [symsync.proto.c:388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fsymsync.proto.c&lang=en#line-388)

  Source: [liquid.h:5521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5521) · [LMX adapter: audio.lm2:29987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29987) · [liquid.h:5553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5553) · [LMX adapter: audio.lm2:29987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29987)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4a496f7b8460380b).

  <a id="reading-method-capi_4a496f7b8460380b"></a>

  [Explore: How checksums help detect damaged data](../read.html?doc=html/reading/checksums.en.md&lang=en)

- [`audio.dsp\symsync_crcf_is_locked`](../../docs/core_catalog/bindings/audio.lm2#L30027)

  Check the lock state of the symbol synchronizer's loop control, returning 1 if the object is locked, 0 if unlocked.

  **Call shape [`symsync_crcf_is_locked`](../../docs/core_catalog/bindings/audio.lm2#L30027):**

  ```lm2
  audio.dsp\liquid_dsp\symsync_crcf_is_locked(input__q)
  ```

  **C implementation:** [symsync.proto.c:332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fsymsync.proto.c&lang=en#line-332)

  Source: [liquid.h:5505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5505) · [LMX adapter: audio.lm2:30012](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30012) · [liquid.h:5553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5553) · [LMX adapter: audio.lm2:30012](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30012)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c0846bd16cf44146).

  <a id="reading-method-capi_c0846bd16cf44146"></a>

  [Explore: How checksums help detect damaged data](../read.html?doc=html/reading/checksums.en.md&lang=en)

- [`audio.dsp\symsync_crcf_lock`](../../docs/core_catalog/bindings/audio.lm2#L30034)

  Lock the symbol synchronizer's loop control

  **Call shape [`symsync_crcf_lock`](../../docs/core_catalog/bindings/audio.lm2#L30034):**

  ```lm2
  audio.dsp\liquid_dsp\symsync_crcf_lock(input__q)
  ```

  **C implementation:** [symsync.proto.c:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fsymsync.proto.c&lang=en#line-318)

  Source: [liquid.h:5499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5499) · [LMX adapter: audio.lm2:30012](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30012) · [liquid.h:5553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5553) · [LMX adapter: audio.lm2:30012](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30012)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_fd4cf0da7c633dec).

  <a id="reading-method-capi_fd4cf0da7c633dec"></a>

  [Explore: How checksums help detect damaged data](../read.html?doc=html/reading/checksums.en.md&lang=en)

- [`audio.dsp\symsync_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L30041)

  Print symsync object's parameters to stdout

  **Call shape [`symsync_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L30041):**

  ```lm2
  audio.dsp\liquid_dsp\symsync_crcf_print(input__q)
  ```

  **C implementation:** [symsync.proto.c:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fsymsync.proto.c&lang=en#line-289)

  Source: [liquid.h:5493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5493) · [LMX adapter: audio.lm2:30012](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30012) · [liquid.h:5553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5553) · [LMX adapter: audio.lm2:30012](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30012)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_17dd0dd29a308893).

  <a id="reading-method-capi_17dd0dd29a308893"></a>

  [Explore: How checksums help detect damaged data](../read.html?doc=html/reading/checksums.en.md&lang=en)

- [`audio.dsp\symsync_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L30048)

  Reset symsync internal state

  **Call shape [`symsync_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L30048):**

  ```lm2
  audio.dsp\liquid_dsp\symsync_crcf_reset(input__q)
  ```

  **C implementation:** [symsync.proto.c:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fsymsync.proto.c&lang=en#line-297)

  Source: [liquid.h:5496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5496) · [LMX adapter: audio.lm2:30012](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30012) · [liquid.h:5553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5553) · [LMX adapter: audio.lm2:30012](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30012)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6e920f615ce2e466).

  <a id="reading-method-capi_6e920f615ce2e466"></a>

  [Explore: How checksums help detect damaged data](../read.html?doc=html/reading/checksums.en.md&lang=en)

- [`audio.dsp\symsync_crcf_set_del`](../../docs/core_catalog/bindings/audio.lm2#L23831)

  Set synchronizer internal delta step size

  **Call shape [`symsync_crcf_set_del`](../../docs/core_catalog/bindings/audio.lm2#L23831):**

  ```lm2
  audio.dsp\liquid_dsp\symsync_crcf_set_del(input__q input__del)
  ```

  **C implementation:** [symsync.proto.c:415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fsymsync.proto.c&lang=en#line-415)

  Source: [liquid.h:5533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5533) · [LMX adapter: audio.lm2:23822](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23822) · [liquid.h:5553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5553) · [LMX adapter: audio.lm2:23822](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23822)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_725d2ed2417b0e33).

  <a id="reading-method-capi_725d2ed2417b0e33"></a>

  [Explore: How checksums help detect damaged data](../read.html?doc=html/reading/checksums.en.md&lang=en)

- [`audio.dsp\symsync_crcf_set_lf_bw`](../../docs/core_catalog/bindings/audio.lm2#L23818)

  Set loop-filter bandwidth

  **Call shape [`symsync_crcf_set_lf_bw`](../../docs/core_catalog/bindings/audio.lm2#L23818):**

  ```lm2
  audio.dsp\liquid_dsp\symsync_crcf_set_lf_bw(input__q input__bt)
  ```

  **C implementation:** [symsync.proto.c:358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fsymsync.proto.c&lang=en#line-358)

  Source: [liquid.h:5515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5515) · [LMX adapter: audio.lm2:23810](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23810) · [liquid.h:5553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5553) · [LMX adapter: audio.lm2:23810](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23810)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b0cf4221e684a0f5).

  <a id="reading-method-capi_b0cf4221e684a0f5"></a>

  [Explore: How checksums help detect damaged data](../read.html?doc=html/reading/checksums.en.md&lang=en)

- [`audio.dsp\symsync_crcf_set_output_rate`](../../docs/core_catalog/bindings/audio.lm2#L23876)

  Set synchronizer output rate (samples/symbol)

  **Call shape [`symsync_crcf_set_output_rate`](../../docs/core_catalog/bindings/audio.lm2#L23876):**

  ```lm2
  audio.dsp\liquid_dsp\symsync_crcf_set_output_rate(input__q input__k_out)
  ```

  **C implementation:** [symsync.proto.c:340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fsymsync.proto.c&lang=en#line-340)

  Source: [liquid.h:5509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5509) · [LMX adapter: audio.lm2:23868](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23868) · [liquid.h:5553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5553) · [LMX adapter: audio.lm2:23868](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23868)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ac9df4d120f1253f).

  <a id="reading-method-capi_ac9df4d120f1253f"></a>

  [Explore: How checksums help detect damaged data](../read.html?doc=html/reading/checksums.en.md&lang=en)

- [`audio.dsp\symsync_crcf_set_rate`](../../docs/core_catalog/bindings/audio.lm2#L23844)

  Set synchronizer internal resampling rate

  **Call shape [`symsync_crcf_set_rate`](../../docs/core_catalog/bindings/audio.lm2#L23844):**

  ```lm2
  audio.dsp\liquid_dsp\symsync_crcf_set_rate(input__q input__rate)
  ```

  **C implementation:** [symsync.proto.c:400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fsymsync.proto.c&lang=en#line-400)

  Source: [liquid.h:5527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5527) · [LMX adapter: audio.lm2:23835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23835) · [liquid.h:5553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5553) · [LMX adapter: audio.lm2:23835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23835)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_643e4c482219b823).

  <a id="reading-method-capi_643e4c482219b823"></a>

  [Explore: How checksums help detect damaged data](../read.html?doc=html/reading/checksums.en.md&lang=en)

- [`audio.dsp\symsync_crcf_unlock`](../../docs/core_catalog/bindings/audio.lm2#L30055)

  Unlock the symbol synchronizer's loop control

  **Call shape [`symsync_crcf_unlock`](../../docs/core_catalog/bindings/audio.lm2#L30055):**

  ```lm2
  audio.dsp\liquid_dsp\symsync_crcf_unlock(input__q)
  ```

  **C implementation:** [symsync.proto.c:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fsymsync.proto.c&lang=en#line-325)

  Source: [liquid.h:5502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5502) · [LMX adapter: audio.lm2:30012](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30012) · [liquid.h:5553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5553) · [LMX adapter: audio.lm2:30012](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30012)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c3bfc2e3d4af6cc2).

  <a id="reading-method-capi_c3bfc2e3d4af6cc2"></a>

  [Explore: How checksums help detect damaged data](../read.html?doc=html/reading/checksums.en.md&lang=en)

- [`audio.dsp\symsync_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L30067)

  Copy object including all internal objects and state

  **Call shape [`symsync_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L30067):**

  ```lm2
  audio.dsp\liquid_dsp\symsync_rrrf_copy(input__q)
  ```

  **C implementation:** [symsync.proto.c:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fsymsync.proto.c&lang=en#line-252)

  Source: [liquid.h:5487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5487) · [LMX adapter: audio.lm2:30060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30060) · [liquid.h:5548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5548) · [LMX adapter: audio.lm2:30060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30060)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e9da5046ebf1744a).

  <a id="reading-method-capi_e9da5046ebf1744a"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\symsync_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L26188)

  Create synchronizer object from external coefficients

  **Call shape [`symsync_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L26188):**

  ```lm2
  audio.dsp\liquid_dsp\symsync_rrrf_create(input__k input__M input__h input__h_len)
  ```

  **C implementation:** [symsync.proto.c:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fsymsync.proto.c&lang=en#line-101)

  Source: [liquid.h:5454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5454) · [LMX adapter: audio.lm2:26177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26177) · [liquid.h:5548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5548) · [LMX adapter: audio.lm2:26177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26177)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d379217572531598).

  <a id="reading-method-capi_d379217572531598"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\symsync_rrrf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L26049)

  Create symsync using Kaiser filter interpolator. This is useful when the input signal has its matched filter applied already.

  **Call shape [`symsync_rrrf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L26049):**

  ```lm2
  audio.dsp\liquid_dsp\symsync_rrrf_create_kaiser(input__k input__m input__beta input__M)
  ```

  **C implementation:** [symsync.proto.c:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fsymsync.proto.c&lang=en#line-214)

  Source: [liquid.h:5476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5476) · [LMX adapter: audio.lm2:26037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26037) · [liquid.h:5548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5548) · [LMX adapter: audio.lm2:26037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26037)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_13759400bdb6d1dc).

  <a id="reading-method-capi_13759400bdb6d1dc"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\symsync_rrrf_create_rnyquist`](../../docs/core_catalog/bindings/audio.lm2#L16072)

  Create square-root Nyquist symbol synchronizer from prototype

  **Call shape [`symsync_rrrf_create_rnyquist`](../../docs/core_catalog/bindings/audio.lm2#L16072):**

  ```lm2
  audio.dsp\liquid_dsp\symsync_rrrf_create_rnyquist(input__type input__k input__m input__beta input__M)
  ```

  **C implementation:** [symsync.proto.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fsymsync.proto.c&lang=en#line-175)

  Source: [liquid.h:5464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5464) · [LMX adapter: audio.lm2:16059](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16059) · [liquid.h:5548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5548) · [LMX adapter: audio.lm2:16059](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16059)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2cea63d6dc62e00a).

  <a id="reading-method-capi_2cea63d6dc62e00a"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\symsync_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L30103)

  Destroy symsync object, freeing all internal memory

  **Call shape [`symsync_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L30103):**

  ```lm2
  audio.dsp\liquid_dsp\symsync_rrrf_destroy(input__q)
  ```

  **C implementation:** [symsync.proto.c:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fsymsync.proto.c&lang=en#line-274)

  Source: [liquid.h:5490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5490) · [LMX adapter: audio.lm2:30096](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30096) · [liquid.h:5548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5548) · [LMX adapter: audio.lm2:30096](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30096)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_aa86f3d0b7b20206).

  <a id="reading-method-capi_aa86f3d0b7b20206"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\symsync_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L23934)

  Execute synchronizer on input data array

  **Call shape [`symsync_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L23934):**

  ```lm2
  audio.dsp\liquid_dsp\symsync_rrrf_execute(input__q input__x input__nx input__y input__ny)
  ```

  **C implementation:** [symsync.proto.c:429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fsymsync.proto.c&lang=en#line-429)

  Source: [liquid.h:5536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5536) · [LMX adapter: audio.lm2:23920](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23920) · [liquid.h:5548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5548) · [LMX adapter: audio.lm2:23920](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23920)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_7cff88f9637eea4d).

  <a id="reading-method-capi_7cff88f9637eea4d"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\symsync_rrrf_get_del`](../../docs/core_catalog/bindings/audio.lm2#L30078)

  Get synchronizer internal delta step size

  **Call shape [`symsync_rrrf_get_del`](../../docs/core_catalog/bindings/audio.lm2#L30078):**

  ```lm2
  audio.dsp\liquid_dsp\symsync_rrrf_get_del(input__q)
  ```

  **C implementation:** [symsync.proto.c:409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fsymsync.proto.c&lang=en#line-409)

  Source: [liquid.h:5530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5530) · [LMX adapter: audio.lm2:30071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30071) · [liquid.h:5548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5548) · [LMX adapter: audio.lm2:30071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30071)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f0e5fd411f0cbb0e).

  <a id="reading-method-capi_f0e5fd411f0cbb0e"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\symsync_rrrf_get_rate`](../../docs/core_catalog/bindings/audio.lm2#L30085)

  Get synchronizer internal resampling rate

  **Call shape [`symsync_rrrf_get_rate`](../../docs/core_catalog/bindings/audio.lm2#L30085):**

  ```lm2
  audio.dsp\liquid_dsp\symsync_rrrf_get_rate(input__q)
  ```

  **C implementation:** [symsync.proto.c:394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fsymsync.proto.c&lang=en#line-394)

  Source: [liquid.h:5524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5524) · [LMX adapter: audio.lm2:30071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30071) · [liquid.h:5548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5548) · [LMX adapter: audio.lm2:30071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30071)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e26323ca1c52e97b).

  <a id="reading-method-capi_e26323ca1c52e97b"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\symsync_rrrf_get_tau`](../../docs/core_catalog/bindings/audio.lm2#L30092)

  Return instantaneous fractional timing offset estimate

  **Call shape [`symsync_rrrf_get_tau`](../../docs/core_catalog/bindings/audio.lm2#L30092):**

  ```lm2
  audio.dsp\liquid_dsp\symsync_rrrf_get_tau(input__q)
  ```

  **C implementation:** [symsync.proto.c:388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fsymsync.proto.c&lang=en#line-388)

  Source: [liquid.h:5521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5521) · [LMX adapter: audio.lm2:30071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30071) · [liquid.h:5548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5548) · [LMX adapter: audio.lm2:30071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30071)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_029c58a2ab4063cb).

  <a id="reading-method-capi_029c58a2ab4063cb"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\symsync_rrrf_is_locked`](../../docs/core_catalog/bindings/audio.lm2#L30111)

  Check the lock state of the symbol synchronizer's loop control, returning 1 if the object is locked, 0 if unlocked.

  **Call shape [`symsync_rrrf_is_locked`](../../docs/core_catalog/bindings/audio.lm2#L30111):**

  ```lm2
  audio.dsp\liquid_dsp\symsync_rrrf_is_locked(input__q)
  ```

  **C implementation:** [symsync.proto.c:332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fsymsync.proto.c&lang=en#line-332)

  Source: [liquid.h:5505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5505) · [LMX adapter: audio.lm2:30096](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30096) · [liquid.h:5548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5548) · [LMX adapter: audio.lm2:30096](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30096)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0ce4bb49de10eb2d).

  <a id="reading-method-capi_0ce4bb49de10eb2d"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\symsync_rrrf_lock`](../../docs/core_catalog/bindings/audio.lm2#L30118)

  Lock the symbol synchronizer's loop control

  **Call shape [`symsync_rrrf_lock`](../../docs/core_catalog/bindings/audio.lm2#L30118):**

  ```lm2
  audio.dsp\liquid_dsp\symsync_rrrf_lock(input__q)
  ```

  **C implementation:** [symsync.proto.c:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fsymsync.proto.c&lang=en#line-318)

  Source: [liquid.h:5499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5499) · [LMX adapter: audio.lm2:30096](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30096) · [liquid.h:5548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5548) · [LMX adapter: audio.lm2:30096](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30096)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0527c5bbbf301f92).

  <a id="reading-method-capi_0527c5bbbf301f92"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\symsync_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L30125)

  Print symsync object's parameters to stdout

  **Call shape [`symsync_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L30125):**

  ```lm2
  audio.dsp\liquid_dsp\symsync_rrrf_print(input__q)
  ```

  **C implementation:** [symsync.proto.c:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fsymsync.proto.c&lang=en#line-289)

  Source: [liquid.h:5493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5493) · [LMX adapter: audio.lm2:30096](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30096) · [liquid.h:5548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5548) · [LMX adapter: audio.lm2:30096](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30096)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_093a7be7cc1c06fe).

  <a id="reading-method-capi_093a7be7cc1c06fe"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\symsync_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L30132)

  Reset symsync internal state

  **Call shape [`symsync_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L30132):**

  ```lm2
  audio.dsp\liquid_dsp\symsync_rrrf_reset(input__q)
  ```

  **C implementation:** [symsync.proto.c:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fsymsync.proto.c&lang=en#line-297)

  Source: [liquid.h:5496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5496) · [LMX adapter: audio.lm2:30096](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30096) · [liquid.h:5548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5548) · [LMX adapter: audio.lm2:30096](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30096)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c728062f1862426d).

  <a id="reading-method-capi_c728062f1862426d"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\symsync_rrrf_set_del`](../../docs/core_catalog/bindings/audio.lm2#L23902)

  Set synchronizer internal delta step size

  **Call shape [`symsync_rrrf_set_del`](../../docs/core_catalog/bindings/audio.lm2#L23902):**

  ```lm2
  audio.dsp\liquid_dsp\symsync_rrrf_set_del(input__q input__del)
  ```

  **C implementation:** [symsync.proto.c:415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fsymsync.proto.c&lang=en#line-415)

  Source: [liquid.h:5533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5533) · [LMX adapter: audio.lm2:23893](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23893) · [liquid.h:5548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5548) · [LMX adapter: audio.lm2:23893](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23893)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_72a4344ee8c98729).

  <a id="reading-method-capi_72a4344ee8c98729"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\symsync_rrrf_set_lf_bw`](../../docs/core_catalog/bindings/audio.lm2#L23889)

  Set loop-filter bandwidth

  **Call shape [`symsync_rrrf_set_lf_bw`](../../docs/core_catalog/bindings/audio.lm2#L23889):**

  ```lm2
  audio.dsp\liquid_dsp\symsync_rrrf_set_lf_bw(input__q input__bt)
  ```

  **C implementation:** [symsync.proto.c:358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fsymsync.proto.c&lang=en#line-358)

  Source: [liquid.h:5515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5515) · [LMX adapter: audio.lm2:23881](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23881) · [liquid.h:5548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5548) · [LMX adapter: audio.lm2:23881](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23881)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3932aa71c7d996b8).

  <a id="reading-method-capi_3932aa71c7d996b8"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\symsync_rrrf_set_output_rate`](../../docs/core_catalog/bindings/audio.lm2#L23947)

  Set synchronizer output rate (samples/symbol)

  **Call shape [`symsync_rrrf_set_output_rate`](../../docs/core_catalog/bindings/audio.lm2#L23947):**

  ```lm2
  audio.dsp\liquid_dsp\symsync_rrrf_set_output_rate(input__q input__k_out)
  ```

  **C implementation:** [symsync.proto.c:340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fsymsync.proto.c&lang=en#line-340)

  Source: [liquid.h:5509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5509) · [LMX adapter: audio.lm2:23939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23939) · [liquid.h:5548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5548) · [LMX adapter: audio.lm2:23939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23939)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_14616d772e837ff8).

  <a id="reading-method-capi_14616d772e837ff8"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\symsync_rrrf_set_rate`](../../docs/core_catalog/bindings/audio.lm2#L23915)

  Set synchronizer internal resampling rate

  **Call shape [`symsync_rrrf_set_rate`](../../docs/core_catalog/bindings/audio.lm2#L23915):**

  ```lm2
  audio.dsp\liquid_dsp\symsync_rrrf_set_rate(input__q input__rate)
  ```

  **C implementation:** [symsync.proto.c:400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fsymsync.proto.c&lang=en#line-400)

  Source: [liquid.h:5527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5527) · [LMX adapter: audio.lm2:23906](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23906) · [liquid.h:5548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5548) · [LMX adapter: audio.lm2:23906](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23906)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d15905b96cc6e856).

  <a id="reading-method-capi_d15905b96cc6e856"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\symsync_rrrf_unlock`](../../docs/core_catalog/bindings/audio.lm2#L30139)

  Unlock the symbol synchronizer's loop control

  **Call shape [`symsync_rrrf_unlock`](../../docs/core_catalog/bindings/audio.lm2#L30139):**

  ```lm2
  audio.dsp\liquid_dsp\symsync_rrrf_unlock(input__q)
  ```

  **C implementation:** [symsync.proto.c:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fsymsync.proto.c&lang=en#line-325)

  Source: [liquid.h:5502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5502) · [LMX adapter: audio.lm2:30096](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30096) · [liquid.h:5548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5548) · [LMX adapter: audio.lm2:30096](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30096)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_55bd595eb52eaa11).

  <a id="reading-method-capi_55bd595eb52eaa11"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

<a id="family-dsp-symtrack"></a>
### Symbol tracking

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_ftype`, `_k`, `_m`, `_beta` | Prototype type; for pulse-shaping filters, `_k` is samples per symbol, `_m` delay in symbols, `_beta` roll-off, and `_dt`/`_mu` a fractional-sample offset. |
| `_ms` | Modulation scheme used for symbol tracking. |
| `_x`, `_nx`, `_y`, `_ny` | Input signal, length, output symbols and actual output count. |
| `_dphi`, `_phi`, `_bw` | Frequency/phase-error estimates and tracking-loop bandwidth. |

- [`audio.dsp\symtrack_cccf_adjust_frequency`](../../docs/core_catalog/bindings/audio.lm2#L23972)

  Adjust internal NCO by requested frequency

  **Call shape [`symtrack_cccf_adjust_frequency`](../../docs/core_catalog/bindings/audio.lm2#L23972):**

  ```lm2
  audio.dsp\liquid_dsp\symtrack_cccf_adjust_frequency(input__q input__dphi)
  ```

  **C implementation:** [symtrack.proto.c:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymtrack.proto.c&lang=en#line-292)

  Source: [liquid.h:7743](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7743) · [LMX adapter: audio.lm2:23964](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23964) · [liquid.h:7792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7792) · [LMX adapter: audio.lm2:23964](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23964)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_51e988408dfa49cd).

  <a id="reading-method-capi_51e988408dfa49cd"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\symtrack_cccf_adjust_phase`](../../docs/core_catalog/bindings/audio.lm2#L23984)

  Adjust internal NCO by requested phase

  **Call shape [`symtrack_cccf_adjust_phase`](../../docs/core_catalog/bindings/audio.lm2#L23984):**

  ```lm2
  audio.dsp\liquid_dsp\symtrack_cccf_adjust_phase(input__q input__phi)
  ```

  **C implementation:** [symtrack.proto.c:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymtrack.proto.c&lang=en#line-299)

  Source: [liquid.h:7749](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7749) · [LMX adapter: audio.lm2:23976](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23976) · [liquid.h:7792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7792) · [LMX adapter: audio.lm2:23976](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23976)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d9344a52da7aeac5).

  <a id="reading-method-capi_d9344a52da7aeac5"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\symtrack_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L16003)

  Create symtrack object, specifying parameters for operation

  **Call shape [`symtrack_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L16003):**

  ```lm2
  audio.dsp\liquid_dsp\symtrack_cccf_create(input__ftype input__k input__m input__beta input__ms)
  ```

  **C implementation:** [symtrack.proto.c:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymtrack.proto.c&lang=en#line-88)

  Source: [liquid.h:7683](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7683) · [LMX adapter: audio.lm2:15990](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15990) · [liquid.h:7792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7792) · [LMX adapter: audio.lm2:15990](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15990)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d58af8489784f09a).

  <a id="reading-method-capi_d58af8489784f09a"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\symtrack_cccf_create_default`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b7992053410e7438)

  **Call form `symtrack_cccf_create_default`:** C99 f() does not establish the argument contract

  **C implementation:** [symtrack.proto.c:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymtrack.proto.c&lang=en#line-144)

  Source: [liquid.h:7792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7792) · [LMX description: acoustic_liquid_dsp.lmx:2744](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-2744)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b7992053410e7438).

  <a id="reading-method-capi_b7992053410e7438"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\symtrack_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L30169)

  Destroy symtrack object, freeing all internal memory

  **Call shape [`symtrack_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L30169):**

  ```lm2
  audio.dsp\liquid_dsp\symtrack_cccf_destroy(input__q)
  ```

  **C implementation:** [symtrack.proto.c:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymtrack.proto.c&lang=en#line-155)

  Source: [liquid.h:7704](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7704) · [LMX adapter: audio.lm2:30162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30162) · [liquid.h:7792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7792) · [LMX adapter: audio.lm2:30162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30162)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_210edc8f91629e7e).

  <a id="reading-method-capi_210edc8f91629e7e"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\symtrack_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L24014)

  Execute synchronizer on single input sample

  **Call shape [`symtrack_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L24014):**

  ```lm2
  audio.dsp\liquid_dsp\symtrack_cccf_execute(input__q input__x input__y input__ny)
  ```

  **C implementation:** [symtrack.proto.c:331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymtrack.proto.c&lang=en#line-331)

  Source: [liquid.h:7764](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7764) · [LMX adapter: audio.lm2:24002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24002) · [liquid.h:7792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7792) · [LMX adapter: audio.lm2:24002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24002)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_18b5f9f9e3fdf486).

  <a id="reading-method-capi_18b5f9f9e3fdf486"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\symtrack_cccf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L24033)

  execute synchronizer on input data array

  **Call shape [`symtrack_cccf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L24033):**

  ```lm2
  audio.dsp\liquid_dsp\symtrack_cccf_execute_block(input__q input__x input__nx input__y input__ny)
  ```

  **C implementation:** [symtrack.proto.c:409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymtrack.proto.c&lang=en#line-409)

  Source: [liquid.h:7774](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7774) · [LMX adapter: audio.lm2:24019](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24019) · [liquid.h:7792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7792) · [LMX adapter: audio.lm2:24019](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24019)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_537aa08235911273).

  <a id="reading-method-capi_537aa08235911273"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\symtrack_cccf_get_bandwidth`](../../docs/core_catalog/bindings/audio.lm2#L30151)

  Get symtrack internal bandwidth

  **Call shape [`symtrack_cccf_get_bandwidth`](../../docs/core_catalog/bindings/audio.lm2#L30151):**

  ```lm2
  audio.dsp\liquid_dsp\symtrack_cccf_get_bandwidth(input__q)
  ```

  <a id="worked-capi_30f0ce05a599554a"></a>
  **LMX example · `symtrack_cccf_get_bandwidth`**

  Measure how far the result of `symtrack_cccf_get_bandwidth` lies from `reference`.

  ```lm2
  float:
      observed := audio.dsp\liquid_dsp\symtrack_cccf_get_bandwidth(_q)
      difference := observed - reference
  ```

  The sign gives the direction. For 2.5 and 2 the difference is 0.5.

  **C implementation:** [symtrack.proto.c:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymtrack.proto.c&lang=en#line-286)

  Source: [liquid.h:7734](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7734) · [LMX adapter: audio.lm2:30144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30144) · [liquid.h:7792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7792) · [LMX adapter: audio.lm2:30144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30144)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_30f0ce05a599554a).

  <a id="reading-method-capi_30f0ce05a599554a"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\symtrack_cccf_get_beta`](../../docs/core_catalog/bindings/audio.lm2#L30158)

  Get symtrack filter excess bandwidth factor

  **Call shape [`symtrack_cccf_get_beta`](../../docs/core_catalog/bindings/audio.lm2#L30158):**

  ```lm2
  audio.dsp\liquid_dsp\symtrack_cccf_get_beta(input__q)
  ```

  **C implementation:** [symtrack.proto.c:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymtrack.proto.c&lang=en#line-228)

  Source: [liquid.h:7722](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7722) · [LMX adapter: audio.lm2:30144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30144) · [liquid.h:7792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7792) · [LMX adapter: audio.lm2:30144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30144)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_54eee20d4aeb28bd).

  <a id="reading-method-capi_54eee20d4aeb28bd"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\symtrack_cccf_get_ftype`](../../docs/core_catalog/bindings/audio.lm2#L30176)

  Get symtrack filter type

  **Call shape [`symtrack_cccf_get_ftype`](../../docs/core_catalog/bindings/audio.lm2#L30176):**

  ```lm2
  audio.dsp\liquid_dsp\symtrack_cccf_get_ftype(input__q)
  ```

  **C implementation:** [symtrack.proto.c:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymtrack.proto.c&lang=en#line-210)

  Source: [liquid.h:7713](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7713) · [LMX adapter: audio.lm2:30162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30162) · [liquid.h:7792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7792) · [LMX adapter: audio.lm2:30162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30162)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_cb4d0e625ac7cd54).

  <a id="reading-method-capi_cb4d0e625ac7cd54"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\symtrack_cccf_get_k`](../../docs/core_catalog/bindings/audio.lm2#L30229)

  Get symtrack samples per symbol

  **Call shape [`symtrack_cccf_get_k`](../../docs/core_catalog/bindings/audio.lm2#L30229):**

  ```lm2
  audio.dsp\liquid_dsp\symtrack_cccf_get_k(input__q)
  ```

  **C implementation:** [symtrack.proto.c:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymtrack.proto.c&lang=en#line-216)

  Source: [liquid.h:7716](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7716) · [LMX adapter: audio.lm2:30222](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30222) · [liquid.h:7792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7792) · [LMX adapter: audio.lm2:30222](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30222)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2c2734fc9d6bf3c6).

  <a id="reading-method-capi_2c2734fc9d6bf3c6"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\symtrack_cccf_get_m`](../../docs/core_catalog/bindings/audio.lm2#L30236)

  Get symtrack filter semi-length [symbols]

  **Call shape [`symtrack_cccf_get_m`](../../docs/core_catalog/bindings/audio.lm2#L30236):**

  ```lm2
  audio.dsp\liquid_dsp\symtrack_cccf_get_m(input__q)
  ```

  **C implementation:** [symtrack.proto.c:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymtrack.proto.c&lang=en#line-222)

  Source: [liquid.h:7719](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7719) · [LMX adapter: audio.lm2:30222](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30222) · [liquid.h:7792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7792) · [LMX adapter: audio.lm2:30222](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30222)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_eaac7b157095ed4c).

  <a id="reading-method-capi_eaac7b157095ed4c"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\symtrack_cccf_get_modscheme`](../../docs/core_catalog/bindings/audio.lm2#L30183)

  Get symtrack modulation scheme

  **Call shape [`symtrack_cccf_get_modscheme`](../../docs/core_catalog/bindings/audio.lm2#L30183):**

  ```lm2
  audio.dsp\liquid_dsp\symtrack_cccf_get_modscheme(input__q)
  ```

  **C implementation:** [symtrack.proto.c:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymtrack.proto.c&lang=en#line-234)

  Source: [liquid.h:7725](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7725) · [LMX adapter: audio.lm2:30162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30162) · [liquid.h:7792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7792) · [LMX adapter: audio.lm2:30162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30162)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_86ed11983e9a95f2).

  <a id="reading-method-capi_86ed11983e9a95f2"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\symtrack_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L30190)

  Print symtrack object's parameters

  **Call shape [`symtrack_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L30190):**

  ```lm2
  audio.dsp\liquid_dsp\symtrack_cccf_print(input__q)
  ```

  **C implementation:** [symtrack.proto.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymtrack.proto.c&lang=en#line-170)

  Source: [liquid.h:7707](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7707) · [LMX adapter: audio.lm2:30162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30162) · [liquid.h:7792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7792) · [LMX adapter: audio.lm2:30162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30162)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5e25144eab215c52).

  <a id="reading-method-capi_5e25144eab215c52"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\symtrack_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L30197)

  Reset symtrack internal state

  **Call shape [`symtrack_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L30197):**

  ```lm2
  audio.dsp\liquid_dsp\symtrack_cccf_reset(input__q)
  ```

  **C implementation:** [symtrack.proto.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymtrack.proto.c&lang=en#line-194)

  Source: [liquid.h:7710](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7710) · [LMX adapter: audio.lm2:30162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30162) · [liquid.h:7792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7792) · [LMX adapter: audio.lm2:30162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30162)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6e84ea6524921331).

  <a id="reading-method-capi_6e84ea6524921331"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\symtrack_cccf_set_bandwidth`](../../docs/core_catalog/bindings/audio.lm2#L23960)

  Set symtrack internal bandwidth

  **Call shape [`symtrack_cccf_set_bandwidth`](../../docs/core_catalog/bindings/audio.lm2#L23960):**

  ```lm2
  audio.dsp\liquid_dsp\symtrack_cccf_set_bandwidth(input__q input__bw)
  ```

  **C implementation:** [symtrack.proto.c:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymtrack.proto.c&lang=en#line-256)

  Source: [liquid.h:7737](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7737) · [LMX adapter: audio.lm2:23952](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23952) · [liquid.h:7792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7792) · [LMX adapter: audio.lm2:23952](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23952)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_239d926b047aecdf).

  <a id="reading-method-capi_239d926b047aecdf"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\symtrack_cccf_set_eq_cm`](../../docs/core_catalog/bindings/audio.lm2#L30204)

  Set symtrack equalization strategy to constant modulus (default)

  **Call shape [`symtrack_cccf_set_eq_cm`](../../docs/core_catalog/bindings/audio.lm2#L30204):**

  ```lm2
  audio.dsp\liquid_dsp\symtrack_cccf_set_eq_cm(input__q)
  ```

  **C implementation:** [symtrack.proto.c:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymtrack.proto.c&lang=en#line-306)

  Source: [liquid.h:7755](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7755) · [LMX adapter: audio.lm2:30162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30162) · [liquid.h:7792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7792) · [LMX adapter: audio.lm2:30162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30162)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b308517de9d115ab).

  <a id="reading-method-capi_b308517de9d115ab"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\symtrack_cccf_set_eq_dd`](../../docs/core_catalog/bindings/audio.lm2#L30211)

  Set symtrack equalization strategy to decision directed

  **Call shape [`symtrack_cccf_set_eq_dd`](../../docs/core_catalog/bindings/audio.lm2#L30211):**

  ```lm2
  audio.dsp\liquid_dsp\symtrack_cccf_set_eq_dd(input__q)
  ```

  **C implementation:** [symtrack.proto.c:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymtrack.proto.c&lang=en#line-313)

  Source: [liquid.h:7758](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7758) · [LMX adapter: audio.lm2:30162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30162) · [liquid.h:7792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7792) · [LMX adapter: audio.lm2:30162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30162)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_8f454fc2eda98aaf).

  <a id="reading-method-capi_8f454fc2eda98aaf"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\symtrack_cccf_set_eq_off`](../../docs/core_catalog/bindings/audio.lm2#L30218)

  Disable symtrack equalization

  **Call shape [`symtrack_cccf_set_eq_off`](../../docs/core_catalog/bindings/audio.lm2#L30218):**

  ```lm2
  audio.dsp\liquid_dsp\symtrack_cccf_set_eq_off(input__q)
  ```

  **C implementation:** [symtrack.proto.c:320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymtrack.proto.c&lang=en#line-320)

  Source: [liquid.h:7761](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7761) · [LMX adapter: audio.lm2:30162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30162) · [liquid.h:7792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7792) · [LMX adapter: audio.lm2:30162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30162)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6d016bce7e8bf763).

  <a id="reading-method-capi_6d016bce7e8bf763"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\symtrack_cccf_set_modscheme`](../../docs/core_catalog/bindings/audio.lm2#L23997)

  Set symtrack modulation scheme

  **Call shape [`symtrack_cccf_set_modscheme`](../../docs/core_catalog/bindings/audio.lm2#L23997):**

  ```lm2
  audio.dsp\liquid_dsp\symtrack_cccf_set_modscheme(input__q input__ms)
  ```

  **C implementation:** [symtrack.proto.c:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymtrack.proto.c&lang=en#line-240)

  Source: [liquid.h:7728](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7728) · [LMX adapter: audio.lm2:23989](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23989) · [liquid.h:7792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7792) · [LMX adapter: audio.lm2:23989](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23989)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9c235ae11dd7bdf6).

  <a id="reading-method-capi_9c235ae11dd7bdf6"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\symtrack_rrrf_adjust_frequency`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_013eedb0f79a86bb)

  Adjust internal NCO by requested frequency

  **Call form `symtrack_rrrf_adjust_frequency`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

  Source: [liquid.h:7743](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7743) · [LMX description: acoustic_liquid_dsp.lmx:2761](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-2761) · [liquid.h:7786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7786) · [LMX description: acoustic_liquid_dsp.lmx:2761](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-2761)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_013eedb0f79a86bb).

  <a id="reading-method-capi_013eedb0f79a86bb"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\symtrack_rrrf_adjust_phase`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2c540e890fb3a738)

  Adjust internal NCO by requested phase

  **Call form `symtrack_rrrf_adjust_phase`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

  Source: [liquid.h:7749](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7749) · [LMX description: acoustic_liquid_dsp.lmx:2762](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-2762) · [liquid.h:7786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7786) · [LMX description: acoustic_liquid_dsp.lmx:2762](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-2762)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2c540e890fb3a738).

  <a id="reading-method-capi_2c540e890fb3a738"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\symtrack_rrrf_create`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b1b5ec780ece677c)

  Create symtrack object, specifying parameters for operation

  **Call form `symtrack_rrrf_create`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

  Source: [liquid.h:7683](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7683) · [LMX description: acoustic_liquid_dsp.lmx:2763](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-2763) · [liquid.h:7786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7786) · [LMX description: acoustic_liquid_dsp.lmx:2763](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-2763)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b1b5ec780ece677c).

  <a id="reading-method-capi_b1b5ec780ece677c"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\symtrack_rrrf_create_default`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f190add9301b3fa2)

  **Call form `symtrack_rrrf_create_default`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build; C99 f() does not establish the argument contract

  Source: [liquid.h:7786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7786) · [LMX description: acoustic_liquid_dsp.lmx:2764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-2764)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f190add9301b3fa2).

  <a id="reading-method-capi_f190add9301b3fa2"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\symtrack_rrrf_destroy`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_03c689bd644b2f4e)

  Destroy symtrack object, freeing all internal memory

  **Call form `symtrack_rrrf_destroy`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

  Source: [liquid.h:7704](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7704) · [LMX description: acoustic_liquid_dsp.lmx:2765](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-2765) · [liquid.h:7786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7786) · [LMX description: acoustic_liquid_dsp.lmx:2765](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-2765)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_03c689bd644b2f4e).

  <a id="reading-method-capi_03c689bd644b2f4e"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\symtrack_rrrf_execute`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f228807633edba96)

  Execute synchronizer on single input sample

  **Call form `symtrack_rrrf_execute`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

  Source: [liquid.h:7764](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7764) · [LMX description: acoustic_liquid_dsp.lmx:2766](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-2766) · [liquid.h:7786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7786) · [LMX description: acoustic_liquid_dsp.lmx:2766](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-2766)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f228807633edba96).

  <a id="reading-method-capi_f228807633edba96"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\symtrack_rrrf_execute_block`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_32d68101cf100a11)

  execute synchronizer on input data array

  **Call form `symtrack_rrrf_execute_block`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

  Source: [liquid.h:7774](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7774) · [LMX description: acoustic_liquid_dsp.lmx:2767](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-2767) · [liquid.h:7786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7786) · [LMX description: acoustic_liquid_dsp.lmx:2767](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-2767)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_32d68101cf100a11).

  <a id="reading-method-capi_32d68101cf100a11"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\symtrack_rrrf_get_bandwidth`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_dfa33606af8d558f)

  Get symtrack internal bandwidth

  **Call form `symtrack_rrrf_get_bandwidth`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

  Source: [liquid.h:7734](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7734) · [LMX description: acoustic_liquid_dsp.lmx:2768](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-2768) · [liquid.h:7786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7786) · [LMX description: acoustic_liquid_dsp.lmx:2768](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-2768)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_dfa33606af8d558f).

  <a id="reading-method-capi_dfa33606af8d558f"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\symtrack_rrrf_get_beta`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_eec915961345aa5c)

  Get symtrack filter excess bandwidth factor

  **Call form `symtrack_rrrf_get_beta`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

  Source: [liquid.h:7722](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7722) · [LMX description: acoustic_liquid_dsp.lmx:2769](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-2769) · [liquid.h:7786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7786) · [LMX description: acoustic_liquid_dsp.lmx:2769](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-2769)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_eec915961345aa5c).

  <a id="reading-method-capi_eec915961345aa5c"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\symtrack_rrrf_get_ftype`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c035ff596806c80f)

  Get symtrack filter type

  **Call form `symtrack_rrrf_get_ftype`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

  Source: [liquid.h:7713](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7713) · [LMX description: acoustic_liquid_dsp.lmx:2770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-2770) · [liquid.h:7786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7786) · [LMX description: acoustic_liquid_dsp.lmx:2770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-2770)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c035ff596806c80f).

  <a id="reading-method-capi_c035ff596806c80f"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\symtrack_rrrf_get_k`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0aaf2048b5696631)

  Get symtrack samples per symbol

  **Call form `symtrack_rrrf_get_k`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

  Source: [liquid.h:7716](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7716) · [LMX description: acoustic_liquid_dsp.lmx:2771](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-2771) · [liquid.h:7786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7786) · [LMX description: acoustic_liquid_dsp.lmx:2771](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-2771)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0aaf2048b5696631).

  <a id="reading-method-capi_0aaf2048b5696631"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\symtrack_rrrf_get_m`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_645f6a76d355f107)

  Get symtrack filter semi-length [symbols]

  **Call form `symtrack_rrrf_get_m`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

  Source: [liquid.h:7719](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7719) · [LMX description: acoustic_liquid_dsp.lmx:2772](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-2772) · [liquid.h:7786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7786) · [LMX description: acoustic_liquid_dsp.lmx:2772](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-2772)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_645f6a76d355f107).

  <a id="reading-method-capi_645f6a76d355f107"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\symtrack_rrrf_get_modscheme`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_460c4778e9c95902)

  Get symtrack modulation scheme

  **Call form `symtrack_rrrf_get_modscheme`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

  Source: [liquid.h:7725](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7725) · [LMX description: acoustic_liquid_dsp.lmx:2773](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-2773) · [liquid.h:7786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7786) · [LMX description: acoustic_liquid_dsp.lmx:2773](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-2773)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_460c4778e9c95902).

  <a id="reading-method-capi_460c4778e9c95902"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\symtrack_rrrf_print`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e889bd8411cbb7a0)

  Print symtrack object's parameters

  **Call form `symtrack_rrrf_print`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

  Source: [liquid.h:7707](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7707) · [LMX description: acoustic_liquid_dsp.lmx:2774](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-2774) · [liquid.h:7786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7786) · [LMX description: acoustic_liquid_dsp.lmx:2774](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-2774)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e889bd8411cbb7a0).

  <a id="reading-method-capi_e889bd8411cbb7a0"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\symtrack_rrrf_reset`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f3baf8bfc919497e)

  Reset symtrack internal state

  **Call form `symtrack_rrrf_reset`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

  Source: [liquid.h:7710](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7710) · [LMX description: acoustic_liquid_dsp.lmx:2775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-2775) · [liquid.h:7786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7786) · [LMX description: acoustic_liquid_dsp.lmx:2775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-2775)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f3baf8bfc919497e).

  <a id="reading-method-capi_f3baf8bfc919497e"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\symtrack_rrrf_set_bandwidth`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4744ad802839fb0b)

  Set symtrack internal bandwidth

  **Call form `symtrack_rrrf_set_bandwidth`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

  Source: [liquid.h:7737](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7737) · [LMX description: acoustic_liquid_dsp.lmx:2776](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-2776) · [liquid.h:7786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7786) · [LMX description: acoustic_liquid_dsp.lmx:2776](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-2776)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4744ad802839fb0b).

  <a id="reading-method-capi_4744ad802839fb0b"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\symtrack_rrrf_set_eq_cm`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5f9fe4faab3eb300)

  Set symtrack equalization strategy to constant modulus (default)

  **Call form `symtrack_rrrf_set_eq_cm`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

  Source: [liquid.h:7755](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7755) · [LMX description: acoustic_liquid_dsp.lmx:2777](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-2777) · [liquid.h:7786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7786) · [LMX description: acoustic_liquid_dsp.lmx:2777](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-2777)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5f9fe4faab3eb300).

  <a id="reading-method-capi_5f9fe4faab3eb300"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\symtrack_rrrf_set_eq_dd`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_04187354ecb3ee8a)

  Set symtrack equalization strategy to decision directed

  **Call form `symtrack_rrrf_set_eq_dd`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

  Source: [liquid.h:7758](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7758) · [LMX description: acoustic_liquid_dsp.lmx:2778](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-2778) · [liquid.h:7786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7786) · [LMX description: acoustic_liquid_dsp.lmx:2778](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-2778)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_04187354ecb3ee8a).

  <a id="reading-method-capi_04187354ecb3ee8a"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\symtrack_rrrf_set_eq_off`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3d53b22cc449aad5)

  Disable symtrack equalization

  **Call form `symtrack_rrrf_set_eq_off`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

  Source: [liquid.h:7761](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7761) · [LMX description: acoustic_liquid_dsp.lmx:2779](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-2779) · [liquid.h:7786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7786) · [LMX description: acoustic_liquid_dsp.lmx:2779](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-2779)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3d53b22cc449aad5).

  <a id="reading-method-capi_3d53b22cc449aad5"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\symtrack_rrrf_set_modscheme`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2bf56faadc73a478)

  Set symtrack modulation scheme

  **Call form `symtrack_rrrf_set_modscheme`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

  Source: [liquid.h:7728](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7728) · [LMX description: acoustic_liquid_dsp.lmx:2780](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-2780) · [liquid.h:7786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7786) · [LMX description: acoustic_liquid_dsp.lmx:2780](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-2780)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2bf56faadc73a478).

  <a id="reading-method-capi_2bf56faadc73a478"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

[All operator groups](../operators.en.md) · [Signal processing](audio-dsp.en.md)
