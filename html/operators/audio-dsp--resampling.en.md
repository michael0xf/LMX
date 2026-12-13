# Resampling

Resampling — the liquid-dsp library.

[All operator groups](../operators.en.md) · [Signal processing](audio-dsp.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `audio\dsp`.

Resampling changes sample rate. Interpolation increases the sample count, decimation decreases it, and a rational resampler uses a ratio of two integers. For arbitrary ratios, use the actual number of output samples produced.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| liquid-dsp | [Help](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lm2) · [Example](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#example) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L4768) | Streaming filters, modulation, resampling and signal-processing primitives. |

<a id="purpose-resampling"></a>
## Resampling

Change sample rate through interpolation and decimation.


<a id="family-dsp-dds"></a>
### DDS synthesis and frequency translation

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_x`, `_y` | The DDS decimator takes `2^num_stages` samples and writes one; the interpolator takes one and writes `2^num_stages`. |

- [`audio\dsp\dds_cccf_decim_execute`](../../docs/core_catalog/bindings/audio.lm2#L12157)

  Run DDS object as decimator

  **Call shape [`dds_cccf_decim_execute`](../../docs/core_catalog/bindings/audio.lm2#L12157):**

  ```lm2
  audio\dsp\liquid_dsp\dds_cccf_decim_execute(input__q input__x input__y)
  ```

  **C implementation:** [dds.proto.c:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fdds.proto.c&lang=en#line-288)

  Source: [liquid.h:5421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5421) · [LMX adapter: audio.lm2:12147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12147) · [liquid.h:5437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5437) · [LMX adapter: audio.lm2:12147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12147)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_093a72c8e80d8d4d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5437 (liquid_dsp: dds_cccf_decim_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5437) · [LMX adapter: audio.lm2:12147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12147)

- [`audio\dsp\dds_cccf_get_delay_decim`](../../docs/core_catalog/bindings/audio.lm2#L6254)

  Get delay (samples) when running as decimator

  **Call shape [`dds_cccf_get_delay_decim`](../../docs/core_catalog/bindings/audio.lm2#L6254):**

  ```lm2
  audio\dsp\liquid_dsp\dds_cccf_get_delay_decim(input__q)
  ```

  <a id="worked-capi_2fcd4745ff27e16c"></a>
  **LMX example · `dds_cccf_get_delay_decim`**

  Measure how far the result of `dds_cccf_get_delay_decim` lies from `reference`.

  ```lm2
  float: observed := audio\dsp\liquid_dsp\dds_cccf_get_delay_decim(_q)
  float: difference := observed - reference
  ```

  The sign gives the direction. For 2.5 and 2 the difference is 0.5.

  **C implementation:** [dds.proto.c:273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fdds.proto.c&lang=en#line-273)

  Source: [liquid.h:5418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5418) · [LMX adapter: audio.lm2:6248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6248) · [liquid.h:5437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5437) · [LMX adapter: audio.lm2:6248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6248)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2fcd4745ff27e16c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5437 (liquid_dsp: dds_cccf_get_delay_decim)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5437) · [LMX adapter: audio.lm2:6248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6248)

- [`audio\dsp\dds_cccf_get_delay_interp`](../../docs/core_catalog/bindings/audio.lm2#L6286)

  Get delay (samples) when running as interpolator

  **Call shape [`dds_cccf_get_delay_interp`](../../docs/core_catalog/bindings/audio.lm2#L6286):**

  ```lm2
  audio\dsp\liquid_dsp\dds_cccf_get_delay_interp(input__q)
  ```

  **C implementation:** [dds.proto.c:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fdds.proto.c&lang=en#line-262)

  Source: [liquid.h:5415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5415) · [LMX adapter: audio.lm2:6280](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6280) · [liquid.h:5437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5437) · [LMX adapter: audio.lm2:6280](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6280)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1b83471513bfbbde).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5437 (liquid_dsp: dds_cccf_get_delay_interp)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5437) · [LMX adapter: audio.lm2:6280](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6280)

- [`audio\dsp\dds_cccf_interp_execute`](../../docs/core_catalog/bindings/audio.lm2#L12129)

  Run DDS object as interpolator

  **Call shape [`dds_cccf_interp_execute`](../../docs/core_catalog/bindings/audio.lm2#L12129):**

  ```lm2
  audio\dsp\liquid_dsp\dds_cccf_interp_execute(input__q input__x input__y)
  ```

  **C implementation:** [dds.proto.c:333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fdds.proto.c&lang=en#line-333)

  Source: [liquid.h:5429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5429) · [LMX adapter: audio.lm2:12119](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12119) · [liquid.h:5437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5437) · [LMX adapter: audio.lm2:12119](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12119)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_af1c32c83d3c1d74).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5437 (liquid_dsp: dds_cccf_interp_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5437) · [LMX adapter: audio.lm2:12119](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12119)

<a id="family-dsp-equalizer"></a>
### Adaptive equalizers

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_x`, `_y`, `_k` | The equalizer takes `_k` input samples, advances its history and writes one output `_y`. |

- [`audio\dsp\eqlms_cccf_decim_execute`](../../docs/core_catalog/bindings/audio.lm2#L12683)

  Execute equalizer as decimator

  **Call shape [`eqlms_cccf_decim_execute`](../../docs/core_catalog/bindings/audio.lm2#L12683):**

  ```lm2
  audio\dsp\liquid_dsp\eqlms_cccf_decim_execute(input__q input__x input__y input__k)
  ```

  <a id="worked-capi_0f4a7b6c6528289d"></a>
  **LMX example · `eqlms_cccf_decim_execute`**

  Compare the result of `eqlms_cccf_decim_execute` with a reference value `expected` of the same type.

  ```lm2
  int: observed := audio\dsp\liquid_dsp\eqlms_cccf_decim_execute(_q _x _y _k)
  int: matches := observed = expected
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  **C implementation:** [eqlms.proto.c:354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=en#line-354)

  Source: [liquid.h:1544](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1544) · [LMX adapter: audio.lm2:12671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12671) · [liquid.h:1597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1597) · [LMX adapter: audio.lm2:12671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12671)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0f4a7b6c6528289d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1597 (liquid_dsp: eqlms_cccf_decim_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1597) · [LMX adapter: audio.lm2:12671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12671)

- [`audio\dsp\eqlms_rrrf_decim_execute`](../../docs/core_catalog/bindings/audio.lm2#L12854)

  Execute equalizer as decimator

  **Call shape [`eqlms_rrrf_decim_execute`](../../docs/core_catalog/bindings/audio.lm2#L12854):**

  ```lm2
  audio\dsp\liquid_dsp\eqlms_rrrf_decim_execute(input__q input__x input__y input__k)
  ```

  **C implementation:** [eqlms.proto.c:354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=en#line-354)

  Source: [liquid.h:1544](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1544) · [LMX adapter: audio.lm2:12842](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12842) · [liquid.h:1596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1596) · [LMX adapter: audio.lm2:12842](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12842)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_04d8e8c463176d7c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1596 (liquid_dsp: eqlms_rrrf_decim_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1596) · [LMX adapter: audio.lm2:12842](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12842)

<a id="family-dsp-msresamp"></a>
### Multistage rate changes

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_r`, `_type`, `_num_stages` | Output/input rate ratio, or direction and number of stages with ratio `2^_num_stages`. |
| `_x`, `_nx`, `_y`, `_ny` | Input of `_nx` samples, output buffer and destination for actual output count `_ny`. |
| `_num_input` | Future input count used to calculate required output capacity. |
| `_fc`, `_f0`, `_as` | Frequency/bandwidth are normalized to sample rate; attenuation `_as`/`_As` and passband ripple `_ap` are in dB. |

- [`audio\dsp\msresamp2_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L28771)

  Copy object including all internal objects and state

  **Call shape [`msresamp2_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L28771):**

  ```lm2
  audio\dsp\liquid_dsp\msresamp2_cccf_copy(input__q)
  ```

  **C implementation:** [msresamp2.proto.c:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp2.proto.c&lang=en#line-166)

  Source: [liquid.h:5241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5241) · [LMX adapter: audio.lm2:28765](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28765) · [liquid.h:5285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5285) · [LMX adapter: audio.lm2:28765](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28765)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4b89e5379183ad62).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5285 (liquid_dsp: msresamp2_cccf_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5285) · [LMX adapter: audio.lm2:28765](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28765)

- [`audio\dsp\msresamp2_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L16917)

  Create multi-stage half-band resampler as either decimator or interpolator.

  **Call shape [`msresamp2_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L16917):**

  ```lm2
  audio\dsp\liquid_dsp\msresamp2_cccf_create(input__type input__num_stages input__fc input__f0 input__as)
  ```

  **C implementation:** [msresamp2.proto.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp2.proto.c&lang=en#line-83)

  Source: [liquid.h:5228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5228) · [LMX adapter: audio.lm2:16903](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16903) · [liquid.h:5285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5285) · [LMX adapter: audio.lm2:16903](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16903)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1d7abb291a9a3de9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5285 (liquid_dsp: msresamp2_cccf_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5285) · [LMX adapter: audio.lm2:16903](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16903)

- [`audio\dsp\msresamp2_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L28797)

  Destroy multi-stage half-band resampler, freeing all internal memory

  **Call shape [`msresamp2_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L28797):**

  ```lm2
  audio\dsp\liquid_dsp\msresamp2_cccf_destroy(input__q)
  ```

  **C implementation:** [msresamp2.proto.c:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp2.proto.c&lang=en#line-203)

  Source: [liquid.h:5244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5244) · [LMX adapter: audio.lm2:28791](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28791) · [liquid.h:5285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5285) · [LMX adapter: audio.lm2:28791](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28791)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c451cf72d68c8cca).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5285 (liquid_dsp: msresamp2_cccf_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5285) · [LMX adapter: audio.lm2:28791](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28791)

- [`audio\dsp\msresamp2_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L18425)

  Execute multi-stage resampler, M = 2^num_stages LIQUID_RESAMP_INTERP: input: 1, output: M LIQUID_RESAMP_DECIM: input: M, output: 1

  **Call shape [`msresamp2_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L18425):**

  ```lm2
  audio\dsp\liquid_dsp\msresamp2_cccf_execute(input__q input__x input__y)
  ```

  **C implementation:** [msresamp2.proto.c:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp2.proto.c&lang=en#line-327)

  Source: [liquid.h:5265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5265) · [LMX adapter: audio.lm2:18414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-18414) · [liquid.h:5285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5285) · [LMX adapter: audio.lm2:18414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-18414)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_169b100389d97e4a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5285 (liquid_dsp: msresamp2_cccf_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5285) · [LMX adapter: audio.lm2:18414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-18414)

- [`audio\dsp\msresamp2_cccf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L28781)

  Get group delay (number of output samples)

  **Call shape [`msresamp2_cccf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L28781):**

  ```lm2
  audio\dsp\liquid_dsp\msresamp2_cccf_get_delay(input__q)
  ```

  **C implementation:** [msresamp2.proto.c:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp2.proto.c&lang=en#line-293)

  Source: [liquid.h:5262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5262) · [LMX adapter: audio.lm2:28775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28775) · [liquid.h:5285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5285) · [LMX adapter: audio.lm2:28775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28775)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_67d40e5282a593b2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5285 (liquid_dsp: msresamp2_cccf_get_delay)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5285) · [LMX adapter: audio.lm2:28775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28775)

- [`audio\dsp\msresamp2_cccf_get_num_stages`](../../docs/core_catalog/bindings/audio.lm2#L28825)

  Get number of half-band resampling stages in object

  **Call shape [`msresamp2_cccf_get_num_stages`](../../docs/core_catalog/bindings/audio.lm2#L28825):**

  ```lm2
  audio\dsp\liquid_dsp\msresamp2_cccf_get_num_stages(input__q)
  ```

  **C implementation:** [msresamp2.proto.c:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp2.proto.c&lang=en#line-281)

  Source: [liquid.h:5256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5256) · [LMX adapter: audio.lm2:28819](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28819) · [liquid.h:5285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5285) · [LMX adapter: audio.lm2:28819](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28819)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_bba7c46a01ce509e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5285 (liquid_dsp: msresamp2_cccf_get_num_stages)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5285) · [LMX adapter: audio.lm2:28819](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28819)

- [`audio\dsp\msresamp2_cccf_get_rate`](../../docs/core_catalog/bindings/audio.lm2#L28787)

  Get multi-stage half-band resampling rate

  **Call shape [`msresamp2_cccf_get_rate`](../../docs/core_catalog/bindings/audio.lm2#L28787):**

  ```lm2
  audio\dsp\liquid_dsp\msresamp2_cccf_get_rate(input__q)
  ```

  **C implementation:** [msresamp2.proto.c:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp2.proto.c&lang=en#line-275)

  Source: [liquid.h:5253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5253) · [LMX adapter: audio.lm2:28775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28775) · [liquid.h:5285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5285) · [LMX adapter: audio.lm2:28775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28775)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b4a60785aab4c26d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5285 (liquid_dsp: msresamp2_cccf_get_rate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5285) · [LMX adapter: audio.lm2:28775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28775)

- [`audio\dsp\msresamp2_cccf_get_type`](../../docs/core_catalog/bindings/audio.lm2#L28803)

  Get resampling type (LIQUID_RESAMP_DECIM, LIQUID_RESAMP_INTERP)

  **Call shape [`msresamp2_cccf_get_type`](../../docs/core_catalog/bindings/audio.lm2#L28803):**

  ```lm2
  audio\dsp\liquid_dsp\msresamp2_cccf_get_type(input__q)
  ```

  **C implementation:** [msresamp2.proto.c:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp2.proto.c&lang=en#line-287)

  Source: [liquid.h:5259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5259) · [LMX adapter: audio.lm2:28791](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28791) · [liquid.h:5285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5285) · [LMX adapter: audio.lm2:28791](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28791)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_89cacec65e633c15).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5285 (liquid_dsp: msresamp2_cccf_get_type)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5285) · [LMX adapter: audio.lm2:28791](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28791)

- [`audio\dsp\msresamp2_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L28809)

  Print msresamp object internals to stdout

  **Call shape [`msresamp2_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L28809):**

  ```lm2
  audio\dsp\liquid_dsp\msresamp2_cccf_print(input__q)
  ```

  **C implementation:** [msresamp2.proto.c:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp2.proto.c&lang=en#line-229)

  Source: [liquid.h:5247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5247) · [LMX adapter: audio.lm2:28791](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28791) · [liquid.h:5285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5285) · [LMX adapter: audio.lm2:28791](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28791)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5224dfcb1270c652).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5285 (liquid_dsp: msresamp2_cccf_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5285) · [LMX adapter: audio.lm2:28791](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28791)

- [`audio\dsp\msresamp2_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L28815)

  Reset msresamp object internal state

  **Call shape [`msresamp2_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L28815):**

  ```lm2
  audio\dsp\liquid_dsp\msresamp2_cccf_reset(input__q)
  ```

  **C implementation:** [msresamp2.proto.c:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp2.proto.c&lang=en#line-260)

  Source: [liquid.h:5250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5250) · [LMX adapter: audio.lm2:28791](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28791) · [liquid.h:5285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5285) · [LMX adapter: audio.lm2:28791](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28791)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b4e74262ead2e052).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5285 (liquid_dsp: msresamp2_cccf_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5285) · [LMX adapter: audio.lm2:28791](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28791)

- [`audio\dsp\msresamp2_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L28846)

  Copy object including all internal objects and state

  **Call shape [`msresamp2_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L28846):**

  ```lm2
  audio\dsp\liquid_dsp\msresamp2_crcf_copy(input__q)
  ```

  **C implementation:** [msresamp2.proto.c:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp2.proto.c&lang=en#line-166)

  Source: [liquid.h:5241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5241) · [LMX adapter: audio.lm2:28840](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28840) · [liquid.h:5280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5280) · [LMX adapter: audio.lm2:28840](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28840)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b6f651786145334d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5280 (liquid_dsp: msresamp2_crcf_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5280) · [LMX adapter: audio.lm2:28840](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28840)

- [`audio\dsp\msresamp2_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L16935)

  Create multi-stage half-band resampler as either decimator or interpolator.

  **Call shape [`msresamp2_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L16935):**

  ```lm2
  audio\dsp\liquid_dsp\msresamp2_crcf_create(input__type input__num_stages input__fc input__f0 input__as)
  ```

  **C implementation:** [msresamp2.proto.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp2.proto.c&lang=en#line-83)

  Source: [liquid.h:5228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5228) · [LMX adapter: audio.lm2:16921](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16921) · [liquid.h:5280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5280) · [LMX adapter: audio.lm2:16921](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16921)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_18d18b289af24553).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5280 (liquid_dsp: msresamp2_crcf_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5280) · [LMX adapter: audio.lm2:16921](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16921)

- [`audio\dsp\msresamp2_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L28872)

  Destroy multi-stage half-band resampler, freeing all internal memory

  **Call shape [`msresamp2_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L28872):**

  ```lm2
  audio\dsp\liquid_dsp\msresamp2_crcf_destroy(input__q)
  ```

  **C implementation:** [msresamp2.proto.c:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp2.proto.c&lang=en#line-203)

  Source: [liquid.h:5244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5244) · [LMX adapter: audio.lm2:28866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28866) · [liquid.h:5280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5280) · [LMX adapter: audio.lm2:28866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28866)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0e43df49cbdcf504).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5280 (liquid_dsp: msresamp2_crcf_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5280) · [LMX adapter: audio.lm2:28866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28866)

- [`audio\dsp\msresamp2_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L18441)

  Execute multi-stage resampler, M = 2^num_stages LIQUID_RESAMP_INTERP: input: 1, output: M LIQUID_RESAMP_DECIM: input: M, output: 1

  **Call shape [`msresamp2_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L18441):**

  ```lm2
  audio\dsp\liquid_dsp\msresamp2_crcf_execute(input__q input__x input__y)
  ```

  **C implementation:** [msresamp2.proto.c:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp2.proto.c&lang=en#line-327)

  Source: [liquid.h:5265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5265) · [LMX adapter: audio.lm2:18430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-18430) · [liquid.h:5280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5280) · [LMX adapter: audio.lm2:18430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-18430)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2856e364806d25c4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5280 (liquid_dsp: msresamp2_crcf_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5280) · [LMX adapter: audio.lm2:18430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-18430)

- [`audio\dsp\msresamp2_crcf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L28856)

  Get group delay (number of output samples)

  **Call shape [`msresamp2_crcf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L28856):**

  ```lm2
  audio\dsp\liquid_dsp\msresamp2_crcf_get_delay(input__q)
  ```

  **C implementation:** [msresamp2.proto.c:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp2.proto.c&lang=en#line-293)

  Source: [liquid.h:5262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5262) · [LMX adapter: audio.lm2:28850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28850) · [liquid.h:5280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5280) · [LMX adapter: audio.lm2:28850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28850)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ace094bbffe8ce7b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5280 (liquid_dsp: msresamp2_crcf_get_delay)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5280) · [LMX adapter: audio.lm2:28850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28850)

- [`audio\dsp\msresamp2_crcf_get_num_stages`](../../docs/core_catalog/bindings/audio.lm2#L28900)

  Get number of half-band resampling stages in object

  **Call shape [`msresamp2_crcf_get_num_stages`](../../docs/core_catalog/bindings/audio.lm2#L28900):**

  ```lm2
  audio\dsp\liquid_dsp\msresamp2_crcf_get_num_stages(input__q)
  ```

  **C implementation:** [msresamp2.proto.c:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp2.proto.c&lang=en#line-281)

  Source: [liquid.h:5256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5256) · [LMX adapter: audio.lm2:28894](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28894) · [liquid.h:5280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5280) · [LMX adapter: audio.lm2:28894](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28894)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_440292606a324f00).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5280 (liquid_dsp: msresamp2_crcf_get_num_stages)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5280) · [LMX adapter: audio.lm2:28894](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28894)

- [`audio\dsp\msresamp2_crcf_get_rate`](../../docs/core_catalog/bindings/audio.lm2#L28862)

  Get multi-stage half-band resampling rate

  **Call shape [`msresamp2_crcf_get_rate`](../../docs/core_catalog/bindings/audio.lm2#L28862):**

  ```lm2
  audio\dsp\liquid_dsp\msresamp2_crcf_get_rate(input__q)
  ```

  **C implementation:** [msresamp2.proto.c:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp2.proto.c&lang=en#line-275)

  Source: [liquid.h:5253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5253) · [LMX adapter: audio.lm2:28850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28850) · [liquid.h:5280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5280) · [LMX adapter: audio.lm2:28850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28850)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_397bcb415fb25fcd).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5280 (liquid_dsp: msresamp2_crcf_get_rate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5280) · [LMX adapter: audio.lm2:28850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28850)

- [`audio\dsp\msresamp2_crcf_get_type`](../../docs/core_catalog/bindings/audio.lm2#L28878)

  Get resampling type (LIQUID_RESAMP_DECIM, LIQUID_RESAMP_INTERP)

  **Call shape [`msresamp2_crcf_get_type`](../../docs/core_catalog/bindings/audio.lm2#L28878):**

  ```lm2
  audio\dsp\liquid_dsp\msresamp2_crcf_get_type(input__q)
  ```

  **C implementation:** [msresamp2.proto.c:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp2.proto.c&lang=en#line-287)

  Source: [liquid.h:5259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5259) · [LMX adapter: audio.lm2:28866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28866) · [liquid.h:5280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5280) · [LMX adapter: audio.lm2:28866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28866)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d8c0593a000ce20f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5280 (liquid_dsp: msresamp2_crcf_get_type)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5280) · [LMX adapter: audio.lm2:28866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28866)

- [`audio\dsp\msresamp2_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L28884)

  Print msresamp object internals to stdout

  **Call shape [`msresamp2_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L28884):**

  ```lm2
  audio\dsp\liquid_dsp\msresamp2_crcf_print(input__q)
  ```

  **C implementation:** [msresamp2.proto.c:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp2.proto.c&lang=en#line-229)

  Source: [liquid.h:5247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5247) · [LMX adapter: audio.lm2:28866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28866) · [liquid.h:5280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5280) · [LMX adapter: audio.lm2:28866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28866)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e1bc20cd6113a874).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5280 (liquid_dsp: msresamp2_crcf_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5280) · [LMX adapter: audio.lm2:28866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28866)

- [`audio\dsp\msresamp2_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L28890)

  Reset msresamp object internal state

  **Call shape [`msresamp2_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L28890):**

  ```lm2
  audio\dsp\liquid_dsp\msresamp2_crcf_reset(input__q)
  ```

  **C implementation:** [msresamp2.proto.c:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp2.proto.c&lang=en#line-260)

  Source: [liquid.h:5250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5250) · [LMX adapter: audio.lm2:28866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28866) · [liquid.h:5280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5280) · [LMX adapter: audio.lm2:28866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28866)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4e9af44b37bbbbf5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5280 (liquid_dsp: msresamp2_crcf_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5280) · [LMX adapter: audio.lm2:28866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28866)

- [`audio\dsp\msresamp2_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L28921)

  Copy object including all internal objects and state

  **Call shape [`msresamp2_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L28921):**

  ```lm2
  audio\dsp\liquid_dsp\msresamp2_rrrf_copy(input__q)
  ```

  **C implementation:** [msresamp2.proto.c:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp2.proto.c&lang=en#line-166)

  Source: [liquid.h:5241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5241) · [LMX adapter: audio.lm2:28915](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28915) · [liquid.h:5275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5275) · [LMX adapter: audio.lm2:28915](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28915)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_52ba4f7682233ace).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5275 (liquid_dsp: msresamp2_rrrf_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5275) · [LMX adapter: audio.lm2:28915](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28915)

- [`audio\dsp\msresamp2_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L16953)

  Create multi-stage half-band resampler as either decimator or interpolator.

  **Call shape [`msresamp2_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L16953):**

  ```lm2
  audio\dsp\liquid_dsp\msresamp2_rrrf_create(input__type input__num_stages input__fc input__f0 input__as)
  ```

  **C implementation:** [msresamp2.proto.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp2.proto.c&lang=en#line-83)

  Source: [liquid.h:5228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5228) · [LMX adapter: audio.lm2:16939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16939) · [liquid.h:5275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5275) · [LMX adapter: audio.lm2:16939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16939)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_dee35009e32a16a4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5275 (liquid_dsp: msresamp2_rrrf_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5275) · [LMX adapter: audio.lm2:16939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16939)

- [`audio\dsp\msresamp2_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L28947)

  Destroy multi-stage half-band resampler, freeing all internal memory

  **Call shape [`msresamp2_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L28947):**

  ```lm2
  audio\dsp\liquid_dsp\msresamp2_rrrf_destroy(input__q)
  ```

  **C implementation:** [msresamp2.proto.c:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp2.proto.c&lang=en#line-203)

  Source: [liquid.h:5244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5244) · [LMX adapter: audio.lm2:28941](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28941) · [liquid.h:5275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5275) · [LMX adapter: audio.lm2:28941](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28941)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_8f3f6f0507cb2d14).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5275 (liquid_dsp: msresamp2_rrrf_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5275) · [LMX adapter: audio.lm2:28941](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28941)

- [`audio\dsp\msresamp2_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L18457)

  Execute multi-stage resampler, M = 2^num_stages LIQUID_RESAMP_INTERP: input: 1, output: M LIQUID_RESAMP_DECIM: input: M, output: 1

  **Call shape [`msresamp2_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L18457):**

  ```lm2
  audio\dsp\liquid_dsp\msresamp2_rrrf_execute(input__q input__x input__y)
  ```

  **C implementation:** [msresamp2.proto.c:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp2.proto.c&lang=en#line-327)

  Source: [liquid.h:5265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5265) · [LMX adapter: audio.lm2:18446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-18446) · [liquid.h:5275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5275) · [LMX adapter: audio.lm2:18446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-18446)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_8d6659e474892377).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5275 (liquid_dsp: msresamp2_rrrf_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5275) · [LMX adapter: audio.lm2:18446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-18446)

- [`audio\dsp\msresamp2_rrrf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L28931)

  Get group delay (number of output samples)

  **Call shape [`msresamp2_rrrf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L28931):**

  ```lm2
  audio\dsp\liquid_dsp\msresamp2_rrrf_get_delay(input__q)
  ```

  **C implementation:** [msresamp2.proto.c:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp2.proto.c&lang=en#line-293)

  Source: [liquid.h:5262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5262) · [LMX adapter: audio.lm2:28925](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28925) · [liquid.h:5275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5275) · [LMX adapter: audio.lm2:28925](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28925)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b0070a2ef334e8d9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5275 (liquid_dsp: msresamp2_rrrf_get_delay)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5275) · [LMX adapter: audio.lm2:28925](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28925)

- [`audio\dsp\msresamp2_rrrf_get_num_stages`](../../docs/core_catalog/bindings/audio.lm2#L28975)

  Get number of half-band resampling stages in object

  **Call shape [`msresamp2_rrrf_get_num_stages`](../../docs/core_catalog/bindings/audio.lm2#L28975):**

  ```lm2
  audio\dsp\liquid_dsp\msresamp2_rrrf_get_num_stages(input__q)
  ```

  **C implementation:** [msresamp2.proto.c:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp2.proto.c&lang=en#line-281)

  Source: [liquid.h:5256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5256) · [LMX adapter: audio.lm2:28969](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28969) · [liquid.h:5275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5275) · [LMX adapter: audio.lm2:28969](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28969)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_37e25009dfabb742).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5275 (liquid_dsp: msresamp2_rrrf_get_num_stages)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5275) · [LMX adapter: audio.lm2:28969](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28969)

- [`audio\dsp\msresamp2_rrrf_get_rate`](../../docs/core_catalog/bindings/audio.lm2#L28937)

  Get multi-stage half-band resampling rate

  **Call shape [`msresamp2_rrrf_get_rate`](../../docs/core_catalog/bindings/audio.lm2#L28937):**

  ```lm2
  audio\dsp\liquid_dsp\msresamp2_rrrf_get_rate(input__q)
  ```

  **C implementation:** [msresamp2.proto.c:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp2.proto.c&lang=en#line-275)

  Source: [liquid.h:5253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5253) · [LMX adapter: audio.lm2:28925](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28925) · [liquid.h:5275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5275) · [LMX adapter: audio.lm2:28925](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28925)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_61302de29d75c0ec).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5275 (liquid_dsp: msresamp2_rrrf_get_rate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5275) · [LMX adapter: audio.lm2:28925](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28925)

- [`audio\dsp\msresamp2_rrrf_get_type`](../../docs/core_catalog/bindings/audio.lm2#L28953)

  Get resampling type (LIQUID_RESAMP_DECIM, LIQUID_RESAMP_INTERP)

  **Call shape [`msresamp2_rrrf_get_type`](../../docs/core_catalog/bindings/audio.lm2#L28953):**

  ```lm2
  audio\dsp\liquid_dsp\msresamp2_rrrf_get_type(input__q)
  ```

  **C implementation:** [msresamp2.proto.c:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp2.proto.c&lang=en#line-287)

  Source: [liquid.h:5259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5259) · [LMX adapter: audio.lm2:28941](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28941) · [liquid.h:5275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5275) · [LMX adapter: audio.lm2:28941](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28941)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2b8a5b4c2183df7e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5275 (liquid_dsp: msresamp2_rrrf_get_type)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5275) · [LMX adapter: audio.lm2:28941](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28941)

- [`audio\dsp\msresamp2_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L28959)

  Print msresamp object internals to stdout

  **Call shape [`msresamp2_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L28959):**

  ```lm2
  audio\dsp\liquid_dsp\msresamp2_rrrf_print(input__q)
  ```

  **C implementation:** [msresamp2.proto.c:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp2.proto.c&lang=en#line-229)

  Source: [liquid.h:5247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5247) · [LMX adapter: audio.lm2:28941](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28941) · [liquid.h:5275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5275) · [LMX adapter: audio.lm2:28941](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28941)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4b88605b65b8ff78).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5275 (liquid_dsp: msresamp2_rrrf_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5275) · [LMX adapter: audio.lm2:28941](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28941)

- [`audio\dsp\msresamp2_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L28965)

  Reset msresamp object internal state

  **Call shape [`msresamp2_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L28965):**

  ```lm2
  audio\dsp\liquid_dsp\msresamp2_rrrf_reset(input__q)
  ```

  **C implementation:** [msresamp2.proto.c:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp2.proto.c&lang=en#line-260)

  Source: [liquid.h:5250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5250) · [LMX adapter: audio.lm2:28941](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28941) · [liquid.h:5275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5275) · [LMX adapter: audio.lm2:28941](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28941)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_35bcf0525c0c7227).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5275 (liquid_dsp: msresamp2_rrrf_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5275) · [LMX adapter: audio.lm2:28941](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28941)

- [`audio\dsp\msresamp_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L28996)

  Copy object including all internal objects and state

  **Call shape [`msresamp_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L28996):**

  ```lm2
  audio\dsp\liquid_dsp\msresamp_cccf_copy(input__q)
  ```

  **C implementation:** [msresamp.proto.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp.proto.c&lang=en#line-148)

  Source: [liquid.h:5311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5311) · [LMX adapter: audio.lm2:28990](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28990) · [liquid.h:5362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5362) · [LMX adapter: audio.lm2:28990](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28990)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e9acb43e2dad0c17).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5362 (liquid_dsp: msresamp_cccf_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5362) · [LMX adapter: audio.lm2:28990](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28990)

- [`audio\dsp\msresamp_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L8707)

  Create multi-stage arbitrary resampler

  **Call shape [`msresamp_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L8707):**

  ```lm2
  audio\dsp\liquid_dsp\msresamp_cccf_create(input__r input__as)
  ```

  **C implementation:** [msresamp.proto.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp.proto.c&lang=en#line-83)

  Source: [liquid.h:5305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5305) · [LMX adapter: audio.lm2:8699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8699) · [liquid.h:5362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5362) · [LMX adapter: audio.lm2:8699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8699)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_df1e391e1dbbd765).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5362 (liquid_dsp: msresamp_cccf_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5362) · [LMX adapter: audio.lm2:8699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8699)

- [`audio\dsp\msresamp_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L29022)

  Destroy multi-stage arbitrary resampler

  **Call shape [`msresamp_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L29022):**

  ```lm2
  audio\dsp\liquid_dsp\msresamp_cccf_destroy(input__q)
  ```

  **C implementation:** [msresamp.proto.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp.proto.c&lang=en#line-171)

  Source: [liquid.h:5314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5314) · [LMX adapter: audio.lm2:29016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29016) · [liquid.h:5362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5362) · [LMX adapter: audio.lm2:29016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29016)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_500ccf5f3061c64a).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5362 (liquid_dsp: msresamp_cccf_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5362) · [LMX adapter: audio.lm2:29016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29016)

- [`audio\dsp\msresamp_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L18478)

  Execute multi-stage resampler on one or more input samples. The number of output samples depends upon the resampling rate and the number of input samples. In general it is good practice to allocate at least \( \lceil{ 1 + 2 r n_x \rceil} \) samples in the output array to avoid overflows.

  **Call shape [`msresamp_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L18478):**

  ```lm2
  audio\dsp\liquid_dsp\msresamp_cccf_execute(input__q input__x input__nx input__y input__ny)
  ```

  **C implementation:** [msresamp.proto.c:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp.proto.c&lang=en#line-314)

  Source: [liquid.h:5336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5336) · [LMX adapter: audio.lm2:18462](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-18462) · [liquid.h:5362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5362) · [LMX adapter: audio.lm2:18462](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-18462)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_eb4b4b28c0333f2c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5362 (liquid_dsp: msresamp_cccf_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5362) · [LMX adapter: audio.lm2:18462](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-18462)

- [`audio\dsp\msresamp_cccf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L29006)

  Get filter delay (output samples)

  **Call shape [`msresamp_cccf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L29006):**

  ```lm2
  audio\dsp\liquid_dsp\msresamp_cccf_get_delay(input__q)
  ```

  **C implementation:** [msresamp.proto.c:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp.proto.c&lang=en#line-257)

  Source: [liquid.h:5323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5323) · [LMX adapter: audio.lm2:29000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29000) · [liquid.h:5362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5362) · [LMX adapter: audio.lm2:29000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29000)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4e5f230fb32c2cbf).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5362 (liquid_dsp: msresamp_cccf_get_delay)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5362) · [LMX adapter: audio.lm2:29000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29000)

- [`audio\dsp\msresamp_cccf_get_num_output`](../../docs/core_catalog/bindings/audio.lm2#L18491)

  Get the number of output samples given current state and input buffer size.

  **Call shape [`msresamp_cccf_get_num_output`](../../docs/core_catalog/bindings/audio.lm2#L18491):**

  ```lm2
  audio\dsp\liquid_dsp\msresamp_cccf_get_num_output(input__q input__num_input)
  ```

  **C implementation:** [msresamp.proto.c:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp.proto.c&lang=en#line-290)

  Source: [liquid.h:5329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5329) · [LMX adapter: audio.lm2:18483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-18483) · [liquid.h:5362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5362) · [LMX adapter: audio.lm2:18483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-18483)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_90fefe9c533b6757).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5362 (liquid_dsp: msresamp_cccf_get_num_output)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5362) · [LMX adapter: audio.lm2:18483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-18483)

- [`audio\dsp\msresamp_cccf_get_rate`](../../docs/core_catalog/bindings/audio.lm2#L29012)

  get overall resampling rate

  **Call shape [`msresamp_cccf_get_rate`](../../docs/core_catalog/bindings/audio.lm2#L29012):**

  ```lm2
  audio\dsp\liquid_dsp\msresamp_cccf_get_rate(input__q)
  ```

  <a id="worked-capi_559d985c101e9381"></a>
  **LMX example · `msresamp_cccf_get_rate`**

  Measure how far the result of `msresamp_cccf_get_rate` lies from `reference`.

  ```lm2
  float: observed := audio\dsp\liquid_dsp\msresamp_cccf_get_rate(_q)
  float: difference := observed - reference
  ```

  The sign gives the direction. For 2.5 and 2 the difference is 0.5.

  **C implementation:** [msresamp.proto.c:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp.proto.c&lang=en#line-284)

  Source: [liquid.h:5326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5326) · [LMX adapter: audio.lm2:29000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29000) · [liquid.h:5362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5362) · [LMX adapter: audio.lm2:29000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29000)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_559d985c101e9381).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5362 (liquid_dsp: msresamp_cccf_get_rate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5362) · [LMX adapter: audio.lm2:29000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29000)

- [`audio\dsp\msresamp_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L29028)

  Print msresamp object internals to stdout

  **Call shape [`msresamp_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L29028):**

  ```lm2
  audio\dsp\liquid_dsp\msresamp_cccf_print(input__q)
  ```

  **C implementation:** [msresamp.proto.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp.proto.c&lang=en#line-188)

  Source: [liquid.h:5317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5317) · [LMX adapter: audio.lm2:29016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29016) · [liquid.h:5362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5362) · [LMX adapter: audio.lm2:29016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29016)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a0738ec3c3cf080c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5362 (liquid_dsp: msresamp_cccf_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5362) · [LMX adapter: audio.lm2:29016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29016)

- [`audio\dsp\msresamp_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L29034)

  Reset msresamp object internal state

  **Call shape [`msresamp_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L29034):**

  ```lm2
  audio\dsp\liquid_dsp\msresamp_cccf_reset(input__q)
  ```

  **C implementation:** [msresamp.proto.c:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp.proto.c&lang=en#line-241)

  Source: [liquid.h:5320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5320) · [LMX adapter: audio.lm2:29016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29016) · [liquid.h:5362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5362) · [LMX adapter: audio.lm2:29016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29016)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3d688b4bad8f353d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5362 (liquid_dsp: msresamp_cccf_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5362) · [LMX adapter: audio.lm2:29016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29016)

- [`audio\dsp\msresamp_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L29055)

  Copy object including all internal objects and state

  **Call shape [`msresamp_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L29055):**

  ```lm2
  audio\dsp\liquid_dsp\msresamp_crcf_copy(input__q)
  ```

  **C implementation:** [msresamp.proto.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp.proto.c&lang=en#line-148)

  Source: [liquid.h:5311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5311) · [LMX adapter: audio.lm2:29049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29049) · [liquid.h:5357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5357) · [LMX adapter: audio.lm2:29049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29049)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_19c109e3ebc0c2b7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5357 (liquid_dsp: msresamp_crcf_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5357) · [LMX adapter: audio.lm2:29049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29049)

- [`audio\dsp\msresamp_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L8719)

  Create multi-stage arbitrary resampler

  **Call shape [`msresamp_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L8719):**

  ```lm2
  audio\dsp\liquid_dsp\msresamp_crcf_create(input__r input__as)
  ```

  **C implementation:** [msresamp.proto.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp.proto.c&lang=en#line-83)

  Source: [liquid.h:5305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5305) · [LMX adapter: audio.lm2:8711](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8711) · [liquid.h:5357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5357) · [LMX adapter: audio.lm2:8711](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8711)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_22e86fb5cf970e09).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5357 (liquid_dsp: msresamp_crcf_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5357) · [LMX adapter: audio.lm2:8711](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8711)

- [`audio\dsp\msresamp_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L29081)

  Destroy multi-stage arbitrary resampler

  **Call shape [`msresamp_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L29081):**

  ```lm2
  audio\dsp\liquid_dsp\msresamp_crcf_destroy(input__q)
  ```

  **C implementation:** [msresamp.proto.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp.proto.c&lang=en#line-171)

  Source: [liquid.h:5314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5314) · [LMX adapter: audio.lm2:29075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29075) · [liquid.h:5357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5357) · [LMX adapter: audio.lm2:29075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29075)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2e62c70848a5382d).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5357 (liquid_dsp: msresamp_crcf_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5357) · [LMX adapter: audio.lm2:29075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29075)

- [`audio\dsp\msresamp_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L18512)

  Execute multi-stage resampler on one or more input samples. The number of output samples depends upon the resampling rate and the number of input samples. In general it is good practice to allocate at least \( \lceil{ 1 + 2 r n_x \rceil} \) samples in the output array to avoid overflows.

  **Call shape [`msresamp_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L18512):**

  ```lm2
  audio\dsp\liquid_dsp\msresamp_crcf_execute(input__q input__x input__nx input__y input__ny)
  ```

  **C implementation:** [msresamp.proto.c:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp.proto.c&lang=en#line-314)

  Source: [liquid.h:5336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5336) · [LMX adapter: audio.lm2:18496](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-18496) · [liquid.h:5357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5357) · [LMX adapter: audio.lm2:18496](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-18496)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3de7b102a89ab3b9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5357 (liquid_dsp: msresamp_crcf_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5357) · [LMX adapter: audio.lm2:18496](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-18496)

- [`audio\dsp\msresamp_crcf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L29065)

  Get filter delay (output samples)

  **Call shape [`msresamp_crcf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L29065):**

  ```lm2
  audio\dsp\liquid_dsp\msresamp_crcf_get_delay(input__q)
  ```

  **C implementation:** [msresamp.proto.c:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp.proto.c&lang=en#line-257)

  Source: [liquid.h:5323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5323) · [LMX adapter: audio.lm2:29059](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29059) · [liquid.h:5357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5357) · [LMX adapter: audio.lm2:29059](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29059)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d9df9a8353faea6f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5357 (liquid_dsp: msresamp_crcf_get_delay)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5357) · [LMX adapter: audio.lm2:29059](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29059)

- [`audio\dsp\msresamp_crcf_get_num_output`](../../docs/core_catalog/bindings/audio.lm2#L18525)

  Get the number of output samples given current state and input buffer size.

  **Call shape [`msresamp_crcf_get_num_output`](../../docs/core_catalog/bindings/audio.lm2#L18525):**

  ```lm2
  audio\dsp\liquid_dsp\msresamp_crcf_get_num_output(input__q input__num_input)
  ```

  **C implementation:** [msresamp.proto.c:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp.proto.c&lang=en#line-290)

  Source: [liquid.h:5329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5329) · [LMX adapter: audio.lm2:18517](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-18517) · [liquid.h:5357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5357) · [LMX adapter: audio.lm2:18517](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-18517)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_dde53d5271d4182e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5357 (liquid_dsp: msresamp_crcf_get_num_output)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5357) · [LMX adapter: audio.lm2:18517](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-18517)

- [`audio\dsp\msresamp_crcf_get_rate`](../../docs/core_catalog/bindings/audio.lm2#L29071)

  get overall resampling rate

  **Call shape [`msresamp_crcf_get_rate`](../../docs/core_catalog/bindings/audio.lm2#L29071):**

  ```lm2
  audio\dsp\liquid_dsp\msresamp_crcf_get_rate(input__q)
  ```

  **C implementation:** [msresamp.proto.c:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp.proto.c&lang=en#line-284)

  Source: [liquid.h:5326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5326) · [LMX adapter: audio.lm2:29059](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29059) · [liquid.h:5357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5357) · [LMX adapter: audio.lm2:29059](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29059)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f69fb1111f2430fd).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5357 (liquid_dsp: msresamp_crcf_get_rate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5357) · [LMX adapter: audio.lm2:29059](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29059)

- [`audio\dsp\msresamp_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L29087)

  Print msresamp object internals to stdout

  **Call shape [`msresamp_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L29087):**

  ```lm2
  audio\dsp\liquid_dsp\msresamp_crcf_print(input__q)
  ```

  **C implementation:** [msresamp.proto.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp.proto.c&lang=en#line-188)

  Source: [liquid.h:5317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5317) · [LMX adapter: audio.lm2:29075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29075) · [liquid.h:5357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5357) · [LMX adapter: audio.lm2:29075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29075)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0b16ffc979f9f4d6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5357 (liquid_dsp: msresamp_crcf_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5357) · [LMX adapter: audio.lm2:29075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29075)

- [`audio\dsp\msresamp_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L29093)

  Reset msresamp object internal state

  **Call shape [`msresamp_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L29093):**

  ```lm2
  audio\dsp\liquid_dsp\msresamp_crcf_reset(input__q)
  ```

  **C implementation:** [msresamp.proto.c:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp.proto.c&lang=en#line-241)

  Source: [liquid.h:5320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5320) · [LMX adapter: audio.lm2:29075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29075) · [liquid.h:5357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5357) · [LMX adapter: audio.lm2:29075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29075)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f83cbf38f17fbc69).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5357 (liquid_dsp: msresamp_crcf_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5357) · [LMX adapter: audio.lm2:29075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29075)

- [`audio\dsp\msresamp_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L29114)

  Copy object including all internal objects and state

  **Call shape [`msresamp_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L29114):**

  ```lm2
  audio\dsp\liquid_dsp\msresamp_rrrf_copy(input__q)
  ```

  **C implementation:** [msresamp.proto.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp.proto.c&lang=en#line-148)

  Source: [liquid.h:5311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5311) · [LMX adapter: audio.lm2:29108](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29108) · [liquid.h:5352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5352) · [LMX adapter: audio.lm2:29108](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29108)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_afd74ccfd4b2b777).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5352 (liquid_dsp: msresamp_rrrf_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5352) · [LMX adapter: audio.lm2:29108](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29108)

- [`audio\dsp\msresamp_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L8731)

  Create multi-stage arbitrary resampler

  **Call shape [`msresamp_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L8731):**

  ```lm2
  audio\dsp\liquid_dsp\msresamp_rrrf_create(input__r input__as)
  ```

  **C implementation:** [msresamp.proto.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp.proto.c&lang=en#line-83)

  Source: [liquid.h:5305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5305) · [LMX adapter: audio.lm2:8723](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8723) · [liquid.h:5352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5352) · [LMX adapter: audio.lm2:8723](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8723)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2d9cd7d8c5a1a028).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5352 (liquid_dsp: msresamp_rrrf_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5352) · [LMX adapter: audio.lm2:8723](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8723)

- [`audio\dsp\msresamp_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L29140)

  Destroy multi-stage arbitrary resampler

  **Call shape [`msresamp_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L29140):**

  ```lm2
  audio\dsp\liquid_dsp\msresamp_rrrf_destroy(input__q)
  ```

  **C implementation:** [msresamp.proto.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp.proto.c&lang=en#line-171)

  Source: [liquid.h:5314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5314) · [LMX adapter: audio.lm2:29134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29134) · [liquid.h:5352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5352) · [LMX adapter: audio.lm2:29134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29134)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a1ef4d9d03025b38).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5352 (liquid_dsp: msresamp_rrrf_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5352) · [LMX adapter: audio.lm2:29134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29134)

- [`audio\dsp\msresamp_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L18546)

  Execute multi-stage resampler on one or more input samples. The number of output samples depends upon the resampling rate and the number of input samples. In general it is good practice to allocate at least \( \lceil{ 1 + 2 r n_x \rceil} \) samples in the output array to avoid overflows.

  **Call shape [`msresamp_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L18546):**

  ```lm2
  audio\dsp\liquid_dsp\msresamp_rrrf_execute(input__q input__x input__nx input__y input__ny)
  ```

  **C implementation:** [msresamp.proto.c:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp.proto.c&lang=en#line-314)

  Source: [liquid.h:5336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5336) · [LMX adapter: audio.lm2:18530](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-18530) · [liquid.h:5352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5352) · [LMX adapter: audio.lm2:18530](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-18530)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_bf651961a6b3c789).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5352 (liquid_dsp: msresamp_rrrf_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5352) · [LMX adapter: audio.lm2:18530](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-18530)

- [`audio\dsp\msresamp_rrrf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L29124)

  Get filter delay (output samples)

  **Call shape [`msresamp_rrrf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L29124):**

  ```lm2
  audio\dsp\liquid_dsp\msresamp_rrrf_get_delay(input__q)
  ```

  **C implementation:** [msresamp.proto.c:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp.proto.c&lang=en#line-257)

  Source: [liquid.h:5323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5323) · [LMX adapter: audio.lm2:29118](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29118) · [liquid.h:5352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5352) · [LMX adapter: audio.lm2:29118](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29118)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a631543fb778bd53).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5352 (liquid_dsp: msresamp_rrrf_get_delay)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5352) · [LMX adapter: audio.lm2:29118](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29118)

- [`audio\dsp\msresamp_rrrf_get_num_output`](../../docs/core_catalog/bindings/audio.lm2#L18559)

  Get the number of output samples given current state and input buffer size.

  **Call shape [`msresamp_rrrf_get_num_output`](../../docs/core_catalog/bindings/audio.lm2#L18559):**

  ```lm2
  audio\dsp\liquid_dsp\msresamp_rrrf_get_num_output(input__q input__num_input)
  ```

  **C implementation:** [msresamp.proto.c:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp.proto.c&lang=en#line-290)

  Source: [liquid.h:5329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5329) · [LMX adapter: audio.lm2:18551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-18551) · [liquid.h:5352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5352) · [LMX adapter: audio.lm2:18551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-18551)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_bdfc9e6c73c140b2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5352 (liquid_dsp: msresamp_rrrf_get_num_output)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5352) · [LMX adapter: audio.lm2:18551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-18551)

- [`audio\dsp\msresamp_rrrf_get_rate`](../../docs/core_catalog/bindings/audio.lm2#L29130)

  get overall resampling rate

  **Call shape [`msresamp_rrrf_get_rate`](../../docs/core_catalog/bindings/audio.lm2#L29130):**

  ```lm2
  audio\dsp\liquid_dsp\msresamp_rrrf_get_rate(input__q)
  ```

  **C implementation:** [msresamp.proto.c:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp.proto.c&lang=en#line-284)

  Source: [liquid.h:5326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5326) · [LMX adapter: audio.lm2:29118](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29118) · [liquid.h:5352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5352) · [LMX adapter: audio.lm2:29118](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29118)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3d557417d79764c0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5352 (liquid_dsp: msresamp_rrrf_get_rate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5352) · [LMX adapter: audio.lm2:29118](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29118)

- [`audio\dsp\msresamp_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L29146)

  Print msresamp object internals to stdout

  **Call shape [`msresamp_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L29146):**

  ```lm2
  audio\dsp\liquid_dsp\msresamp_rrrf_print(input__q)
  ```

  **C implementation:** [msresamp.proto.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp.proto.c&lang=en#line-188)

  Source: [liquid.h:5317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5317) · [LMX adapter: audio.lm2:29134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29134) · [liquid.h:5352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5352) · [LMX adapter: audio.lm2:29134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29134)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e936cab6e126db3c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5352 (liquid_dsp: msresamp_rrrf_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5352) · [LMX adapter: audio.lm2:29134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29134)

- [`audio\dsp\msresamp_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L29152)

  Reset msresamp object internal state

  **Call shape [`msresamp_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L29152):**

  ```lm2
  audio\dsp\liquid_dsp\msresamp_rrrf_reset(input__q)
  ```

  **C implementation:** [msresamp.proto.c:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp.proto.c&lang=en#line-241)

  Source: [liquid.h:5320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5320) · [LMX adapter: audio.lm2:29134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29134) · [liquid.h:5352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5352) · [LMX adapter: audio.lm2:29134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29134)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b18f80c892a67dd0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5352 (liquid_dsp: msresamp_rrrf_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5352) · [LMX adapter: audio.lm2:29134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29134)

<a id="family-dsp-polynomial"></a>
### Polynomials

| Arguments | Meaning and use |
| --- | --- |
| `_x`, `_y`, `_n` | Coordinates and values of `_n` known interpolation points. |
| `_x0` | Coordinate at which the interpolated value is evaluated. |

- [`audio\dsp\poly_interp_lagrange`](../../docs/core_catalog/bindings/audio.lm2#L19858)

  Perform Lagrange polynomial interpolation on data set without computing coefficients as an intermediate step.

  **Call shape [`poly_interp_lagrange`](../../docs/core_catalog/bindings/audio.lm2#L19858):**

  ```lm2
  audio\dsp\liquid_dsp\poly_interp_lagrange(input__x input__y input__n input__x0)
  ```

  <a id="worked-capi_f651f985e9bd97c8"></a>
  **LMX example · `poly_interp_lagrange`**

  Measure how far the result of `poly_interp_lagrange` lies from `reference`.

  ```lm2
  double: observed := audio\dsp\liquid_dsp\poly_interp_lagrange(_x _y _n _x0)
  double: difference := observed - reference
  ```

  The sign gives the direction. For 2.5 and 2 the difference is 0.5.

  **C implementation:** [poly.lagrange.proto.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.lagrange.proto.c&lang=en#line-83)

  Source: [liquid.h:8033](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8033) · [LMX adapter: audio.lm2:19846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19846) · [liquid.h:8156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8156) · [LMX adapter: audio.lm2:19846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19846)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f651f985e9bd97c8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8156 (liquid_dsp: poly_interp_lagrange)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8156) · [LMX adapter: audio.lm2:19846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19846)

- [`audio\dsp\polyc_interp_lagrange`](../../docs/core_catalog/bindings/audio.lm2#L21645)

  Perform Lagrange polynomial interpolation on data set without computing coefficients as an intermediate step.

  **Call shape [`polyc_interp_lagrange`](../../docs/core_catalog/bindings/audio.lm2#L21645):**

  ```lm2
  audio\dsp\liquid_dsp\polyc_interp_lagrange(input__x input__y input__n input__x0)
  ```

  **C implementation:** [poly.lagrange.proto.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.lagrange.proto.c&lang=en#line-83)

  Source: [liquid.h:8033](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8033) · [LMX adapter: audio.lm2:21633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21633) · [liquid.h:8164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8164) · [LMX adapter: audio.lm2:21633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21633)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_749736a916f253b9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8164 (liquid_dsp: polyc_interp_lagrange)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8164) · [LMX adapter: audio.lm2:21633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21633)

- [`audio\dsp\polycf_interp_lagrange`](../../docs/core_catalog/bindings/audio.lm2#L22317)

  Perform Lagrange polynomial interpolation on data set without computing coefficients as an intermediate step.

  **Call shape [`polycf_interp_lagrange`](../../docs/core_catalog/bindings/audio.lm2#L22317):**

  ```lm2
  audio\dsp\liquid_dsp\polycf_interp_lagrange(input__x input__y input__n input__x0)
  ```

  **C implementation:** [poly.lagrange.proto.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.lagrange.proto.c&lang=en#line-83)

  Source: [liquid.h:8033](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8033) · [LMX adapter: audio.lm2:22305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22305) · [liquid.h:8168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8168) · [LMX adapter: audio.lm2:22305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22305)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a239127074da03ef).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8168 (liquid_dsp: polycf_interp_lagrange)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8168) · [LMX adapter: audio.lm2:22305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22305)

- [`audio\dsp\polyf_interp_lagrange`](../../docs/core_catalog/bindings/audio.lm2#L20505)

  Perform Lagrange polynomial interpolation on data set without computing coefficients as an intermediate step.

  **Call shape [`polyf_interp_lagrange`](../../docs/core_catalog/bindings/audio.lm2#L20505):**

  ```lm2
  audio\dsp\liquid_dsp\polyf_interp_lagrange(input__x input__y input__n input__x0)
  ```

  **C implementation:** [poly.lagrange.proto.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.lagrange.proto.c&lang=en#line-83)

  Source: [liquid.h:8033](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8033) · [LMX adapter: audio.lm2:20493](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20493) · [liquid.h:8160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8160) · [LMX adapter: audio.lm2:20493](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20493)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6df5f7617dd485e7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8160 (liquid_dsp: polyf_interp_lagrange)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8160) · [LMX adapter: audio.lm2:20493](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20493)

<a id="family-dsp-resamp2"></a>
### Factor-of-two rate changes

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_x`, `_y` | Decimation reads two samples and writes one; interpolation reads one and writes two. |
| `_m`, `_f0`, `_as` | Filter semi-length, normalized center frequency and attenuation in dB. |
| `_scale` | Output-sample scale: a value for `set_scale`, a result location for `get_scale`. |

- [`audio\dsp\resamp2_cccf_analyzer_execute`](../../docs/core_catalog/bindings/audio.lm2#L23698)

  Execute resampler as half-band analysis filterbank on a pair of sequential time-domain input samples. The decimated outputs of the low- and high-pass equivalent filters are stored in \(y_0\) and \(y_1\), respectively.

  **Call shape [`resamp2_cccf_analyzer_execute`](../../docs/core_catalog/bindings/audio.lm2#L23698):**

  ```lm2
  audio\dsp\liquid_dsp\resamp2_cccf_analyzer_execute(input__q input__x input__y)
  ```

  **C implementation:** [resamp2.proto.c:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp2.proto.c&lang=en#line-294)

  Source: [liquid.h:4827](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4827) · [LMX adapter: audio.lm2:23687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23687) · [liquid.h:4876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4876) · [LMX adapter: audio.lm2:23687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23687)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f0b83f5578102730).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4876 (liquid_dsp: resamp2_cccf_analyzer_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4876) · [LMX adapter: audio.lm2:23687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23687)

- [`audio\dsp\resamp2_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L30649)

  Copy object including all internal objects and state

  **Call shape [`resamp2_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L30649):**

  ```lm2
  audio\dsp\liquid_dsp\resamp2_cccf_copy(input__q)
  ```

  **C implementation:** [resamp2.proto.c:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp2.proto.c&lang=en#line-159)

  Source: [liquid.h:4788](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4788) · [LMX adapter: audio.lm2:30643](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30643) · [liquid.h:4876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4876) · [LMX adapter: audio.lm2:30643](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30643)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2998741503718b43).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4876 (liquid_dsp: resamp2_cccf_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4876) · [LMX adapter: audio.lm2:30643](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30643)

- [`audio\dsp\resamp2_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L26024)

  Create half-band resampler from design prototype.

  **Call shape [`resamp2_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L26024):**

  ```lm2
  audio\dsp\liquid_dsp\resamp2_cccf_create(input__m input__f0 input__as)
  ```

  **C implementation:** [resamp2.proto.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp2.proto.c&lang=en#line-55)

  Source: [liquid.h:4770](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4770) · [LMX adapter: audio.lm2:26014](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26014) · [liquid.h:4876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4876) · [LMX adapter: audio.lm2:26014](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26014)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b8737011b19e37c5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4876 (liquid_dsp: resamp2_cccf_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4876) · [LMX adapter: audio.lm2:26014](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26014)

- [`audio\dsp\resamp2_cccf_decim_execute`](../../docs/core_catalog/bindings/audio.lm2#L23706)

  Execute resampler as half-band decimator on a pair of sequential time-domain input samples.

  **Call shape [`resamp2_cccf_decim_execute`](../../docs/core_catalog/bindings/audio.lm2#L23706):**

  ```lm2
  audio\dsp\liquid_dsp\resamp2_cccf_decim_execute(input__q input__x input__y)
  ```

  **C implementation:** [resamp2.proto.c:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp2.proto.c&lang=en#line-349)

  Source: [liquid.h:4849](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4849) · [LMX adapter: audio.lm2:23687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23687) · [liquid.h:4876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4876) · [LMX adapter: audio.lm2:23687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23687)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b462776be3faf857).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4876 (liquid_dsp: resamp2_cccf_decim_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4876) · [LMX adapter: audio.lm2:23687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23687)

- [`audio\dsp\resamp2_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L30659)

  Destroy resampler, freeing all internally-allocated memory

  **Call shape [`resamp2_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L30659):**

  ```lm2
  audio\dsp\liquid_dsp\resamp2_cccf_destroy(input__q)
  ```

  **C implementation:** [resamp2.proto.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp2.proto.c&lang=en#line-187)

  Source: [liquid.h:4791](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4791) · [LMX adapter: audio.lm2:30653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30653) · [liquid.h:4876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4876) · [LMX adapter: audio.lm2:30653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30653)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_eb22d9b2de63c7ee).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4876 (liquid_dsp: resamp2_cccf_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4876) · [LMX adapter: audio.lm2:30653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30653)

- [`audio\dsp\resamp2_cccf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L30681)

  Get resampler filter delay (semi-length m)

  **Call shape [`resamp2_cccf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L30681):**

  ```lm2
  audio\dsp\liquid_dsp\resamp2_cccf_get_delay(input__q)
  ```

  <a id="worked-capi_7a81a8da9d7ceec9"></a>
  **LMX example · `resamp2_cccf_get_delay`**

  Compare the result of `resamp2_cccf_get_delay` with a reference value `expected` of the same type.

  ```lm2
  uint: observed := audio\dsp\liquid_dsp\resamp2_cccf_get_delay(_q)
  int: matches := observed = expected
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  **C implementation:** [resamp2.proto.c:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp2.proto.c&lang=en#line-224)

  Source: [liquid.h:4800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4800) · [LMX adapter: audio.lm2:30675](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30675) · [liquid.h:4876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4876) · [LMX adapter: audio.lm2:30675](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30675)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_7a81a8da9d7ceec9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4876 (liquid_dsp: resamp2_cccf_get_delay)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4876) · [LMX adapter: audio.lm2:30675](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30675)

- [`audio\dsp\resamp2_cccf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L23682)

  Get output scaling for resampler

  **Call shape [`resamp2_cccf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L23682):**

  ```lm2
  audio\dsp\liquid_dsp\resamp2_cccf_get_scale(input__q input__scale)
  ```

  **C implementation:** [resamp2.proto.c:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp2.proto.c&lang=en#line-238)

  Source: [liquid.h:4809](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4809) · [LMX adapter: audio.lm2:23674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23674) · [liquid.h:4876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4876) · [LMX adapter: audio.lm2:23674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23674)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5a2ec737b28a6942).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4876 (liquid_dsp: resamp2_cccf_get_scale)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4876) · [LMX adapter: audio.lm2:23674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23674)

- [`audio\dsp\resamp2_cccf_interp_execute`](../../docs/core_catalog/bindings/audio.lm2#L23651)

  Execute resampler as half-band interpolator on a single input sample

  **Call shape [`resamp2_cccf_interp_execute`](../../docs/core_catalog/bindings/audio.lm2#L23651):**

  ```lm2
  audio\dsp\liquid_dsp\resamp2_cccf_interp_execute(input__q input__x input__y)
  ```

  **C implementation:** [resamp2.proto.c:375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp2.proto.c&lang=en#line-375)

  Source: [liquid.h:4858](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4858) · [LMX adapter: audio.lm2:23641](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23641) · [liquid.h:4876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4876) · [LMX adapter: audio.lm2:23641](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23641)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_25bef7d1ae8a2eb5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4876 (liquid_dsp: resamp2_cccf_interp_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4876) · [LMX adapter: audio.lm2:23641](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23641)

- [`audio\dsp\resamp2_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L30665)

  print resampler object's internals to stdout

  **Call shape [`resamp2_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L30665):**

  ```lm2
  audio\dsp\liquid_dsp\resamp2_cccf_print(input__q)
  ```

  **C implementation:** [resamp2.proto.c:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp2.proto.c&lang=en#line-206)

  Source: [liquid.h:4794](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4794) · [LMX adapter: audio.lm2:30653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30653) · [liquid.h:4876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4876) · [LMX adapter: audio.lm2:30653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30653)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1f55aa41312e01dd).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4876 (liquid_dsp: resamp2_cccf_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4876) · [LMX adapter: audio.lm2:30653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30653)

- [`audio\dsp\resamp2_cccf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L23733)

  Re-create half-band resampler with new properties

  **Call shape [`resamp2_cccf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L23733):**

  ```lm2
  audio\dsp\liquid_dsp\resamp2_cccf_recreate(input__q input__m input__f0 input__as)
  ```

  **C implementation:** [resamp2.proto.c:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp2.proto.c&lang=en#line-118)

  Source: [liquid.h:4778](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4778) · [LMX adapter: audio.lm2:23721](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23721) · [liquid.h:4876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4876) · [LMX adapter: audio.lm2:23721](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23721)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a63f1719c1b6d7e0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4876 (liquid_dsp: resamp2_cccf_recreate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4876) · [LMX adapter: audio.lm2:23721](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23721)

- [`audio\dsp\resamp2_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L30671)

  Reset internal buffer

  **Call shape [`resamp2_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L30671):**

  ```lm2
  audio\dsp\liquid_dsp\resamp2_cccf_reset(input__q)
  ```

  **C implementation:** [resamp2.proto.c:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp2.proto.c&lang=en#line-214)

  Source: [liquid.h:4797](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4797) · [LMX adapter: audio.lm2:30653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30653) · [liquid.h:4876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4876) · [LMX adapter: audio.lm2:30653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30653)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a852942bf6405d41).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4876 (liquid_dsp: resamp2_cccf_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4876) · [LMX adapter: audio.lm2:30653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30653)

- [`audio\dsp\resamp2_cccf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L23636)

  Get output scaling for resampler

  **Call shape [`resamp2_cccf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L23636):**

  ```lm2
  audio\dsp\liquid_dsp\resamp2_cccf_set_scale(input__q input__scale)
  ```

  **C implementation:** [resamp2.proto.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp2.proto.c&lang=en#line-230)

  Source: [liquid.h:4803](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4803) · [LMX adapter: audio.lm2:23628](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23628) · [liquid.h:4876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4876) · [LMX adapter: audio.lm2:23628](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23628)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_7a131dafaee373ee).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4876 (liquid_dsp: resamp2_cccf_set_scale)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4876) · [LMX adapter: audio.lm2:23628](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23628)

- [`audio\dsp\resamp2_cccf_synthesizer_execute`](../../docs/core_catalog/bindings/audio.lm2#L23716)

  Execute resampler as half-band synthesis filterbank on a pair of input samples. The low- and high-pass input samples are provided by \(x_0\) and \(x_1\), respectively. The sequential time-domain output samples are stored in \(y_0\) and \(y_1\).

  **Call shape [`resamp2_cccf_synthesizer_execute`](../../docs/core_catalog/bindings/audio.lm2#L23716):**

  ```lm2
  audio\dsp\liquid_dsp\resamp2_cccf_synthesizer_execute(input__q input__x input__y)
  ```

  **C implementation:** [resamp2.proto.c:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp2.proto.c&lang=en#line-321)

  Source: [liquid.h:4838](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4838) · [LMX adapter: audio.lm2:23687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23687) · [liquid.h:4876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4876) · [LMX adapter: audio.lm2:23687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23687)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1e2edc7452c07c64).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4876 (liquid_dsp: resamp2_cccf_synthesizer_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4876) · [LMX adapter: audio.lm2:23687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23687)

- [`audio\dsp\resamp2_crcf_analyzer_execute`](../../docs/core_catalog/bindings/audio.lm2#L23808)

  Execute resampler as half-band analysis filterbank on a pair of sequential time-domain input samples. The decimated outputs of the low- and high-pass equivalent filters are stored in \(y_0\) and \(y_1\), respectively.

  **Call shape [`resamp2_crcf_analyzer_execute`](../../docs/core_catalog/bindings/audio.lm2#L23808):**

  ```lm2
  audio\dsp\liquid_dsp\resamp2_crcf_analyzer_execute(input__q input__x input__y)
  ```

  **C implementation:** [resamp2.proto.c:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp2.proto.c&lang=en#line-294)

  Source: [liquid.h:4827](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4827) · [LMX adapter: audio.lm2:23797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23797) · [liquid.h:4871](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4871) · [LMX adapter: audio.lm2:23797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23797)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d82c4d1fc3d50886).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4871 (liquid_dsp: resamp2_crcf_analyzer_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4871) · [LMX adapter: audio.lm2:23797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23797)

- [`audio\dsp\resamp2_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L30702)

  Copy object including all internal objects and state

  **Call shape [`resamp2_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L30702):**

  ```lm2
  audio\dsp\liquid_dsp\resamp2_crcf_copy(input__q)
  ```

  **C implementation:** [resamp2.proto.c:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp2.proto.c&lang=en#line-159)

  Source: [liquid.h:4788](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4788) · [LMX adapter: audio.lm2:30696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30696) · [liquid.h:4871](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4871) · [LMX adapter: audio.lm2:30696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30696)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2acb7d66bab1c5a9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4871 (liquid_dsp: resamp2_crcf_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4871) · [LMX adapter: audio.lm2:30696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30696)

- [`audio\dsp\resamp2_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L26038)

  Create half-band resampler from design prototype.

  **Call shape [`resamp2_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L26038):**

  ```lm2
  audio\dsp\liquid_dsp\resamp2_crcf_create(input__m input__f0 input__as)
  ```

  **C implementation:** [resamp2.proto.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp2.proto.c&lang=en#line-55)

  Source: [liquid.h:4770](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4770) · [LMX adapter: audio.lm2:26028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26028) · [liquid.h:4871](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4871) · [LMX adapter: audio.lm2:26028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26028)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_bd41345359e8d04a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4871 (liquid_dsp: resamp2_crcf_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4871) · [LMX adapter: audio.lm2:26028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26028)

- [`audio\dsp\resamp2_crcf_decim_execute`](../../docs/core_catalog/bindings/audio.lm2#L23816)

  Execute resampler as half-band decimator on a pair of sequential time-domain input samples.

  **Call shape [`resamp2_crcf_decim_execute`](../../docs/core_catalog/bindings/audio.lm2#L23816):**

  ```lm2
  audio\dsp\liquid_dsp\resamp2_crcf_decim_execute(input__q input__x input__y)
  ```

  **C implementation:** [resamp2.proto.c:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp2.proto.c&lang=en#line-349)

  Source: [liquid.h:4849](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4849) · [LMX adapter: audio.lm2:23797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23797) · [liquid.h:4871](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4871) · [LMX adapter: audio.lm2:23797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23797)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d9eb7064732106d7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4871 (liquid_dsp: resamp2_crcf_decim_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4871) · [LMX adapter: audio.lm2:23797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23797)

- [`audio\dsp\resamp2_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L30712)

  Destroy resampler, freeing all internally-allocated memory

  **Call shape [`resamp2_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L30712):**

  ```lm2
  audio\dsp\liquid_dsp\resamp2_crcf_destroy(input__q)
  ```

  **C implementation:** [resamp2.proto.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp2.proto.c&lang=en#line-187)

  Source: [liquid.h:4791](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4791) · [LMX adapter: audio.lm2:30706](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30706) · [liquid.h:4871](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4871) · [LMX adapter: audio.lm2:30706](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30706)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c115b946f48eb2f7).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4871 (liquid_dsp: resamp2_crcf_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4871) · [LMX adapter: audio.lm2:30706](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30706)

- [`audio\dsp\resamp2_crcf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L30734)

  Get resampler filter delay (semi-length m)

  **Call shape [`resamp2_crcf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L30734):**

  ```lm2
  audio\dsp\liquid_dsp\resamp2_crcf_get_delay(input__q)
  ```

  **C implementation:** [resamp2.proto.c:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp2.proto.c&lang=en#line-224)

  Source: [liquid.h:4800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4800) · [LMX adapter: audio.lm2:30728](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30728) · [liquid.h:4871](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4871) · [LMX adapter: audio.lm2:30728](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30728)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b821de392818e1a7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4871 (liquid_dsp: resamp2_crcf_get_delay)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4871) · [LMX adapter: audio.lm2:30728](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30728)

- [`audio\dsp\resamp2_crcf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L23792)

  Get output scaling for resampler

  **Call shape [`resamp2_crcf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L23792):**

  ```lm2
  audio\dsp\liquid_dsp\resamp2_crcf_get_scale(input__q input__scale)
  ```

  **C implementation:** [resamp2.proto.c:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp2.proto.c&lang=en#line-238)

  Source: [liquid.h:4809](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4809) · [LMX adapter: audio.lm2:23784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23784) · [liquid.h:4871](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4871) · [LMX adapter: audio.lm2:23784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23784)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1a8039be679c461c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4871 (liquid_dsp: resamp2_crcf_get_scale)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4871) · [LMX adapter: audio.lm2:23784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23784)

- [`audio\dsp\resamp2_crcf_interp_execute`](../../docs/core_catalog/bindings/audio.lm2#L23761)

  Execute resampler as half-band interpolator on a single input sample

  **Call shape [`resamp2_crcf_interp_execute`](../../docs/core_catalog/bindings/audio.lm2#L23761):**

  ```lm2
  audio\dsp\liquid_dsp\resamp2_crcf_interp_execute(input__q input__x input__y)
  ```

  **C implementation:** [resamp2.proto.c:375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp2.proto.c&lang=en#line-375)

  Source: [liquid.h:4858](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4858) · [LMX adapter: audio.lm2:23751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23751) · [liquid.h:4871](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4871) · [LMX adapter: audio.lm2:23751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23751)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_35697b245136ea04).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4871 (liquid_dsp: resamp2_crcf_interp_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4871) · [LMX adapter: audio.lm2:23751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23751)

- [`audio\dsp\resamp2_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L30718)

  print resampler object's internals to stdout

  **Call shape [`resamp2_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L30718):**

  ```lm2
  audio\dsp\liquid_dsp\resamp2_crcf_print(input__q)
  ```

  **C implementation:** [resamp2.proto.c:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp2.proto.c&lang=en#line-206)

  Source: [liquid.h:4794](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4794) · [LMX adapter: audio.lm2:30706](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30706) · [liquid.h:4871](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4871) · [LMX adapter: audio.lm2:30706](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30706)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_8d1e5d18f2e8d297).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4871 (liquid_dsp: resamp2_crcf_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4871) · [LMX adapter: audio.lm2:30706](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30706)

- [`audio\dsp\resamp2_crcf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L23843)

  Re-create half-band resampler with new properties

  **Call shape [`resamp2_crcf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L23843):**

  ```lm2
  audio\dsp\liquid_dsp\resamp2_crcf_recreate(input__q input__m input__f0 input__as)
  ```

  **C implementation:** [resamp2.proto.c:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp2.proto.c&lang=en#line-118)

  Source: [liquid.h:4778](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4778) · [LMX adapter: audio.lm2:23831](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23831) · [liquid.h:4871](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4871) · [LMX adapter: audio.lm2:23831](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23831)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_8663b97c338ea14b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4871 (liquid_dsp: resamp2_crcf_recreate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4871) · [LMX adapter: audio.lm2:23831](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23831)

- [`audio\dsp\resamp2_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L30724)

  Reset internal buffer

  **Call shape [`resamp2_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L30724):**

  ```lm2
  audio\dsp\liquid_dsp\resamp2_crcf_reset(input__q)
  ```

  **C implementation:** [resamp2.proto.c:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp2.proto.c&lang=en#line-214)

  Source: [liquid.h:4797](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4797) · [LMX adapter: audio.lm2:30706](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30706) · [liquid.h:4871](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4871) · [LMX adapter: audio.lm2:30706](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30706)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e057246e639919f3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4871 (liquid_dsp: resamp2_crcf_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4871) · [LMX adapter: audio.lm2:30706](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30706)

- [`audio\dsp\resamp2_crcf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L23746)

  Get output scaling for resampler

  **Call shape [`resamp2_crcf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L23746):**

  ```lm2
  audio\dsp\liquid_dsp\resamp2_crcf_set_scale(input__q input__scale)
  ```

  **C implementation:** [resamp2.proto.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp2.proto.c&lang=en#line-230)

  Source: [liquid.h:4803](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4803) · [LMX adapter: audio.lm2:23738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23738) · [liquid.h:4871](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4871) · [LMX adapter: audio.lm2:23738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23738)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f0df0ead8004a1ed).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4871 (liquid_dsp: resamp2_crcf_set_scale)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4871) · [LMX adapter: audio.lm2:23738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23738)

- [`audio\dsp\resamp2_crcf_synthesizer_execute`](../../docs/core_catalog/bindings/audio.lm2#L23826)

  Execute resampler as half-band synthesis filterbank on a pair of input samples. The low- and high-pass input samples are provided by \(x_0\) and \(x_1\), respectively. The sequential time-domain output samples are stored in \(y_0\) and \(y_1\).

  **Call shape [`resamp2_crcf_synthesizer_execute`](../../docs/core_catalog/bindings/audio.lm2#L23826):**

  ```lm2
  audio\dsp\liquid_dsp\resamp2_crcf_synthesizer_execute(input__q input__x input__y)
  ```

  **C implementation:** [resamp2.proto.c:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp2.proto.c&lang=en#line-321)

  Source: [liquid.h:4838](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4838) · [LMX adapter: audio.lm2:23797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23797) · [liquid.h:4871](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4871) · [LMX adapter: audio.lm2:23797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23797)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_7c41b5e64b0a471a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4871 (liquid_dsp: resamp2_crcf_synthesizer_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4871) · [LMX adapter: audio.lm2:23797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23797)

- [`audio\dsp\resamp2_rrrf_analyzer_execute`](../../docs/core_catalog/bindings/audio.lm2#L23918)

  Execute resampler as half-band analysis filterbank on a pair of sequential time-domain input samples. The decimated outputs of the low- and high-pass equivalent filters are stored in \(y_0\) and \(y_1\), respectively.

  **Call shape [`resamp2_rrrf_analyzer_execute`](../../docs/core_catalog/bindings/audio.lm2#L23918):**

  ```lm2
  audio\dsp\liquid_dsp\resamp2_rrrf_analyzer_execute(input__q input__x input__y)
  ```

  **C implementation:** [resamp2.proto.c:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp2.proto.c&lang=en#line-294)

  Source: [liquid.h:4827](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4827) · [LMX adapter: audio.lm2:23907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23907) · [liquid.h:4866](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4866) · [LMX adapter: audio.lm2:23907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23907)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4eeef646169da3a5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4866 (liquid_dsp: resamp2_rrrf_analyzer_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4866) · [LMX adapter: audio.lm2:23907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23907)

- [`audio\dsp\resamp2_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L30755)

  Copy object including all internal objects and state

  **Call shape [`resamp2_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L30755):**

  ```lm2
  audio\dsp\liquid_dsp\resamp2_rrrf_copy(input__q)
  ```

  **C implementation:** [resamp2.proto.c:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp2.proto.c&lang=en#line-159)

  Source: [liquid.h:4788](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4788) · [LMX adapter: audio.lm2:30749](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30749) · [liquid.h:4866](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4866) · [LMX adapter: audio.lm2:30749](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30749)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2089434fd5cadb57).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4866 (liquid_dsp: resamp2_rrrf_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4866) · [LMX adapter: audio.lm2:30749](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30749)

- [`audio\dsp\resamp2_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L26052)

  Create half-band resampler from design prototype.

  **Call shape [`resamp2_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L26052):**

  ```lm2
  audio\dsp\liquid_dsp\resamp2_rrrf_create(input__m input__f0 input__as)
  ```

  **C implementation:** [resamp2.proto.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp2.proto.c&lang=en#line-55)

  Source: [liquid.h:4770](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4770) · [LMX adapter: audio.lm2:26042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26042) · [liquid.h:4866](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4866) · [LMX adapter: audio.lm2:26042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26042)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_66459b230b87072e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4866 (liquid_dsp: resamp2_rrrf_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4866) · [LMX adapter: audio.lm2:26042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26042)

- [`audio\dsp\resamp2_rrrf_decim_execute`](../../docs/core_catalog/bindings/audio.lm2#L23926)

  Execute resampler as half-band decimator on a pair of sequential time-domain input samples.

  **Call shape [`resamp2_rrrf_decim_execute`](../../docs/core_catalog/bindings/audio.lm2#L23926):**

  ```lm2
  audio\dsp\liquid_dsp\resamp2_rrrf_decim_execute(input__q input__x input__y)
  ```

  **C implementation:** [resamp2.proto.c:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp2.proto.c&lang=en#line-349)

  Source: [liquid.h:4849](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4849) · [LMX adapter: audio.lm2:23907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23907) · [liquid.h:4866](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4866) · [LMX adapter: audio.lm2:23907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23907)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_82d98aff075d4910).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4866 (liquid_dsp: resamp2_rrrf_decim_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4866) · [LMX adapter: audio.lm2:23907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23907)

- [`audio\dsp\resamp2_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L30765)

  Destroy resampler, freeing all internally-allocated memory

  **Call shape [`resamp2_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L30765):**

  ```lm2
  audio\dsp\liquid_dsp\resamp2_rrrf_destroy(input__q)
  ```

  **C implementation:** [resamp2.proto.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp2.proto.c&lang=en#line-187)

  Source: [liquid.h:4791](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4791) · [LMX adapter: audio.lm2:30759](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30759) · [liquid.h:4866](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4866) · [LMX adapter: audio.lm2:30759](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30759)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ab6233c324f8816d).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4866 (liquid_dsp: resamp2_rrrf_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4866) · [LMX adapter: audio.lm2:30759](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30759)

- [`audio\dsp\resamp2_rrrf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L30787)

  Get resampler filter delay (semi-length m)

  **Call shape [`resamp2_rrrf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L30787):**

  ```lm2
  audio\dsp\liquid_dsp\resamp2_rrrf_get_delay(input__q)
  ```

  **C implementation:** [resamp2.proto.c:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp2.proto.c&lang=en#line-224)

  Source: [liquid.h:4800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4800) · [LMX adapter: audio.lm2:30781](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30781) · [liquid.h:4866](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4866) · [LMX adapter: audio.lm2:30781](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30781)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_42ed6e4bb798cd6c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4866 (liquid_dsp: resamp2_rrrf_get_delay)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4866) · [LMX adapter: audio.lm2:30781](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30781)

- [`audio\dsp\resamp2_rrrf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L23902)

  Get output scaling for resampler

  **Call shape [`resamp2_rrrf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L23902):**

  ```lm2
  audio\dsp\liquid_dsp\resamp2_rrrf_get_scale(input__q input__scale)
  ```

  **C implementation:** [resamp2.proto.c:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp2.proto.c&lang=en#line-238)

  Source: [liquid.h:4809](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4809) · [LMX adapter: audio.lm2:23894](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23894) · [liquid.h:4866](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4866) · [LMX adapter: audio.lm2:23894](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23894)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b5506b295954b91f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4866 (liquid_dsp: resamp2_rrrf_get_scale)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4866) · [LMX adapter: audio.lm2:23894](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23894)

- [`audio\dsp\resamp2_rrrf_interp_execute`](../../docs/core_catalog/bindings/audio.lm2#L23871)

  Execute resampler as half-band interpolator on a single input sample

  **Call shape [`resamp2_rrrf_interp_execute`](../../docs/core_catalog/bindings/audio.lm2#L23871):**

  ```lm2
  audio\dsp\liquid_dsp\resamp2_rrrf_interp_execute(input__q input__x input__y)
  ```

  **C implementation:** [resamp2.proto.c:375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp2.proto.c&lang=en#line-375)

  Source: [liquid.h:4858](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4858) · [LMX adapter: audio.lm2:23861](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23861) · [liquid.h:4866](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4866) · [LMX adapter: audio.lm2:23861](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23861)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f8a8b0c5383a4824).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4866 (liquid_dsp: resamp2_rrrf_interp_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4866) · [LMX adapter: audio.lm2:23861](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23861)

- [`audio\dsp\resamp2_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L30771)

  print resampler object's internals to stdout

  **Call shape [`resamp2_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L30771):**

  ```lm2
  audio\dsp\liquid_dsp\resamp2_rrrf_print(input__q)
  ```

  **C implementation:** [resamp2.proto.c:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp2.proto.c&lang=en#line-206)

  Source: [liquid.h:4794](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4794) · [LMX adapter: audio.lm2:30759](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30759) · [liquid.h:4866](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4866) · [LMX adapter: audio.lm2:30759](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30759)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a689c3edd5fca994).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4866 (liquid_dsp: resamp2_rrrf_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4866) · [LMX adapter: audio.lm2:30759](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30759)

- [`audio\dsp\resamp2_rrrf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L23953)

  Re-create half-band resampler with new properties

  **Call shape [`resamp2_rrrf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L23953):**

  ```lm2
  audio\dsp\liquid_dsp\resamp2_rrrf_recreate(input__q input__m input__f0 input__as)
  ```

  **C implementation:** [resamp2.proto.c:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp2.proto.c&lang=en#line-118)

  Source: [liquid.h:4778](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4778) · [LMX adapter: audio.lm2:23941](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23941) · [liquid.h:4866](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4866) · [LMX adapter: audio.lm2:23941](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23941)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f8913475d05c59cc).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4866 (liquid_dsp: resamp2_rrrf_recreate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4866) · [LMX adapter: audio.lm2:23941](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23941)

- [`audio\dsp\resamp2_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L30777)

  Reset internal buffer

  **Call shape [`resamp2_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L30777):**

  ```lm2
  audio\dsp\liquid_dsp\resamp2_rrrf_reset(input__q)
  ```

  **C implementation:** [resamp2.proto.c:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp2.proto.c&lang=en#line-214)

  Source: [liquid.h:4797](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4797) · [LMX adapter: audio.lm2:30759](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30759) · [liquid.h:4866](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4866) · [LMX adapter: audio.lm2:30759](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30759)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0cdb89ebeb8323d9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4866 (liquid_dsp: resamp2_rrrf_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4866) · [LMX adapter: audio.lm2:30759](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30759)

- [`audio\dsp\resamp2_rrrf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L23856)

  Get output scaling for resampler

  **Call shape [`resamp2_rrrf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L23856):**

  ```lm2
  audio\dsp\liquid_dsp\resamp2_rrrf_set_scale(input__q input__scale)
  ```

  **C implementation:** [resamp2.proto.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp2.proto.c&lang=en#line-230)

  Source: [liquid.h:4803](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4803) · [LMX adapter: audio.lm2:23848](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23848) · [liquid.h:4866](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4866) · [LMX adapter: audio.lm2:23848](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23848)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a843513ceed63fbd).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4866 (liquid_dsp: resamp2_rrrf_set_scale)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4866) · [LMX adapter: audio.lm2:23848](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23848)

- [`audio\dsp\resamp2_rrrf_synthesizer_execute`](../../docs/core_catalog/bindings/audio.lm2#L23936)

  Execute resampler as half-band synthesis filterbank on a pair of input samples. The low- and high-pass input samples are provided by \(x_0\) and \(x_1\), respectively. The sequential time-domain output samples are stored in \(y_0\) and \(y_1\).

  **Call shape [`resamp2_rrrf_synthesizer_execute`](../../docs/core_catalog/bindings/audio.lm2#L23936):**

  ```lm2
  audio\dsp\liquid_dsp\resamp2_rrrf_synthesizer_execute(input__q input__x input__y)
  ```

  **C implementation:** [resamp2.proto.c:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp2.proto.c&lang=en#line-321)

  Source: [liquid.h:4838](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4838) · [LMX adapter: audio.lm2:23907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23907) · [liquid.h:4866](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4866) · [LMX adapter: audio.lm2:23907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23907)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5185827f50c4ba21).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4866 (liquid_dsp: resamp2_rrrf_synthesizer_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4866) · [LMX adapter: audio.lm2:23907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23907)

<a id="family-dsp-resamp"></a>
### Arbitrary rate ratios

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_rate`, `_gamma` | Output/input sample-rate ratio; `_gamma` adjusts it multiplicatively. |
| `_x`, `_nx`, `_y`, `_ny`, `_num_written` | One input sample or a block of `_nx`; output buffer and actual number written. |
| `_num_input` | Input-sample count for predicting output size. |
| `_m`, `_npfb`, `_tau`, `_delta` | Filter semi-length, bank phase count, current timing offset `_tau` and its adjustment `_delta` in samples. |
| `_fc`, `_as` | Frequency/bandwidth are normalized to sample rate; attenuation `_as`/`_As` and passband ripple `_ap` are in dB. |
| `_scale` | Output-sample scale: a value for `set_scale`, a result location for `get_scale`. |

- [`audio\dsp\resamp_cccf_adjust_rate`](../../docs/core_catalog/bindings/audio.lm2#L23978)

  adjust rate of arbitrary resampler

  **Call shape [`resamp_cccf_adjust_rate`](../../docs/core_catalog/bindings/audio.lm2#L23978):**

  ```lm2
  audio\dsp\liquid_dsp\resamp_cccf_adjust_rate(input__q input__gamma)
  ```

  **C implementation:** [resamp.fixed.proto.c:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=en#line-221)

  Source: [liquid.h:5139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5139) · [LMX adapter: audio.lm2:23970](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23970) · [liquid.h:5202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5202) · [LMX adapter: audio.lm2:23970](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23970)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4c5fc36f63227700).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5202 (liquid_dsp: resamp_cccf_adjust_rate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5202) · [LMX adapter: audio.lm2:23970](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23970)

- [`audio\dsp\resamp_cccf_adjust_timing_phase`](../../docs/core_catalog/bindings/audio.lm2#L23966)

  Adjust resampling timing phase

  **Call shape [`resamp_cccf_adjust_timing_phase`](../../docs/core_catalog/bindings/audio.lm2#L23966):**

  ```lm2
  audio\dsp\liquid_dsp\resamp_cccf_adjust_timing_phase(input__q input__delta)
  ```

  **C implementation:** [resamp.fixed.proto.c:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=en#line-252)

  Source: [liquid.h:5151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5151) · [LMX adapter: audio.lm2:23958](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23958) · [liquid.h:5202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5202) · [LMX adapter: audio.lm2:23958](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23958)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5976ded1c9291fe2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5202 (liquid_dsp: resamp_cccf_adjust_timing_phase)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5202) · [LMX adapter: audio.lm2:23958](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23958)

- [`audio\dsp\resamp_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L30809)

  Copy object including all internal objects and state

  **Call shape [`resamp_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L30809):**

  ```lm2
  audio\dsp\liquid_dsp\resamp_cccf_copy(input__q)
  ```

  **C implementation:** [resamp.fixed.proto.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=en#line-139)

  Source: [liquid.h:5103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5103) · [LMX adapter: audio.lm2:30802](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30802) · [liquid.h:5202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5202) · [LMX adapter: audio.lm2:30802](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30802)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a88bac2c04b2b17a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5202 (liquid_dsp: resamp_cccf_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5202) · [LMX adapter: audio.lm2:30802](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30802)

- [`audio\dsp\resamp_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L15364)

  Create arbitrary resampler object from filter prototype

  **Call shape [`resamp_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L15364):**

  ```lm2
  audio\dsp\liquid_dsp\resamp_cccf_create(input__rate input__m input__fc input__as input__npfb)
  ```

  **C implementation:** [resamp.fixed.proto.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=en#line-54)

  Source: [liquid.h:5079](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5079) · [LMX adapter: audio.lm2:15350](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15350) · [liquid.h:5202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5202) · [LMX adapter: audio.lm2:15350](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15350)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1e0b4d2d8a0788c6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5202 (liquid_dsp: resamp_cccf_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5202) · [LMX adapter: audio.lm2:15350](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15350)

- [`audio\dsp\resamp_cccf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L8744)

  Create arbitrary resampler object with a specified input resampling rate and default parameters. This is a simplified method to provide a basic resampler with a baseline set of parameters, abstracting away some of the complexities with the filterbank design. The default parameters are m = 7 (filter semi-length), fc = min(0.49,_rate/2) (filter cutoff frequency), as = 60 dB (filter stop-band attenuation), and npfb = 64 (number of filters in the bank).

  **Call shape [`resamp_cccf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L8744):**

  ```lm2
  audio\dsp\liquid_dsp\resamp_cccf_create_default(input__rate)
  ```

  **C implementation:** [resamp.fixed.proto.c:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=en#line-122)

  Source: [liquid.h:5091](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5091) · [LMX adapter: audio.lm2:8735](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8735) · [liquid.h:5202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5202) · [LMX adapter: audio.lm2:8735](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8735)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9b5cba5a27075ff2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5202 (liquid_dsp: resamp_cccf_create_default)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5202) · [LMX adapter: audio.lm2:8735](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8735)

- [`audio\dsp\resamp_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L30831)

  Destroy arbitrary resampler object, freeing all internal memory

  **Call shape [`resamp_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L30831):**

  ```lm2
  audio\dsp\liquid_dsp\resamp_cccf_destroy(input__q)
  ```

  **C implementation:** [resamp.fixed.proto.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=en#line-157)

  Source: [liquid.h:5106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5106) · [LMX adapter: audio.lm2:30824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30824) · [liquid.h:5202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5202) · [LMX adapter: audio.lm2:30824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30824)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_009ca1361c7cc9a2).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5202 (liquid_dsp: resamp_cccf_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5202) · [LMX adapter: audio.lm2:30824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30824)

- [`audio\dsp\resamp_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L24033)

  Execute arbitrary resampler on a single input sample and store the resulting samples in the output array. The number of output samples depends upon the resampling rate but will be at most \( \lceil{ r \rceil} \) samples.

  **Call shape [`resamp_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L24033):**

  ```lm2
  audio\dsp\liquid_dsp\resamp_cccf_execute(input__q input__x input__y input__num_written)
  ```

  **C implementation:** [resamp.fixed.proto.c:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=en#line-287)

  Source: [liquid.h:5164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5164) · [LMX adapter: audio.lm2:24020](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24020) · [liquid.h:5202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5202) · [LMX adapter: audio.lm2:24020](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24020)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_582b3b81d0fee0ca).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5202 (liquid_dsp: resamp_cccf_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5202) · [LMX adapter: audio.lm2:24020](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24020)

- [`audio\dsp\resamp_cccf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L24067)

  Execute arbitrary resampler on a block of input samples and store the resulting samples in the output array. The number of output samples depends upon the resampling rate and the number of input samples but will be at most \( \lceil{ r n_x \rceil} \) samples.

  **Call shape [`resamp_cccf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L24067):**

  ```lm2
  audio\dsp\liquid_dsp\resamp_cccf_execute_block(input__q input__x input__nx input__y input__ny)
  ```

  **C implementation:** [resamp.fixed.proto.c:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=en#line-318)

  Source: [liquid.h:5177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5177) · [LMX adapter: audio.lm2:24051](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24051) · [liquid.h:5202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5202) · [LMX adapter: audio.lm2:24051](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24051)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_673bd2eb30a2c598).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5202 (liquid_dsp: resamp_cccf_execute_block)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5202) · [LMX adapter: audio.lm2:24051](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24051)

- [`audio\dsp\resamp_cccf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L30856)

  Get resampler delay (filter semi-length \(m\))

  **Call shape [`resamp_cccf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L30856):**

  ```lm2
  audio\dsp\liquid_dsp\resamp_cccf_get_delay(input__q)
  ```

  **C implementation:** [resamp.fixed.proto.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=en#line-187)

  Source: [liquid.h:5115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5115) · [LMX adapter: audio.lm2:30849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30849) · [liquid.h:5202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5202) · [LMX adapter: audio.lm2:30849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30849)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_de37b32a1fd8bda6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5202 (liquid_dsp: resamp_cccf_get_delay)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5202) · [LMX adapter: audio.lm2:30849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30849)

- [`audio\dsp\resamp_cccf_get_num_output`](../../docs/core_catalog/bindings/audio.lm2#L24080)

  Get the number of output samples given current state and input buffer size.

  **Call shape [`resamp_cccf_get_num_output`](../../docs/core_catalog/bindings/audio.lm2#L24080):**

  ```lm2
  audio\dsp\liquid_dsp\resamp_cccf_get_num_output(input__q input__num_input)
  ```

  **C implementation:** [resamp.fixed.proto.c:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=en#line-266)

  Source: [liquid.h:5157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5157) · [LMX adapter: audio.lm2:24072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24072) · [liquid.h:5202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5202) · [LMX adapter: audio.lm2:24072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24072)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a0b33956dc1e9aff).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5202 (liquid_dsp: resamp_cccf_get_num_output)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5202) · [LMX adapter: audio.lm2:24072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24072)

- [`audio\dsp\resamp_cccf_get_rate`](../../docs/core_catalog/bindings/audio.lm2#L30820)

  Get rate of arbitrary resampler

  **Call shape [`resamp_cccf_get_rate`](../../docs/core_catalog/bindings/audio.lm2#L30820):**

  ```lm2
  audio\dsp\liquid_dsp\resamp_cccf_get_rate(input__q)
  ```

  <a id="worked-capi_ae45ddcc29bdf093"></a>
  **LMX example · `resamp_cccf_get_rate`**

  Measure how far the result of `resamp_cccf_get_rate` lies from `reference`.

  ```lm2
  float: observed := audio\dsp\liquid_dsp\resamp_cccf_get_rate(_q)
  float: difference := observed - reference
  ```

  The sign gives the direction. For 2.5 and 2 the difference is 0.5.

  **C implementation:** [resamp.fixed.proto.c:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=en#line-215)

  Source: [liquid.h:5136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5136) · [LMX adapter: audio.lm2:30813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30813) · [liquid.h:5202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5202) · [LMX adapter: audio.lm2:30813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30813)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ae45ddcc29bdf093).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5202 (liquid_dsp: resamp_cccf_get_rate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5202) · [LMX adapter: audio.lm2:30813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30813)

- [`audio\dsp\resamp_cccf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L24046)

  Get output scaling for resampler

  **Call shape [`resamp_cccf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L24046):**

  ```lm2
  audio\dsp\liquid_dsp\resamp_cccf_get_scale(input__q input__scale)
  ```

  Source: [liquid.h:5124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5124) · [LMX adapter: audio.lm2:24038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24038) · [liquid.h:5202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5202) · [LMX adapter: audio.lm2:24038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24038)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d91f8fe106895be7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5202 (liquid_dsp: resamp_cccf_get_scale)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5202) · [LMX adapter: audio.lm2:24038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24038)

- [`audio\dsp\resamp_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L30838)

  Print resamp object internals to stdout

  **Call shape [`resamp_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L30838):**

  ```lm2
  audio\dsp\liquid_dsp\resamp_cccf_print(input__q)
  ```

  **C implementation:** [resamp.fixed.proto.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=en#line-169)

  Source: [liquid.h:5109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5109) · [LMX adapter: audio.lm2:30824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30824) · [liquid.h:5202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5202) · [LMX adapter: audio.lm2:30824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30824)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a3f1f1fe52e1a7f3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5202 (liquid_dsp: resamp_cccf_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5202) · [LMX adapter: audio.lm2:30824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30824)

- [`audio\dsp\resamp_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L30845)

  Reset resamp object internals

  **Call shape [`resamp_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L30845):**

  ```lm2
  audio\dsp\liquid_dsp\resamp_cccf_reset(input__q)
  ```

  **C implementation:** [resamp.fixed.proto.c:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=en#line-177)

  Source: [liquid.h:5112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5112) · [LMX adapter: audio.lm2:30824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30824) · [liquid.h:5202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5202) · [LMX adapter: audio.lm2:30824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30824)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_069887abf984c516).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5202 (liquid_dsp: resamp_cccf_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5202) · [LMX adapter: audio.lm2:30824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30824)

- [`audio\dsp\resamp_cccf_set_rate`](../../docs/core_catalog/bindings/audio.lm2#L23990)

  Set rate of arbitrary resampler

  **Call shape [`resamp_cccf_set_rate`](../../docs/core_catalog/bindings/audio.lm2#L23990):**

  ```lm2
  audio\dsp\liquid_dsp\resamp_cccf_set_rate(input__q input__rate)
  ```

  **C implementation:** [resamp.fixed.proto.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=en#line-195)

  Source: [liquid.h:5130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5130) · [LMX adapter: audio.lm2:23982](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23982) · [liquid.h:5202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5202) · [LMX adapter: audio.lm2:23982](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23982)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4c5321d30fef0706).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5202 (liquid_dsp: resamp_cccf_set_rate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5202) · [LMX adapter: audio.lm2:23982](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23982)

- [`audio\dsp\resamp_cccf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L24015)

  Set output scaling for resampler

  **Call shape [`resamp_cccf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L24015):**

  ```lm2
  audio\dsp\liquid_dsp\resamp_cccf_set_scale(input__q input__scale)
  ```

  Source: [liquid.h:5118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5118) · [LMX adapter: audio.lm2:24007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24007) · [liquid.h:5202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5202) · [LMX adapter: audio.lm2:24007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24007)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0d6381a2b45ac2f5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5202 (liquid_dsp: resamp_cccf_set_scale)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5202) · [LMX adapter: audio.lm2:24007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24007)

- [`audio\dsp\resamp_cccf_set_timing_phase`](../../docs/core_catalog/bindings/audio.lm2#L24002)

  Set resampling timing phase

  **Call shape [`resamp_cccf_set_timing_phase`](../../docs/core_catalog/bindings/audio.lm2#L24002):**

  ```lm2
  audio\dsp\liquid_dsp\resamp_cccf_set_timing_phase(input__q input__tau)
  ```

  **C implementation:** [resamp.fixed.proto.c:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=en#line-235)

  Source: [liquid.h:5145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5145) · [LMX adapter: audio.lm2:23994](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23994) · [liquid.h:5202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5202) · [LMX adapter: audio.lm2:23994](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23994)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_937f67eb7381a399).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5202 (liquid_dsp: resamp_cccf_set_timing_phase)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5202) · [LMX adapter: audio.lm2:23994](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23994)

- [`audio\dsp\resamp_crcf_adjust_rate`](../../docs/core_catalog/bindings/audio.lm2#L24105)

  adjust rate of arbitrary resampler

  **Call shape [`resamp_crcf_adjust_rate`](../../docs/core_catalog/bindings/audio.lm2#L24105):**

  ```lm2
  audio\dsp\liquid_dsp\resamp_crcf_adjust_rate(input__q input__gamma)
  ```

  **C implementation:** [resamp.fixed.proto.c:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=en#line-221)

  Source: [liquid.h:5139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5139) · [LMX adapter: audio.lm2:24097](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24097) · [liquid.h:5197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5197) · [LMX adapter: audio.lm2:24097](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24097)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_10cf3a05a8a29fe9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5197 (liquid_dsp: resamp_crcf_adjust_rate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5197) · [LMX adapter: audio.lm2:24097](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24097)

- [`audio\dsp\resamp_crcf_adjust_timing_phase`](../../docs/core_catalog/bindings/audio.lm2#L24093)

  Adjust resampling timing phase

  **Call shape [`resamp_crcf_adjust_timing_phase`](../../docs/core_catalog/bindings/audio.lm2#L24093):**

  ```lm2
  audio\dsp\liquid_dsp\resamp_crcf_adjust_timing_phase(input__q input__delta)
  ```

  **C implementation:** [resamp.fixed.proto.c:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=en#line-252)

  Source: [liquid.h:5151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5151) · [LMX adapter: audio.lm2:24085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24085) · [liquid.h:5197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5197) · [LMX adapter: audio.lm2:24085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24085)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_cd9aff2d1424a582).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5197 (liquid_dsp: resamp_crcf_adjust_timing_phase)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5197) · [LMX adapter: audio.lm2:24085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24085)

- [`audio\dsp\resamp_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L30878)

  Copy object including all internal objects and state

  **Call shape [`resamp_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L30878):**

  ```lm2
  audio\dsp\liquid_dsp\resamp_crcf_copy(input__q)
  ```

  **C implementation:** [resamp.fixed.proto.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=en#line-139)

  Source: [liquid.h:5103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5103) · [LMX adapter: audio.lm2:30871](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30871) · [liquid.h:5197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5197) · [LMX adapter: audio.lm2:30871](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30871)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a3be3ac248f79a50).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5197 (liquid_dsp: resamp_crcf_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5197) · [LMX adapter: audio.lm2:30871](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30871)

- [`audio\dsp\resamp_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L15382)

  Create arbitrary resampler object from filter prototype

  **Call shape [`resamp_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L15382):**

  ```lm2
  audio\dsp\liquid_dsp\resamp_crcf_create(input__rate input__m input__fc input__as input__npfb)
  ```

  **C implementation:** [resamp.fixed.proto.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=en#line-54)

  Source: [liquid.h:5079](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5079) · [LMX adapter: audio.lm2:15368](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15368) · [liquid.h:5197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5197) · [LMX adapter: audio.lm2:15368](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15368)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5f2f17dc819108ce).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5197 (liquid_dsp: resamp_crcf_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5197) · [LMX adapter: audio.lm2:15368](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15368)

- [`audio\dsp\resamp_crcf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L8757)

  Create arbitrary resampler object with a specified input resampling rate and default parameters. This is a simplified method to provide a basic resampler with a baseline set of parameters, abstracting away some of the complexities with the filterbank design. The default parameters are m = 7 (filter semi-length), fc = min(0.49,_rate/2) (filter cutoff frequency), as = 60 dB (filter stop-band attenuation), and npfb = 64 (number of filters in the bank).

  **Call shape [`resamp_crcf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L8757):**

  ```lm2
  audio\dsp\liquid_dsp\resamp_crcf_create_default(input__rate)
  ```

  **C implementation:** [resamp.fixed.proto.c:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=en#line-122)

  Source: [liquid.h:5091](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5091) · [LMX adapter: audio.lm2:8748](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8748) · [liquid.h:5197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5197) · [LMX adapter: audio.lm2:8748](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8748)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_67480e6a7e73e5e9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5197 (liquid_dsp: resamp_crcf_create_default)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5197) · [LMX adapter: audio.lm2:8748](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8748)

- [`audio\dsp\resamp_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L30900)

  Destroy arbitrary resampler object, freeing all internal memory

  **Call shape [`resamp_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L30900):**

  ```lm2
  audio\dsp\liquid_dsp\resamp_crcf_destroy(input__q)
  ```

  **C implementation:** [resamp.fixed.proto.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=en#line-157)

  Source: [liquid.h:5106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5106) · [LMX adapter: audio.lm2:30893](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30893) · [liquid.h:5197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5197) · [LMX adapter: audio.lm2:30893](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30893)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3d4d0826147c3597).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5197 (liquid_dsp: resamp_crcf_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5197) · [LMX adapter: audio.lm2:30893](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30893)

- [`audio\dsp\resamp_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L24159)

  Execute arbitrary resampler on a single input sample and store the resulting samples in the output array. The number of output samples depends upon the resampling rate but will be at most \( \lceil{ r \rceil} \) samples.

  **Call shape [`resamp_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L24159):**

  ```lm2
  audio\dsp\liquid_dsp\resamp_crcf_execute(input__q input__x input__y input__num_written)
  ```

  **C implementation:** [resamp.fixed.proto.c:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=en#line-287)

  Source: [liquid.h:5164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5164) · [LMX adapter: audio.lm2:24146](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24146) · [liquid.h:5197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5197) · [LMX adapter: audio.lm2:24146](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24146)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0c22abdace9f5a67).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5197 (liquid_dsp: resamp_crcf_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5197) · [LMX adapter: audio.lm2:24146](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24146)

- [`audio\dsp\resamp_crcf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L24193)

  Execute arbitrary resampler on a block of input samples and store the resulting samples in the output array. The number of output samples depends upon the resampling rate and the number of input samples but will be at most \( \lceil{ r n_x \rceil} \) samples.

  **Call shape [`resamp_crcf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L24193):**

  ```lm2
  audio\dsp\liquid_dsp\resamp_crcf_execute_block(input__q input__x input__nx input__y input__ny)
  ```

  **C implementation:** [resamp.fixed.proto.c:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=en#line-318)

  Source: [liquid.h:5177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5177) · [LMX adapter: audio.lm2:24177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24177) · [liquid.h:5197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5197) · [LMX adapter: audio.lm2:24177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24177)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0bb0343e563f0e9e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5197 (liquid_dsp: resamp_crcf_execute_block)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5197) · [LMX adapter: audio.lm2:24177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24177)

- [`audio\dsp\resamp_crcf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L30925)

  Get resampler delay (filter semi-length \(m\))

  **Call shape [`resamp_crcf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L30925):**

  ```lm2
  audio\dsp\liquid_dsp\resamp_crcf_get_delay(input__q)
  ```

  **C implementation:** [resamp.fixed.proto.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=en#line-187)

  Source: [liquid.h:5115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5115) · [LMX adapter: audio.lm2:30918](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30918) · [liquid.h:5197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5197) · [LMX adapter: audio.lm2:30918](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30918)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c6f624ac8bd76dc5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5197 (liquid_dsp: resamp_crcf_get_delay)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5197) · [LMX adapter: audio.lm2:30918](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30918)

- [`audio\dsp\resamp_crcf_get_num_output`](../../docs/core_catalog/bindings/audio.lm2#L24206)

  Get the number of output samples given current state and input buffer size.

  **Call shape [`resamp_crcf_get_num_output`](../../docs/core_catalog/bindings/audio.lm2#L24206):**

  ```lm2
  audio\dsp\liquid_dsp\resamp_crcf_get_num_output(input__q input__num_input)
  ```

  **C implementation:** [resamp.fixed.proto.c:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=en#line-266)

  Source: [liquid.h:5157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5157) · [LMX adapter: audio.lm2:24198](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24198) · [liquid.h:5197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5197) · [LMX adapter: audio.lm2:24198](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24198)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e404025ac65f63df).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5197 (liquid_dsp: resamp_crcf_get_num_output)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5197) · [LMX adapter: audio.lm2:24198](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24198)

- [`audio\dsp\resamp_crcf_get_rate`](../../docs/core_catalog/bindings/audio.lm2#L30889)

  Get rate of arbitrary resampler

  **Call shape [`resamp_crcf_get_rate`](../../docs/core_catalog/bindings/audio.lm2#L30889):**

  ```lm2
  audio\dsp\liquid_dsp\resamp_crcf_get_rate(input__q)
  ```

  **C implementation:** [resamp.fixed.proto.c:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=en#line-215)

  Source: [liquid.h:5136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5136) · [LMX adapter: audio.lm2:30882](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30882) · [liquid.h:5197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5197) · [LMX adapter: audio.lm2:30882](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30882)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9273b8216ed0bf85).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5197 (liquid_dsp: resamp_crcf_get_rate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5197) · [LMX adapter: audio.lm2:30882](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30882)

- [`audio\dsp\resamp_crcf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L24172)

  Get output scaling for resampler

  **Call shape [`resamp_crcf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L24172):**

  ```lm2
  audio\dsp\liquid_dsp\resamp_crcf_get_scale(input__q input__scale)
  ```

  Source: [liquid.h:5124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5124) · [LMX adapter: audio.lm2:24164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24164) · [liquid.h:5197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5197) · [LMX adapter: audio.lm2:24164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24164)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_56529b48446f92e8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5197 (liquid_dsp: resamp_crcf_get_scale)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5197) · [LMX adapter: audio.lm2:24164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24164)

- [`audio\dsp\resamp_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L30907)

  Print resamp object internals to stdout

  **Call shape [`resamp_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L30907):**

  ```lm2
  audio\dsp\liquid_dsp\resamp_crcf_print(input__q)
  ```

  **C implementation:** [resamp.fixed.proto.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=en#line-169)

  Source: [liquid.h:5109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5109) · [LMX adapter: audio.lm2:30893](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30893) · [liquid.h:5197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5197) · [LMX adapter: audio.lm2:30893](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30893)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9be639d15d9aa312).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5197 (liquid_dsp: resamp_crcf_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5197) · [LMX adapter: audio.lm2:30893](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30893)

- [`audio\dsp\resamp_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L30914)

  Reset resamp object internals

  **Call shape [`resamp_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L30914):**

  ```lm2
  audio\dsp\liquid_dsp\resamp_crcf_reset(input__q)
  ```

  **C implementation:** [resamp.fixed.proto.c:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=en#line-177)

  Source: [liquid.h:5112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5112) · [LMX adapter: audio.lm2:30893](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30893) · [liquid.h:5197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5197) · [LMX adapter: audio.lm2:30893](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30893)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9e6a33a61b23d8df).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5197 (liquid_dsp: resamp_crcf_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5197) · [LMX adapter: audio.lm2:30893](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30893)

- [`audio\dsp\resamp_crcf_set_rate`](../../docs/core_catalog/bindings/audio.lm2#L24117)

  Set rate of arbitrary resampler

  **Call shape [`resamp_crcf_set_rate`](../../docs/core_catalog/bindings/audio.lm2#L24117):**

  ```lm2
  audio\dsp\liquid_dsp\resamp_crcf_set_rate(input__q input__rate)
  ```

  **C implementation:** [resamp.fixed.proto.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=en#line-195)

  Source: [liquid.h:5130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5130) · [LMX adapter: audio.lm2:24109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24109) · [liquid.h:5197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5197) · [LMX adapter: audio.lm2:24109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24109)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_fc5793545dbf8719).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5197 (liquid_dsp: resamp_crcf_set_rate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5197) · [LMX adapter: audio.lm2:24109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24109)

- [`audio\dsp\resamp_crcf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L24129)

  Set output scaling for resampler

  **Call shape [`resamp_crcf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L24129):**

  ```lm2
  audio\dsp\liquid_dsp\resamp_crcf_set_scale(input__q input__scale)
  ```

  Source: [liquid.h:5118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5118) · [LMX adapter: audio.lm2:24121](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24121) · [liquid.h:5197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5197) · [LMX adapter: audio.lm2:24121](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24121)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6d84e3a845a89c85).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5197 (liquid_dsp: resamp_crcf_set_scale)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5197) · [LMX adapter: audio.lm2:24121](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24121)

- [`audio\dsp\resamp_crcf_set_timing_phase`](../../docs/core_catalog/bindings/audio.lm2#L24141)

  Set resampling timing phase

  **Call shape [`resamp_crcf_set_timing_phase`](../../docs/core_catalog/bindings/audio.lm2#L24141):**

  ```lm2
  audio\dsp\liquid_dsp\resamp_crcf_set_timing_phase(input__q input__tau)
  ```

  **C implementation:** [resamp.fixed.proto.c:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=en#line-235)

  Source: [liquid.h:5145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5145) · [LMX adapter: audio.lm2:24133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24133) · [liquid.h:5197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5197) · [LMX adapter: audio.lm2:24133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24133)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f7cfe1e2b69f98dc).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5197 (liquid_dsp: resamp_crcf_set_timing_phase)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5197) · [LMX adapter: audio.lm2:24133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24133)

- [`audio\dsp\resamp_rrrf_adjust_rate`](../../docs/core_catalog/bindings/audio.lm2#L24231)

  adjust rate of arbitrary resampler

  **Call shape [`resamp_rrrf_adjust_rate`](../../docs/core_catalog/bindings/audio.lm2#L24231):**

  ```lm2
  audio\dsp\liquid_dsp\resamp_rrrf_adjust_rate(input__q input__gamma)
  ```

  **C implementation:** [resamp.fixed.proto.c:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=en#line-221)

  Source: [liquid.h:5139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5139) · [LMX adapter: audio.lm2:24223](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24223) · [liquid.h:5192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5192) · [LMX adapter: audio.lm2:24223](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24223)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9d7da12e14e9e22f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5192 (liquid_dsp: resamp_rrrf_adjust_rate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5192) · [LMX adapter: audio.lm2:24223](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24223)

- [`audio\dsp\resamp_rrrf_adjust_timing_phase`](../../docs/core_catalog/bindings/audio.lm2#L24219)

  Adjust resampling timing phase

  **Call shape [`resamp_rrrf_adjust_timing_phase`](../../docs/core_catalog/bindings/audio.lm2#L24219):**

  ```lm2
  audio\dsp\liquid_dsp\resamp_rrrf_adjust_timing_phase(input__q input__delta)
  ```

  **C implementation:** [resamp.fixed.proto.c:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=en#line-252)

  Source: [liquid.h:5151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5151) · [LMX adapter: audio.lm2:24211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24211) · [liquid.h:5192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5192) · [LMX adapter: audio.lm2:24211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24211)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_7175414c678754db).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5192 (liquid_dsp: resamp_rrrf_adjust_timing_phase)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5192) · [LMX adapter: audio.lm2:24211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24211)

- [`audio\dsp\resamp_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L30947)

  Copy object including all internal objects and state

  **Call shape [`resamp_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L30947):**

  ```lm2
  audio\dsp\liquid_dsp\resamp_rrrf_copy(input__q)
  ```

  **C implementation:** [resamp.fixed.proto.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=en#line-139)

  Source: [liquid.h:5103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5103) · [LMX adapter: audio.lm2:30940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30940) · [liquid.h:5192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5192) · [LMX adapter: audio.lm2:30940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30940)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_be6a2aed445b72a8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5192 (liquid_dsp: resamp_rrrf_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5192) · [LMX adapter: audio.lm2:30940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30940)

- [`audio\dsp\resamp_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L15400)

  Create arbitrary resampler object from filter prototype

  **Call shape [`resamp_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L15400):**

  ```lm2
  audio\dsp\liquid_dsp\resamp_rrrf_create(input__rate input__m input__fc input__as input__npfb)
  ```

  **C implementation:** [resamp.fixed.proto.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=en#line-54)

  Source: [liquid.h:5079](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5079) · [LMX adapter: audio.lm2:15386](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15386) · [liquid.h:5192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5192) · [LMX adapter: audio.lm2:15386](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15386)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_20b62bcbd36668ac).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5192 (liquid_dsp: resamp_rrrf_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5192) · [LMX adapter: audio.lm2:15386](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15386)

- [`audio\dsp\resamp_rrrf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L8770)

  Create arbitrary resampler object with a specified input resampling rate and default parameters. This is a simplified method to provide a basic resampler with a baseline set of parameters, abstracting away some of the complexities with the filterbank design. The default parameters are m = 7 (filter semi-length), fc = min(0.49,_rate/2) (filter cutoff frequency), as = 60 dB (filter stop-band attenuation), and npfb = 64 (number of filters in the bank).

  **Call shape [`resamp_rrrf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L8770):**

  ```lm2
  audio\dsp\liquid_dsp\resamp_rrrf_create_default(input__rate)
  ```

  **C implementation:** [resamp.fixed.proto.c:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=en#line-122)

  Source: [liquid.h:5091](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5091) · [LMX adapter: audio.lm2:8761](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8761) · [liquid.h:5192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5192) · [LMX adapter: audio.lm2:8761](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8761)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d49a402293178ff7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5192 (liquid_dsp: resamp_rrrf_create_default)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5192) · [LMX adapter: audio.lm2:8761](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8761)

- [`audio\dsp\resamp_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L30969)

  Destroy arbitrary resampler object, freeing all internal memory

  **Call shape [`resamp_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L30969):**

  ```lm2
  audio\dsp\liquid_dsp\resamp_rrrf_destroy(input__q)
  ```

  **C implementation:** [resamp.fixed.proto.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=en#line-157)

  Source: [liquid.h:5106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5106) · [LMX adapter: audio.lm2:30962](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30962) · [liquid.h:5192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5192) · [LMX adapter: audio.lm2:30962](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30962)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6337e23185cdf1ea).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5192 (liquid_dsp: resamp_rrrf_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5192) · [LMX adapter: audio.lm2:30962](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30962)

- [`audio\dsp\resamp_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L24285)

  Execute arbitrary resampler on a single input sample and store the resulting samples in the output array. The number of output samples depends upon the resampling rate but will be at most \( \lceil{ r \rceil} \) samples.

  **Call shape [`resamp_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L24285):**

  ```lm2
  audio\dsp\liquid_dsp\resamp_rrrf_execute(input__q input__x input__y input__num_written)
  ```

  **C implementation:** [resamp.fixed.proto.c:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=en#line-287)

  Source: [liquid.h:5164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5164) · [LMX adapter: audio.lm2:24272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24272) · [liquid.h:5192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5192) · [LMX adapter: audio.lm2:24272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24272)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f3022c6cef289d72).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5192 (liquid_dsp: resamp_rrrf_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5192) · [LMX adapter: audio.lm2:24272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24272)

- [`audio\dsp\resamp_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L24319)

  Execute arbitrary resampler on a block of input samples and store the resulting samples in the output array. The number of output samples depends upon the resampling rate and the number of input samples but will be at most \( \lceil{ r n_x \rceil} \) samples.

  **Call shape [`resamp_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L24319):**

  ```lm2
  audio\dsp\liquid_dsp\resamp_rrrf_execute_block(input__q input__x input__nx input__y input__ny)
  ```

  **C implementation:** [resamp.fixed.proto.c:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=en#line-318)

  Source: [liquid.h:5177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5177) · [LMX adapter: audio.lm2:24303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24303) · [liquid.h:5192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5192) · [LMX adapter: audio.lm2:24303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24303)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a35bc2f4937db49c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5192 (liquid_dsp: resamp_rrrf_execute_block)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5192) · [LMX adapter: audio.lm2:24303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24303)

- [`audio\dsp\resamp_rrrf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L30994)

  Get resampler delay (filter semi-length \(m\))

  **Call shape [`resamp_rrrf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L30994):**

  ```lm2
  audio\dsp\liquid_dsp\resamp_rrrf_get_delay(input__q)
  ```

  **C implementation:** [resamp.fixed.proto.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=en#line-187)

  Source: [liquid.h:5115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5115) · [LMX adapter: audio.lm2:30987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30987) · [liquid.h:5192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5192) · [LMX adapter: audio.lm2:30987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30987)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_fa6d63b4c32369a8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5192 (liquid_dsp: resamp_rrrf_get_delay)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5192) · [LMX adapter: audio.lm2:30987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30987)

- [`audio\dsp\resamp_rrrf_get_num_output`](../../docs/core_catalog/bindings/audio.lm2#L24332)

  Get the number of output samples given current state and input buffer size.

  **Call shape [`resamp_rrrf_get_num_output`](../../docs/core_catalog/bindings/audio.lm2#L24332):**

  ```lm2
  audio\dsp\liquid_dsp\resamp_rrrf_get_num_output(input__q input__num_input)
  ```

  **C implementation:** [resamp.fixed.proto.c:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=en#line-266)

  Source: [liquid.h:5157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5157) · [LMX adapter: audio.lm2:24324](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24324) · [liquid.h:5192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5192) · [LMX adapter: audio.lm2:24324](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24324)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5a0081615ff43819).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5192 (liquid_dsp: resamp_rrrf_get_num_output)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5192) · [LMX adapter: audio.lm2:24324](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24324)

- [`audio\dsp\resamp_rrrf_get_rate`](../../docs/core_catalog/bindings/audio.lm2#L30958)

  Get rate of arbitrary resampler

  **Call shape [`resamp_rrrf_get_rate`](../../docs/core_catalog/bindings/audio.lm2#L30958):**

  ```lm2
  audio\dsp\liquid_dsp\resamp_rrrf_get_rate(input__q)
  ```

  **C implementation:** [resamp.fixed.proto.c:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=en#line-215)

  Source: [liquid.h:5136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5136) · [LMX adapter: audio.lm2:30951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30951) · [liquid.h:5192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5192) · [LMX adapter: audio.lm2:30951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30951)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_df32dbadb8c99c1f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5192 (liquid_dsp: resamp_rrrf_get_rate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5192) · [LMX adapter: audio.lm2:30951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30951)

- [`audio\dsp\resamp_rrrf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L24298)

  Get output scaling for resampler

  **Call shape [`resamp_rrrf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L24298):**

  ```lm2
  audio\dsp\liquid_dsp\resamp_rrrf_get_scale(input__q input__scale)
  ```

  Source: [liquid.h:5124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5124) · [LMX adapter: audio.lm2:24290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24290) · [liquid.h:5192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5192) · [LMX adapter: audio.lm2:24290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24290)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f4078595de5d3916).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5192 (liquid_dsp: resamp_rrrf_get_scale)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5192) · [LMX adapter: audio.lm2:24290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24290)

- [`audio\dsp\resamp_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L30976)

  Print resamp object internals to stdout

  **Call shape [`resamp_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L30976):**

  ```lm2
  audio\dsp\liquid_dsp\resamp_rrrf_print(input__q)
  ```

  **C implementation:** [resamp.fixed.proto.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=en#line-169)

  Source: [liquid.h:5109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5109) · [LMX adapter: audio.lm2:30962](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30962) · [liquid.h:5192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5192) · [LMX adapter: audio.lm2:30962](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30962)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_57dd1946a51f8d35).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5192 (liquid_dsp: resamp_rrrf_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5192) · [LMX adapter: audio.lm2:30962](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30962)

- [`audio\dsp\resamp_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L30983)

  Reset resamp object internals

  **Call shape [`resamp_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L30983):**

  ```lm2
  audio\dsp\liquid_dsp\resamp_rrrf_reset(input__q)
  ```

  **C implementation:** [resamp.fixed.proto.c:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=en#line-177)

  Source: [liquid.h:5112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5112) · [LMX adapter: audio.lm2:30962](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30962) · [liquid.h:5192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5192) · [LMX adapter: audio.lm2:30962](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30962)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d57ddb1b95085aa8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5192 (liquid_dsp: resamp_rrrf_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5192) · [LMX adapter: audio.lm2:30962](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30962)

- [`audio\dsp\resamp_rrrf_set_rate`](../../docs/core_catalog/bindings/audio.lm2#L24243)

  Set rate of arbitrary resampler

  **Call shape [`resamp_rrrf_set_rate`](../../docs/core_catalog/bindings/audio.lm2#L24243):**

  ```lm2
  audio\dsp\liquid_dsp\resamp_rrrf_set_rate(input__q input__rate)
  ```

  **C implementation:** [resamp.fixed.proto.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=en#line-195)

  Source: [liquid.h:5130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5130) · [LMX adapter: audio.lm2:24235](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24235) · [liquid.h:5192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5192) · [LMX adapter: audio.lm2:24235](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24235)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4b4212de6300ac2d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5192 (liquid_dsp: resamp_rrrf_set_rate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5192) · [LMX adapter: audio.lm2:24235](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24235)

- [`audio\dsp\resamp_rrrf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L24255)

  Set output scaling for resampler

  **Call shape [`resamp_rrrf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L24255):**

  ```lm2
  audio\dsp\liquid_dsp\resamp_rrrf_set_scale(input__q input__scale)
  ```

  Source: [liquid.h:5118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5118) · [LMX adapter: audio.lm2:24247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24247) · [liquid.h:5192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5192) · [LMX adapter: audio.lm2:24247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24247)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4b9cc68419a514f8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5192 (liquid_dsp: resamp_rrrf_set_scale)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5192) · [LMX adapter: audio.lm2:24247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24247)

- [`audio\dsp\resamp_rrrf_set_timing_phase`](../../docs/core_catalog/bindings/audio.lm2#L24267)

  Set resampling timing phase

  **Call shape [`resamp_rrrf_set_timing_phase`](../../docs/core_catalog/bindings/audio.lm2#L24267):**

  ```lm2
  audio\dsp\liquid_dsp\resamp_rrrf_set_timing_phase(input__q input__tau)
  ```

  **C implementation:** [resamp.fixed.proto.c:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=en#line-235)

  Source: [liquid.h:5145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5145) · [LMX adapter: audio.lm2:24259](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24259) · [liquid.h:5192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5192) · [LMX adapter: audio.lm2:24259](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24259)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c279993f615c7f0c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5192 (liquid_dsp: resamp_rrrf_set_timing_phase)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5192) · [LMX adapter: audio.lm2:24259](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24259)

<a id="family-dsp-rresamp"></a>
### Rational rate ratios

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_interp`, `_decim` | Integers P and Q: output/input sample-rate ratio is P/Q. |
| `_x`, `_y`, `_n` | `execute` converts Q input samples to P outputs; `execute_block` repeats this `_n` times. |
| `_buf` | For `write`, an input block of `get_decim` samples after removing common factors of P and Q. |
| `_h`, `_m` | Prototype coefficients and semi-length; explicit coefficients have size `2×_interp×_m`. |
| `_bw`, `_as`, `_beta`, `_type` | Normalized bandwidth, attenuation in dB, roll-off and prototype type. |
| `_scale` | Output-sample scale: a value for `set_scale`, a result location for `get_scale`. |

- [`audio\dsp\rresamp_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L31016)

  Copy object including all internal objects and state

  **Call shape [`rresamp_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L31016):**

  ```lm2
  audio\dsp\liquid_dsp\rresamp_cccf_copy(input__q)
  ```

  **C implementation:** [rresamp.proto.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-190)

  Source: [liquid.h:4961](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4961) · [LMX adapter: audio.lm2:31009](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31009) · [liquid.h:5061](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5061) · [LMX adapter: audio.lm2:31009](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31009)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1b0ef4915d4a719b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5061 (liquid_dsp: rresamp_cccf_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5061) · [LMX adapter: audio.lm2:31009](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31009)

- [`audio\dsp\rresamp_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L28059)

  Create rational-rate resampler object from external coefficients to resample at an exact rate \(P/Q\) = interp/decim. Note that to preserve the input filter coefficients, the greatest common divisor (gcd) is not removed internally from interp and decim when this method is called.

  **Call shape [`rresamp_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L28059):**

  ```lm2
  audio\dsp\liquid_dsp\rresamp_cccf_create(input__interp input__decim input__m input__h)
  ```

  **C implementation:** [rresamp.proto.c:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-50)

  Source: [liquid.h:4894](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4894) · [LMX adapter: audio.lm2:28045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28045) · [liquid.h:5061](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5061) · [LMX adapter: audio.lm2:28045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28045)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_99db3d72da60c3f6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5061 (liquid_dsp: rresamp_cccf_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5061) · [LMX adapter: audio.lm2:28045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28045)

- [`audio\dsp\rresamp_cccf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L32924)

  Create rational resampler object with a specified resampling rate of exactly interp/decim with default parameters. This is a simplified method to provide a basic resampler with a baseline set of parameters abstracting away some of the complexities with the filterbank design. The default parameters are m = 12 (filter semi-length), bw = 0.5 (filter bandwidth), and as = 60 dB (filter stop-band attenuation)

  **Call shape [`rresamp_cccf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L32924):**

  ```lm2
  audio\dsp\liquid_dsp\rresamp_cccf_create_default(input__interp input__decim)
  ```

  **C implementation:** [rresamp.proto.c:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-177)

  Source: [liquid.h:4947](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4947) · [LMX adapter: audio.lm2:32913](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32913) · [liquid.h:5061](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5061) · [LMX adapter: audio.lm2:32913](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32913)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f3ba1caee7659e07).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5061 (liquid_dsp: rresamp_cccf_create_default)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5061) · [LMX adapter: audio.lm2:32913](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32913)

- [`audio\dsp\rresamp_cccf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L27947)

  Create rational-rate resampler object from filter prototype to resample at an exact rate \(P/Q\) = interp/decim. Note that because the filter coefficients are computed internally here, the greatest common divisor (gcd) from _interp and _decim is internally removed to improve speed. the resampler is configured as an interpolator a value of 0.5 (critically filtered) or less is recommended. When the resampler is configured as a decimator, the critical bandwidth is 0.5*_interp/_decim. When _bw < 0, the object will use the appropriate critical bandwidth (interpolation or decimation), 0 < _bw <= 0.5

  **Call shape [`rresamp_cccf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L27947):**

  ```lm2
  audio\dsp\liquid_dsp\rresamp_cccf_create_kaiser(input__interp input__decim input__m input__bw input__as)
  ```

  **C implementation:** [rresamp.proto.c:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-86)

  Source: [liquid.h:4908](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4908) · [LMX adapter: audio.lm2:27931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27931) · [liquid.h:5061](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5061) · [LMX adapter: audio.lm2:27931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27931)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_fa325486585037f6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5061 (liquid_dsp: rresamp_cccf_create_kaiser)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5061) · [LMX adapter: audio.lm2:27931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27931)

- [`audio\dsp\rresamp_cccf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L17408)

  Create rational-rate resampler object from filter prototype to resample at an exact rate \(P/Q\) = interp/decim. Note that because the filter coefficients are computed internally here, the greatest common divisor (gcd) from _interp and _decim is internally removed to improve speed.

  **Call shape [`rresamp_cccf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L17408):**

  ```lm2
  audio\dsp\liquid_dsp\rresamp_cccf_create_prototype(input__type input__interp input__decim input__m input__beta)
  ```

  **C implementation:** [rresamp.proto.c:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-135)

  Source: [liquid.h:4931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4931) · [LMX adapter: audio.lm2:17392](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17392) · [liquid.h:5061](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5061) · [LMX adapter: audio.lm2:17392](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17392)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_90b4a7599fe071bf).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5061 (liquid_dsp: rresamp_cccf_create_prototype)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5061) · [LMX adapter: audio.lm2:17392](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17392)

- [`audio\dsp\rresamp_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L31038)

  Destroy resampler object, freeing all internal memory

  **Call shape [`rresamp_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L31038):**

  ```lm2
  audio\dsp\liquid_dsp\rresamp_cccf_destroy(input__q)
  ```

  **C implementation:** [rresamp.proto.c:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-206)

  Source: [liquid.h:4964](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4964) · [LMX adapter: audio.lm2:31031](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31031) · [liquid.h:5061](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5061) · [LMX adapter: audio.lm2:31031](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31031)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_49d501fe74413008).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5061 (liquid_dsp: rresamp_cccf_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5061) · [LMX adapter: audio.lm2:31031](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31031)

- [`audio\dsp\rresamp_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L24389)

  Execute rational-rate resampler on a block of input samples and store the resulting samples in the output array. Note that the size of the input and output buffers correspond to the values of the interpolation and decimation rates (\(P\) and \(Q\), respectively) passed when the object was created, even if they share a common divisor. Internally the rational resampler reduces \(P\) and \(Q\) by their greatest common denominator to reduce processing; however sometimes it is convenient to create the object based on expected output/input block sizes.

  **Call shape [`rresamp_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L24389):**

  ```lm2
  audio\dsp\liquid_dsp\rresamp_cccf_execute(input__q input__x input__y)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Execute rational-rate resampler on a block of input samples and store the resulting samples in the output array. Note that the size of the input and output buffers correspond to the values of the interpolation and decimation rates (\(P\) and \(Q\), respectively) passed when the object was created, even if they share a common divisor. Internally the rational resampler reduces \(P\) and \(Q\) by their greatest common denominator to reduce processing; however sometimes it is convenient to create the object based on expected output/input block sizes.

  This expectation is preserved. So if an object is created with an interpolation rate \(P=80\) and a decimation rate \(Q=72\), the object will internally set \(P=10\) and \(Q=9\) (with a g.c.d of 8); however when "execute" is called the resampler will still expect an input buffer of 72 and an output buffer of 80.

  </details>

  **C implementation:** [rresamp.proto.c:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-307)

  Source: [liquid.h:5019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5019) · [LMX adapter: audio.lm2:24376](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24376) · [liquid.h:5061](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5061) · [LMX adapter: audio.lm2:24376](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24376)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b2dcd80890ea562b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5061 (liquid_dsp: rresamp_cccf_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5061) · [LMX adapter: audio.lm2:24376](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24376)

- [`audio\dsp\rresamp_cccf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L24406)

  Execute on a block of samples

  **Call shape [`rresamp_cccf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L24406):**

  ```lm2
  audio\dsp\liquid_dsp\rresamp_cccf_execute_block(input__q input__x input__n input__y)
  ```

  **C implementation:** [rresamp.proto.c:329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-329)

  Source: [liquid.h:5041](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5041) · [LMX adapter: audio.lm2:24394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24394) · [liquid.h:5061](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5061) · [LMX adapter: audio.lm2:24394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24394)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d8a537a3bed55453).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5061 (liquid_dsp: rresamp_cccf_execute_block)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5061) · [LMX adapter: audio.lm2:24394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24394)

- [`audio\dsp\rresamp_cccf_get_P`](../../docs/core_catalog/bindings/audio.lm2#L31063)

  Get original interpolation factor when object was created, before removing greatest common divisor

  **Call shape [`rresamp_cccf_get_P`](../../docs/core_catalog/bindings/audio.lm2#L31063):**

  ```lm2
  audio\dsp\liquid_dsp\rresamp_cccf_get_P(input__q)
  ```

  **C implementation:** [rresamp.proto.c:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-268)

  Source: [liquid.h:4988](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4988) · [LMX adapter: audio.lm2:31056](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31056) · [liquid.h:5061](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5061) · [LMX adapter: audio.lm2:31056](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31056)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e5df59ead0d9acdd).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5061 (liquid_dsp: rresamp_cccf_get_P)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5061) · [LMX adapter: audio.lm2:31056](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31056)

- [`audio\dsp\rresamp_cccf_get_Q`](../../docs/core_catalog/bindings/audio.lm2#L31070)

  Get original decimation factor \(Q\) when object was created before removing greatest common divisor

  **Call shape [`rresamp_cccf_get_Q`](../../docs/core_catalog/bindings/audio.lm2#L31070):**

  ```lm2
  audio\dsp\liquid_dsp\rresamp_cccf_get_Q(input__q)
  ```

  **C implementation:** [rresamp.proto.c:280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-280)

  Source: [liquid.h:4996](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4996) · [LMX adapter: audio.lm2:31056](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31056) · [liquid.h:5061](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5061) · [LMX adapter: audio.lm2:31056](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31056)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d8553f2a50de95ae).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5061 (liquid_dsp: rresamp_cccf_get_Q)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5061) · [LMX adapter: audio.lm2:31056](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31056)

- [`audio\dsp\rresamp_cccf_get_block_len`](../../docs/core_catalog/bindings/audio.lm2#L31078)

  Get block length (e.g. greatest common divisor) between original interpolation rate \(P\) and decimation rate \(Q\) values

  **Call shape [`rresamp_cccf_get_block_len`](../../docs/core_catalog/bindings/audio.lm2#L31078):**

  ```lm2
  audio\dsp\liquid_dsp\rresamp_cccf_get_block_len(input__q)
  ```

  **C implementation:** [rresamp.proto.c:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-256)

  Source: [liquid.h:5004](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5004) · [LMX adapter: audio.lm2:31056](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31056) · [liquid.h:5061](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5061) · [LMX adapter: audio.lm2:31056](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31056)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_424dcf73dadb035d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5061 (liquid_dsp: rresamp_cccf_get_block_len)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5061) · [LMX adapter: audio.lm2:31056](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31056)

- [`audio\dsp\rresamp_cccf_get_decim`](../../docs/core_catalog/bindings/audio.lm2#L31085)

  Get internal decimation factor of resampler, \(Q\), after removing greatest common divisor

  **Call shape [`rresamp_cccf_get_decim`](../../docs/core_catalog/bindings/audio.lm2#L31085):**

  ```lm2
  audio\dsp\liquid_dsp\rresamp_cccf_get_decim(input__q)
  ```

  **C implementation:** [rresamp.proto.c:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-286)

  Source: [liquid.h:5000](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5000) · [LMX adapter: audio.lm2:31056](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31056) · [liquid.h:5061](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5061) · [LMX adapter: audio.lm2:31056](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31056)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3dc45252da98728f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5061 (liquid_dsp: rresamp_cccf_get_decim)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5061) · [LMX adapter: audio.lm2:31056](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31056)

- [`audio\dsp\rresamp_cccf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L31092)

  Get resampler delay (filter semi-length \(m\))

  **Call shape [`rresamp_cccf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L31092):**

  ```lm2
  audio\dsp\liquid_dsp\rresamp_cccf_get_delay(input__q)
  ```

  **C implementation:** [rresamp.proto.c:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-250)

  Source: [liquid.h:4985](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4985) · [LMX adapter: audio.lm2:31056](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31056) · [liquid.h:5061](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5061) · [LMX adapter: audio.lm2:31056](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31056)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2fd5b344ef20bd08).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5061 (liquid_dsp: rresamp_cccf_get_delay)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5061) · [LMX adapter: audio.lm2:31056](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31056)

- [`audio\dsp\rresamp_cccf_get_interp`](../../docs/core_catalog/bindings/audio.lm2#L31099)

  Get internal interpolation factor of resampler, \(P\), after removing greatest common divisor

  **Call shape [`rresamp_cccf_get_interp`](../../docs/core_catalog/bindings/audio.lm2#L31099):**

  ```lm2
  audio\dsp\liquid_dsp\rresamp_cccf_get_interp(input__q)
  ```

  **C implementation:** [rresamp.proto.c:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-274)

  Source: [liquid.h:4992](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4992) · [LMX adapter: audio.lm2:31056](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31056) · [liquid.h:5061](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5061) · [LMX adapter: audio.lm2:31056](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31056)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_03871d04a9be81ed).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5061 (liquid_dsp: rresamp_cccf_get_interp)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5061) · [LMX adapter: audio.lm2:31056](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31056)

- [`audio\dsp\rresamp_cccf_get_rate`](../../docs/core_catalog/bindings/audio.lm2#L31027)

  Get rate of resampler, \(r = P/Q\) = interp/decim

  **Call shape [`rresamp_cccf_get_rate`](../../docs/core_catalog/bindings/audio.lm2#L31027):**

  ```lm2
  audio\dsp\liquid_dsp\rresamp_cccf_get_rate(input__q)
  ```

  <a id="worked-capi_e444deeb6fa5f4a7"></a>
  **LMX example · `rresamp_cccf_get_rate`**

  Measure how far the result of `rresamp_cccf_get_rate` lies from `reference`.

  ```lm2
  float: observed := audio\dsp\liquid_dsp\rresamp_cccf_get_rate(_q)
  float: difference := observed - reference
  ```

  The sign gives the direction. For 2.5 and 2 the difference is 0.5.

  **C implementation:** [rresamp.proto.c:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-262)

  Source: [liquid.h:5008](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5008) · [LMX adapter: audio.lm2:31020](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31020) · [liquid.h:5061](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5061) · [LMX adapter: audio.lm2:31020](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31020)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e444deeb6fa5f4a7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5061 (liquid_dsp: rresamp_cccf_get_rate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5061) · [LMX adapter: audio.lm2:31020](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31020)

- [`audio\dsp\rresamp_cccf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L24371)

  Get output scaling for filter

  **Call shape [`rresamp_cccf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L24371):**

  ```lm2
  audio\dsp\liquid_dsp\rresamp_cccf_get_scale(input__q input__scale)
  ```

  **C implementation:** [rresamp.proto.c:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-243)

  Source: [liquid.h:4979](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4979) · [LMX adapter: audio.lm2:24363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24363) · [liquid.h:5061](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5061) · [LMX adapter: audio.lm2:24363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24363)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4f95f210b79c8ead).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5061 (liquid_dsp: rresamp_cccf_get_scale)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5061) · [LMX adapter: audio.lm2:24363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24363)

- [`audio\dsp\rresamp_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L31045)

  Print resampler object internals to stdout

  **Call shape [`rresamp_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L31045):**

  ```lm2
  audio\dsp\liquid_dsp\rresamp_cccf_print(input__q)
  ```

  **C implementation:** [rresamp.proto.c:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-217)

  Source: [liquid.h:4967](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4967) · [LMX adapter: audio.lm2:31031](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31031) · [liquid.h:5061](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5061) · [LMX adapter: audio.lm2:31031](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31031)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c5bd053029834794).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5061 (liquid_dsp: rresamp_cccf_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5061) · [LMX adapter: audio.lm2:31031](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31031)

- [`audio\dsp\rresamp_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L31052)

  Reset resampler object internals

  **Call shape [`rresamp_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L31052):**

  ```lm2
  audio\dsp\liquid_dsp\rresamp_cccf_reset(input__q)
  ```

  **C implementation:** [rresamp.proto.c:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-225)

  Source: [liquid.h:4970](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4970) · [LMX adapter: audio.lm2:31031](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31031) · [liquid.h:5061](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5061) · [LMX adapter: audio.lm2:31031](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31031)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6daac952aa266035).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5061 (liquid_dsp: rresamp_cccf_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5061) · [LMX adapter: audio.lm2:31031](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31031)

- [`audio\dsp\rresamp_cccf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L24345)

  Set output scaling for filter, default: \( 2 w \sqrt{P/Q} \)

  **Call shape [`rresamp_cccf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L24345):**

  ```lm2
  audio\dsp\liquid_dsp\rresamp_cccf_set_scale(input__q input__scale)
  ```

  **C implementation:** [rresamp.proto.c:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-234)

  Source: [liquid.h:4973](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4973) · [LMX adapter: audio.lm2:24337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24337) · [liquid.h:5061](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5061) · [LMX adapter: audio.lm2:24337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24337)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_16cbfa80912b7b95).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5061 (liquid_dsp: rresamp_cccf_set_scale)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5061) · [LMX adapter: audio.lm2:24337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24337)

- [`audio\dsp\rresamp_cccf_write`](../../docs/core_catalog/bindings/audio.lm2#L24359)

  Write \(Q\) input samples (after removing greatest common divisor) into buffer, but do not compute output. This effectively updates the internal state of the resampler.

  **Call shape [`rresamp_cccf_write`](../../docs/core_catalog/bindings/audio.lm2#L24359):**

  ```lm2
  audio\dsp\liquid_dsp\rresamp_cccf_write(input__q input__buf)
  ```

  **C implementation:** [rresamp.proto.c:296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-296)

  Source: [liquid.h:5011](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5011) · [LMX adapter: audio.lm2:24350](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24350) · [liquid.h:5061](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5061) · [LMX adapter: audio.lm2:24350](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24350)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6f30ee2583c99193).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5061 (liquid_dsp: rresamp_cccf_write)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5061) · [LMX adapter: audio.lm2:24350](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24350)

- [`audio\dsp\rresamp_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L31121)

  Copy object including all internal objects and state

  **Call shape [`rresamp_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L31121):**

  ```lm2
  audio\dsp\liquid_dsp\rresamp_crcf_copy(input__q)
  ```

  **C implementation:** [rresamp.proto.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-190)

  Source: [liquid.h:4961](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4961) · [LMX adapter: audio.lm2:31114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31114) · [liquid.h:5056](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5056) · [LMX adapter: audio.lm2:31114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31114)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2cd8520efdec585e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5056 (liquid_dsp: rresamp_crcf_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5056) · [LMX adapter: audio.lm2:31114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31114)

- [`audio\dsp\rresamp_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L28022)

  Create rational-rate resampler object from external coefficients to resample at an exact rate \(P/Q\) = interp/decim. Note that to preserve the input filter coefficients, the greatest common divisor (gcd) is not removed internally from interp and decim when this method is called.

  **Call shape [`rresamp_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L28022):**

  ```lm2
  audio\dsp\liquid_dsp\rresamp_crcf_create(input__interp input__decim input__m input__h)
  ```

  **C implementation:** [rresamp.proto.c:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-50)

  Source: [liquid.h:4894](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4894) · [LMX adapter: audio.lm2:28008](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28008) · [liquid.h:5056](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5056) · [LMX adapter: audio.lm2:28008](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28008)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2b40abe2fb118dc3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5056 (liquid_dsp: rresamp_crcf_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5056) · [LMX adapter: audio.lm2:28008](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28008)

- [`audio\dsp\rresamp_crcf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L32939)

  Create rational resampler object with a specified resampling rate of exactly interp/decim with default parameters. This is a simplified method to provide a basic resampler with a baseline set of parameters abstracting away some of the complexities with the filterbank design. The default parameters are m = 12 (filter semi-length), bw = 0.5 (filter bandwidth), and as = 60 dB (filter stop-band attenuation)

  **Call shape [`rresamp_crcf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L32939):**

  ```lm2
  audio\dsp\liquid_dsp\rresamp_crcf_create_default(input__interp input__decim)
  ```

  **C implementation:** [rresamp.proto.c:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-177)

  Source: [liquid.h:4947](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4947) · [LMX adapter: audio.lm2:32928](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32928) · [liquid.h:5056](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5056) · [LMX adapter: audio.lm2:32928](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32928)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1ddfa74e1248befc).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5056 (liquid_dsp: rresamp_crcf_create_default)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5056) · [LMX adapter: audio.lm2:32928](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32928)

- [`audio\dsp\rresamp_crcf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L27967)

  Create rational-rate resampler object from filter prototype to resample at an exact rate \(P/Q\) = interp/decim. Note that because the filter coefficients are computed internally here, the greatest common divisor (gcd) from _interp and _decim is internally removed to improve speed. the resampler is configured as an interpolator a value of 0.5 (critically filtered) or less is recommended. When the resampler is configured as a decimator, the critical bandwidth is 0.5*_interp/_decim. When _bw < 0, the object will use the appropriate critical bandwidth (interpolation or decimation), 0 < _bw <= 0.5

  **Call shape [`rresamp_crcf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L27967):**

  ```lm2
  audio\dsp\liquid_dsp\rresamp_crcf_create_kaiser(input__interp input__decim input__m input__bw input__as)
  ```

  **C implementation:** [rresamp.proto.c:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-86)

  Source: [liquid.h:4908](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4908) · [LMX adapter: audio.lm2:27951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27951) · [liquid.h:5056](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5056) · [LMX adapter: audio.lm2:27951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27951)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2844b6f54dab6965).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5056 (liquid_dsp: rresamp_crcf_create_kaiser)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5056) · [LMX adapter: audio.lm2:27951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27951)

- [`audio\dsp\rresamp_crcf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L17428)

  Create rational-rate resampler object from filter prototype to resample at an exact rate \(P/Q\) = interp/decim. Note that because the filter coefficients are computed internally here, the greatest common divisor (gcd) from _interp and _decim is internally removed to improve speed.

  **Call shape [`rresamp_crcf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L17428):**

  ```lm2
  audio\dsp\liquid_dsp\rresamp_crcf_create_prototype(input__type input__interp input__decim input__m input__beta)
  ```

  **C implementation:** [rresamp.proto.c:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-135)

  Source: [liquid.h:4931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4931) · [LMX adapter: audio.lm2:17412](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17412) · [liquid.h:5056](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5056) · [LMX adapter: audio.lm2:17412](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17412)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5631912ddda7f604).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5056 (liquid_dsp: rresamp_crcf_create_prototype)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5056) · [LMX adapter: audio.lm2:17412](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17412)

- [`audio\dsp\rresamp_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L31143)

  Destroy resampler object, freeing all internal memory

  **Call shape [`rresamp_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L31143):**

  ```lm2
  audio\dsp\liquid_dsp\rresamp_crcf_destroy(input__q)
  ```

  **C implementation:** [rresamp.proto.c:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-206)

  Source: [liquid.h:4964](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4964) · [LMX adapter: audio.lm2:31136](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31136) · [liquid.h:5056](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5056) · [LMX adapter: audio.lm2:31136](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31136)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_45e784357f67f5ae).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5056 (liquid_dsp: rresamp_crcf_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5056) · [LMX adapter: audio.lm2:31136](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31136)

- [`audio\dsp\rresamp_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L24464)

  Execute rational-rate resampler on a block of input samples and store the resulting samples in the output array. Note that the size of the input and output buffers correspond to the values of the interpolation and decimation rates (\(P\) and \(Q\), respectively) passed when the object was created, even if they share a common divisor. Internally the rational resampler reduces \(P\) and \(Q\) by their greatest common denominator to reduce processing; however sometimes it is convenient to create the object based on expected output/input block sizes.

  **Call shape [`rresamp_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L24464):**

  ```lm2
  audio\dsp\liquid_dsp\rresamp_crcf_execute(input__q input__x input__y)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Execute rational-rate resampler on a block of input samples and store the resulting samples in the output array. Note that the size of the input and output buffers correspond to the values of the interpolation and decimation rates (\(P\) and \(Q\), respectively) passed when the object was created, even if they share a common divisor. Internally the rational resampler reduces \(P\) and \(Q\) by their greatest common denominator to reduce processing; however sometimes it is convenient to create the object based on expected output/input block sizes.

  This expectation is preserved. So if an object is created with an interpolation rate \(P=80\) and a decimation rate \(Q=72\), the object will internally set \(P=10\) and \(Q=9\) (with a g.c.d of 8); however when "execute" is called the resampler will still expect an input buffer of 72 and an output buffer of 80.

  </details>

  **C implementation:** [rresamp.proto.c:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-307)

  Source: [liquid.h:5019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5019) · [LMX adapter: audio.lm2:24451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24451) · [liquid.h:5056](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5056) · [LMX adapter: audio.lm2:24451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24451)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ec2662f8f121addc).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5056 (liquid_dsp: rresamp_crcf_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5056) · [LMX adapter: audio.lm2:24451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24451)

- [`audio\dsp\rresamp_crcf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L24481)

  Execute on a block of samples

  **Call shape [`rresamp_crcf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L24481):**

  ```lm2
  audio\dsp\liquid_dsp\rresamp_crcf_execute_block(input__q input__x input__n input__y)
  ```

  **C implementation:** [rresamp.proto.c:329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-329)

  Source: [liquid.h:5041](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5041) · [LMX adapter: audio.lm2:24469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24469) · [liquid.h:5056](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5056) · [LMX adapter: audio.lm2:24469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24469)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b49dca1afcefb3fd).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5056 (liquid_dsp: rresamp_crcf_execute_block)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5056) · [LMX adapter: audio.lm2:24469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24469)

- [`audio\dsp\rresamp_crcf_get_P`](../../docs/core_catalog/bindings/audio.lm2#L31168)

  Get original interpolation factor when object was created, before removing greatest common divisor

  **Call shape [`rresamp_crcf_get_P`](../../docs/core_catalog/bindings/audio.lm2#L31168):**

  ```lm2
  audio\dsp\liquid_dsp\rresamp_crcf_get_P(input__q)
  ```

  **C implementation:** [rresamp.proto.c:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-268)

  Source: [liquid.h:4988](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4988) · [LMX adapter: audio.lm2:31161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31161) · [liquid.h:5056](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5056) · [LMX adapter: audio.lm2:31161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31161)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9c7d48f559558089).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5056 (liquid_dsp: rresamp_crcf_get_P)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5056) · [LMX adapter: audio.lm2:31161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31161)

- [`audio\dsp\rresamp_crcf_get_Q`](../../docs/core_catalog/bindings/audio.lm2#L31175)

  Get original decimation factor \(Q\) when object was created before removing greatest common divisor

  **Call shape [`rresamp_crcf_get_Q`](../../docs/core_catalog/bindings/audio.lm2#L31175):**

  ```lm2
  audio\dsp\liquid_dsp\rresamp_crcf_get_Q(input__q)
  ```

  **C implementation:** [rresamp.proto.c:280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-280)

  Source: [liquid.h:4996](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4996) · [LMX adapter: audio.lm2:31161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31161) · [liquid.h:5056](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5056) · [LMX adapter: audio.lm2:31161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31161)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1a3d051f08f9dfa3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5056 (liquid_dsp: rresamp_crcf_get_Q)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5056) · [LMX adapter: audio.lm2:31161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31161)

- [`audio\dsp\rresamp_crcf_get_block_len`](../../docs/core_catalog/bindings/audio.lm2#L31183)

  Get block length (e.g. greatest common divisor) between original interpolation rate \(P\) and decimation rate \(Q\) values

  **Call shape [`rresamp_crcf_get_block_len`](../../docs/core_catalog/bindings/audio.lm2#L31183):**

  ```lm2
  audio\dsp\liquid_dsp\rresamp_crcf_get_block_len(input__q)
  ```

  **C implementation:** [rresamp.proto.c:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-256)

  Source: [liquid.h:5004](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5004) · [LMX adapter: audio.lm2:31161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31161) · [liquid.h:5056](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5056) · [LMX adapter: audio.lm2:31161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31161)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0ba3eee49c07751d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5056 (liquid_dsp: rresamp_crcf_get_block_len)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5056) · [LMX adapter: audio.lm2:31161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31161)

- [`audio\dsp\rresamp_crcf_get_decim`](../../docs/core_catalog/bindings/audio.lm2#L31190)

  Get internal decimation factor of resampler, \(Q\), after removing greatest common divisor

  **Call shape [`rresamp_crcf_get_decim`](../../docs/core_catalog/bindings/audio.lm2#L31190):**

  ```lm2
  audio\dsp\liquid_dsp\rresamp_crcf_get_decim(input__q)
  ```

  **C implementation:** [rresamp.proto.c:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-286)

  Source: [liquid.h:5000](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5000) · [LMX adapter: audio.lm2:31161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31161) · [liquid.h:5056](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5056) · [LMX adapter: audio.lm2:31161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31161)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c8b860460062a3c5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5056 (liquid_dsp: rresamp_crcf_get_decim)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5056) · [LMX adapter: audio.lm2:31161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31161)

- [`audio\dsp\rresamp_crcf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L31197)

  Get resampler delay (filter semi-length \(m\))

  **Call shape [`rresamp_crcf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L31197):**

  ```lm2
  audio\dsp\liquid_dsp\rresamp_crcf_get_delay(input__q)
  ```

  **C implementation:** [rresamp.proto.c:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-250)

  Source: [liquid.h:4985](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4985) · [LMX adapter: audio.lm2:31161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31161) · [liquid.h:5056](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5056) · [LMX adapter: audio.lm2:31161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31161)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_fbdd41ab50e2ee6e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5056 (liquid_dsp: rresamp_crcf_get_delay)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5056) · [LMX adapter: audio.lm2:31161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31161)

- [`audio\dsp\rresamp_crcf_get_interp`](../../docs/core_catalog/bindings/audio.lm2#L31204)

  Get internal interpolation factor of resampler, \(P\), after removing greatest common divisor

  **Call shape [`rresamp_crcf_get_interp`](../../docs/core_catalog/bindings/audio.lm2#L31204):**

  ```lm2
  audio\dsp\liquid_dsp\rresamp_crcf_get_interp(input__q)
  ```

  **C implementation:** [rresamp.proto.c:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-274)

  Source: [liquid.h:4992](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4992) · [LMX adapter: audio.lm2:31161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31161) · [liquid.h:5056](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5056) · [LMX adapter: audio.lm2:31161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31161)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b1558c41981983e9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5056 (liquid_dsp: rresamp_crcf_get_interp)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5056) · [LMX adapter: audio.lm2:31161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31161)

- [`audio\dsp\rresamp_crcf_get_rate`](../../docs/core_catalog/bindings/audio.lm2#L31132)

  Get rate of resampler, \(r = P/Q\) = interp/decim

  **Call shape [`rresamp_crcf_get_rate`](../../docs/core_catalog/bindings/audio.lm2#L31132):**

  ```lm2
  audio\dsp\liquid_dsp\rresamp_crcf_get_rate(input__q)
  ```

  **C implementation:** [rresamp.proto.c:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-262)

  Source: [liquid.h:5008](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5008) · [LMX adapter: audio.lm2:31125](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31125) · [liquid.h:5056](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5056) · [LMX adapter: audio.lm2:31125](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31125)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2718894cb2e7d58e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5056 (liquid_dsp: rresamp_crcf_get_rate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5056) · [LMX adapter: audio.lm2:31125](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31125)

- [`audio\dsp\rresamp_crcf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L24432)

  Get output scaling for filter

  **Call shape [`rresamp_crcf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L24432):**

  ```lm2
  audio\dsp\liquid_dsp\rresamp_crcf_get_scale(input__q input__scale)
  ```

  **C implementation:** [rresamp.proto.c:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-243)

  Source: [liquid.h:4979](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4979) · [LMX adapter: audio.lm2:24424](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24424) · [liquid.h:5056](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5056) · [LMX adapter: audio.lm2:24424](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24424)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_42495804164d3e5c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5056 (liquid_dsp: rresamp_crcf_get_scale)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5056) · [LMX adapter: audio.lm2:24424](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24424)

- [`audio\dsp\rresamp_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L31150)

  Print resampler object internals to stdout

  **Call shape [`rresamp_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L31150):**

  ```lm2
  audio\dsp\liquid_dsp\rresamp_crcf_print(input__q)
  ```

  **C implementation:** [rresamp.proto.c:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-217)

  Source: [liquid.h:4967](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4967) · [LMX adapter: audio.lm2:31136](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31136) · [liquid.h:5056](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5056) · [LMX adapter: audio.lm2:31136](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31136)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6114fe9a65f4c3d0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5056 (liquid_dsp: rresamp_crcf_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5056) · [LMX adapter: audio.lm2:31136](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31136)

- [`audio\dsp\rresamp_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L31157)

  Reset resampler object internals

  **Call shape [`rresamp_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L31157):**

  ```lm2
  audio\dsp\liquid_dsp\rresamp_crcf_reset(input__q)
  ```

  **C implementation:** [rresamp.proto.c:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-225)

  Source: [liquid.h:4970](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4970) · [LMX adapter: audio.lm2:31136](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31136) · [liquid.h:5056](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5056) · [LMX adapter: audio.lm2:31136](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31136)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b4db84657fc13b6b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5056 (liquid_dsp: rresamp_crcf_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5056) · [LMX adapter: audio.lm2:31136](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31136)

- [`audio\dsp\rresamp_crcf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L24419)

  Set output scaling for filter, default: \( 2 w \sqrt{P/Q} \)

  **Call shape [`rresamp_crcf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L24419):**

  ```lm2
  audio\dsp\liquid_dsp\rresamp_crcf_set_scale(input__q input__scale)
  ```

  **C implementation:** [rresamp.proto.c:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-234)

  Source: [liquid.h:4973](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4973) · [LMX adapter: audio.lm2:24411](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24411) · [liquid.h:5056](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5056) · [LMX adapter: audio.lm2:24411](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24411)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_15b8a0bdc6287d9a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5056 (liquid_dsp: rresamp_crcf_set_scale)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5056) · [LMX adapter: audio.lm2:24411](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24411)

- [`audio\dsp\rresamp_crcf_write`](../../docs/core_catalog/bindings/audio.lm2#L24446)

  Write \(Q\) input samples (after removing greatest common divisor) into buffer, but do not compute output. This effectively updates the internal state of the resampler.

  **Call shape [`rresamp_crcf_write`](../../docs/core_catalog/bindings/audio.lm2#L24446):**

  ```lm2
  audio\dsp\liquid_dsp\rresamp_crcf_write(input__q input__buf)
  ```

  **C implementation:** [rresamp.proto.c:296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-296)

  Source: [liquid.h:5011](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5011) · [LMX adapter: audio.lm2:24437](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24437) · [liquid.h:5056](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5056) · [LMX adapter: audio.lm2:24437](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24437)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_fbee1878a83cc17c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5056 (liquid_dsp: rresamp_crcf_write)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5056) · [LMX adapter: audio.lm2:24437](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24437)

- [`audio\dsp\rresamp_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L31226)

  Copy object including all internal objects and state

  **Call shape [`rresamp_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L31226):**

  ```lm2
  audio\dsp\liquid_dsp\rresamp_rrrf_copy(input__q)
  ```

  **C implementation:** [rresamp.proto.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-190)

  Source: [liquid.h:4961](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4961) · [LMX adapter: audio.lm2:31219](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31219) · [liquid.h:5051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5051) · [LMX adapter: audio.lm2:31219](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31219)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9d444744228ba1b9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5051 (liquid_dsp: rresamp_rrrf_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5051) · [LMX adapter: audio.lm2:31219](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31219)

- [`audio\dsp\rresamp_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L28040)

  Create rational-rate resampler object from external coefficients to resample at an exact rate \(P/Q\) = interp/decim. Note that to preserve the input filter coefficients, the greatest common divisor (gcd) is not removed internally from interp and decim when this method is called.

  **Call shape [`rresamp_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L28040):**

  ```lm2
  audio\dsp\liquid_dsp\rresamp_rrrf_create(input__interp input__decim input__m input__h)
  ```

  **C implementation:** [rresamp.proto.c:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-50)

  Source: [liquid.h:4894](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4894) · [LMX adapter: audio.lm2:28026](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28026) · [liquid.h:5051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5051) · [LMX adapter: audio.lm2:28026](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28026)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_75ff3a875062fbad).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5051 (liquid_dsp: rresamp_rrrf_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5051) · [LMX adapter: audio.lm2:28026](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28026)

- [`audio\dsp\rresamp_rrrf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L32954)

  Create rational resampler object with a specified resampling rate of exactly interp/decim with default parameters. This is a simplified method to provide a basic resampler with a baseline set of parameters abstracting away some of the complexities with the filterbank design. The default parameters are m = 12 (filter semi-length), bw = 0.5 (filter bandwidth), and as = 60 dB (filter stop-band attenuation)

  **Call shape [`rresamp_rrrf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L32954):**

  ```lm2
  audio\dsp\liquid_dsp\rresamp_rrrf_create_default(input__interp input__decim)
  ```

  **C implementation:** [rresamp.proto.c:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-177)

  Source: [liquid.h:4947](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4947) · [LMX adapter: audio.lm2:32943](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32943) · [liquid.h:5051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5051) · [LMX adapter: audio.lm2:32943](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32943)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_401e1e0a21367f33).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5051 (liquid_dsp: rresamp_rrrf_create_default)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5051) · [LMX adapter: audio.lm2:32943](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32943)

- [`audio\dsp\rresamp_rrrf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L27987)

  Create rational-rate resampler object from filter prototype to resample at an exact rate \(P/Q\) = interp/decim. Note that because the filter coefficients are computed internally here, the greatest common divisor (gcd) from _interp and _decim is internally removed to improve speed. the resampler is configured as an interpolator a value of 0.5 (critically filtered) or less is recommended. When the resampler is configured as a decimator, the critical bandwidth is 0.5*_interp/_decim. When _bw < 0, the object will use the appropriate critical bandwidth (interpolation or decimation), 0 < _bw <= 0.5

  **Call shape [`rresamp_rrrf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L27987):**

  ```lm2
  audio\dsp\liquid_dsp\rresamp_rrrf_create_kaiser(input__interp input__decim input__m input__bw input__as)
  ```

  **C implementation:** [rresamp.proto.c:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-86)

  Source: [liquid.h:4908](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4908) · [LMX adapter: audio.lm2:27971](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27971) · [liquid.h:5051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5051) · [LMX adapter: audio.lm2:27971](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27971)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_79b6647595da3117).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5051 (liquid_dsp: rresamp_rrrf_create_kaiser)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5051) · [LMX adapter: audio.lm2:27971](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27971)

- [`audio\dsp\rresamp_rrrf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L17448)

  Create rational-rate resampler object from filter prototype to resample at an exact rate \(P/Q\) = interp/decim. Note that because the filter coefficients are computed internally here, the greatest common divisor (gcd) from _interp and _decim is internally removed to improve speed.

  **Call shape [`rresamp_rrrf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L17448):**

  ```lm2
  audio\dsp\liquid_dsp\rresamp_rrrf_create_prototype(input__type input__interp input__decim input__m input__beta)
  ```

  **C implementation:** [rresamp.proto.c:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-135)

  Source: [liquid.h:4931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4931) · [LMX adapter: audio.lm2:17432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17432) · [liquid.h:5051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5051) · [LMX adapter: audio.lm2:17432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17432)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_dbb04469f8536402).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5051 (liquid_dsp: rresamp_rrrf_create_prototype)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5051) · [LMX adapter: audio.lm2:17432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17432)

- [`audio\dsp\rresamp_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L31248)

  Destroy resampler object, freeing all internal memory

  **Call shape [`rresamp_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L31248):**

  ```lm2
  audio\dsp\liquid_dsp\rresamp_rrrf_destroy(input__q)
  ```

  **C implementation:** [rresamp.proto.c:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-206)

  Source: [liquid.h:4964](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4964) · [LMX adapter: audio.lm2:31241](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31241) · [liquid.h:5051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5051) · [LMX adapter: audio.lm2:31241](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31241)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a49cea896d8bcbe2).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5051 (liquid_dsp: rresamp_rrrf_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5051) · [LMX adapter: audio.lm2:31241](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31241)

- [`audio\dsp\rresamp_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L24538)

  Execute rational-rate resampler on a block of input samples and store the resulting samples in the output array. Note that the size of the input and output buffers correspond to the values of the interpolation and decimation rates (\(P\) and \(Q\), respectively) passed when the object was created, even if they share a common divisor. Internally the rational resampler reduces \(P\) and \(Q\) by their greatest common denominator to reduce processing; however sometimes it is convenient to create the object based on expected output/input block sizes.

  **Call shape [`rresamp_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L24538):**

  ```lm2
  audio\dsp\liquid_dsp\rresamp_rrrf_execute(input__q input__x input__y)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Execute rational-rate resampler on a block of input samples and store the resulting samples in the output array. Note that the size of the input and output buffers correspond to the values of the interpolation and decimation rates (\(P\) and \(Q\), respectively) passed when the object was created, even if they share a common divisor. Internally the rational resampler reduces \(P\) and \(Q\) by their greatest common denominator to reduce processing; however sometimes it is convenient to create the object based on expected output/input block sizes.

  This expectation is preserved. So if an object is created with an interpolation rate \(P=80\) and a decimation rate \(Q=72\), the object will internally set \(P=10\) and \(Q=9\) (with a g.c.d of 8); however when "execute" is called the resampler will still expect an input buffer of 72 and an output buffer of 80.

  </details>

  **C implementation:** [rresamp.proto.c:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-307)

  Source: [liquid.h:5019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5019) · [LMX adapter: audio.lm2:24525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24525) · [liquid.h:5051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5051) · [LMX adapter: audio.lm2:24525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24525)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a02e06ef19e1e40c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5051 (liquid_dsp: rresamp_rrrf_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5051) · [LMX adapter: audio.lm2:24525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24525)

- [`audio\dsp\rresamp_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L24555)

  Execute on a block of samples

  **Call shape [`rresamp_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L24555):**

  ```lm2
  audio\dsp\liquid_dsp\rresamp_rrrf_execute_block(input__q input__x input__n input__y)
  ```

  **C implementation:** [rresamp.proto.c:329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-329)

  Source: [liquid.h:5041](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5041) · [LMX adapter: audio.lm2:24543](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24543) · [liquid.h:5051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5051) · [LMX adapter: audio.lm2:24543](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24543)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_edc61766b50f3425).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5051 (liquid_dsp: rresamp_rrrf_execute_block)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5051) · [LMX adapter: audio.lm2:24543](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24543)

- [`audio\dsp\rresamp_rrrf_get_P`](../../docs/core_catalog/bindings/audio.lm2#L31273)

  Get original interpolation factor when object was created, before removing greatest common divisor

  **Call shape [`rresamp_rrrf_get_P`](../../docs/core_catalog/bindings/audio.lm2#L31273):**

  ```lm2
  audio\dsp\liquid_dsp\rresamp_rrrf_get_P(input__q)
  ```

  **C implementation:** [rresamp.proto.c:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-268)

  Source: [liquid.h:4988](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4988) · [LMX adapter: audio.lm2:31266](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31266) · [liquid.h:5051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5051) · [LMX adapter: audio.lm2:31266](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31266)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_11edf9e53330ec5b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5051 (liquid_dsp: rresamp_rrrf_get_P)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5051) · [LMX adapter: audio.lm2:31266](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31266)

- [`audio\dsp\rresamp_rrrf_get_Q`](../../docs/core_catalog/bindings/audio.lm2#L31280)

  Get original decimation factor \(Q\) when object was created before removing greatest common divisor

  **Call shape [`rresamp_rrrf_get_Q`](../../docs/core_catalog/bindings/audio.lm2#L31280):**

  ```lm2
  audio\dsp\liquid_dsp\rresamp_rrrf_get_Q(input__q)
  ```

  **C implementation:** [rresamp.proto.c:280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-280)

  Source: [liquid.h:4996](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4996) · [LMX adapter: audio.lm2:31266](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31266) · [liquid.h:5051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5051) · [LMX adapter: audio.lm2:31266](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31266)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_20131e3c7c5d886e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5051 (liquid_dsp: rresamp_rrrf_get_Q)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5051) · [LMX adapter: audio.lm2:31266](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31266)

- [`audio\dsp\rresamp_rrrf_get_block_len`](../../docs/core_catalog/bindings/audio.lm2#L31288)

  Get block length (e.g. greatest common divisor) between original interpolation rate \(P\) and decimation rate \(Q\) values

  **Call shape [`rresamp_rrrf_get_block_len`](../../docs/core_catalog/bindings/audio.lm2#L31288):**

  ```lm2
  audio\dsp\liquid_dsp\rresamp_rrrf_get_block_len(input__q)
  ```

  **C implementation:** [rresamp.proto.c:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-256)

  Source: [liquid.h:5004](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5004) · [LMX adapter: audio.lm2:31266](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31266) · [liquid.h:5051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5051) · [LMX adapter: audio.lm2:31266](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31266)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_548979685d7e0b97).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5051 (liquid_dsp: rresamp_rrrf_get_block_len)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5051) · [LMX adapter: audio.lm2:31266](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31266)

- [`audio\dsp\rresamp_rrrf_get_decim`](../../docs/core_catalog/bindings/audio.lm2#L31295)

  Get internal decimation factor of resampler, \(Q\), after removing greatest common divisor

  **Call shape [`rresamp_rrrf_get_decim`](../../docs/core_catalog/bindings/audio.lm2#L31295):**

  ```lm2
  audio\dsp\liquid_dsp\rresamp_rrrf_get_decim(input__q)
  ```

  **C implementation:** [rresamp.proto.c:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-286)

  Source: [liquid.h:5000](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5000) · [LMX adapter: audio.lm2:31266](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31266) · [liquid.h:5051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5051) · [LMX adapter: audio.lm2:31266](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31266)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b824d4fea8696001).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5051 (liquid_dsp: rresamp_rrrf_get_decim)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5051) · [LMX adapter: audio.lm2:31266](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31266)

- [`audio\dsp\rresamp_rrrf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L31302)

  Get resampler delay (filter semi-length \(m\))

  **Call shape [`rresamp_rrrf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L31302):**

  ```lm2
  audio\dsp\liquid_dsp\rresamp_rrrf_get_delay(input__q)
  ```

  **C implementation:** [rresamp.proto.c:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-250)

  Source: [liquid.h:4985](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4985) · [LMX adapter: audio.lm2:31266](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31266) · [liquid.h:5051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5051) · [LMX adapter: audio.lm2:31266](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31266)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f607334ffabee4fb).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5051 (liquid_dsp: rresamp_rrrf_get_delay)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5051) · [LMX adapter: audio.lm2:31266](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31266)

- [`audio\dsp\rresamp_rrrf_get_interp`](../../docs/core_catalog/bindings/audio.lm2#L31309)

  Get internal interpolation factor of resampler, \(P\), after removing greatest common divisor

  **Call shape [`rresamp_rrrf_get_interp`](../../docs/core_catalog/bindings/audio.lm2#L31309):**

  ```lm2
  audio\dsp\liquid_dsp\rresamp_rrrf_get_interp(input__q)
  ```

  **C implementation:** [rresamp.proto.c:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-274)

  Source: [liquid.h:4992](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4992) · [LMX adapter: audio.lm2:31266](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31266) · [liquid.h:5051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5051) · [LMX adapter: audio.lm2:31266](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31266)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b8c69fb469849d50).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5051 (liquid_dsp: rresamp_rrrf_get_interp)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5051) · [LMX adapter: audio.lm2:31266](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31266)

- [`audio\dsp\rresamp_rrrf_get_rate`](../../docs/core_catalog/bindings/audio.lm2#L31237)

  Get rate of resampler, \(r = P/Q\) = interp/decim

  **Call shape [`rresamp_rrrf_get_rate`](../../docs/core_catalog/bindings/audio.lm2#L31237):**

  ```lm2
  audio\dsp\liquid_dsp\rresamp_rrrf_get_rate(input__q)
  ```

  **C implementation:** [rresamp.proto.c:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-262)

  Source: [liquid.h:5008](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5008) · [LMX adapter: audio.lm2:31230](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31230) · [liquid.h:5051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5051) · [LMX adapter: audio.lm2:31230](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31230)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4e27a3d8baed6580).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5051 (liquid_dsp: rresamp_rrrf_get_rate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5051) · [LMX adapter: audio.lm2:31230](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31230)

- [`audio\dsp\rresamp_rrrf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L24520)

  Get output scaling for filter

  **Call shape [`rresamp_rrrf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L24520):**

  ```lm2
  audio\dsp\liquid_dsp\rresamp_rrrf_get_scale(input__q input__scale)
  ```

  **C implementation:** [rresamp.proto.c:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-243)

  Source: [liquid.h:4979](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4979) · [LMX adapter: audio.lm2:24512](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24512) · [liquid.h:5051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5051) · [LMX adapter: audio.lm2:24512](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24512)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6a8348fd4285e178).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5051 (liquid_dsp: rresamp_rrrf_get_scale)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5051) · [LMX adapter: audio.lm2:24512](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24512)

- [`audio\dsp\rresamp_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L31255)

  Print resampler object internals to stdout

  **Call shape [`rresamp_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L31255):**

  ```lm2
  audio\dsp\liquid_dsp\rresamp_rrrf_print(input__q)
  ```

  **C implementation:** [rresamp.proto.c:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-217)

  Source: [liquid.h:4967](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4967) · [LMX adapter: audio.lm2:31241](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31241) · [liquid.h:5051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5051) · [LMX adapter: audio.lm2:31241](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31241)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3759a0c677a84b01).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5051 (liquid_dsp: rresamp_rrrf_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5051) · [LMX adapter: audio.lm2:31241](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31241)

- [`audio\dsp\rresamp_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L31262)

  Reset resampler object internals

  **Call shape [`rresamp_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L31262):**

  ```lm2
  audio\dsp\liquid_dsp\rresamp_rrrf_reset(input__q)
  ```

  **C implementation:** [rresamp.proto.c:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-225)

  Source: [liquid.h:4970](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4970) · [LMX adapter: audio.lm2:31241](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31241) · [liquid.h:5051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5051) · [LMX adapter: audio.lm2:31241](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31241)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_98a01bd46cb04fab).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5051 (liquid_dsp: rresamp_rrrf_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5051) · [LMX adapter: audio.lm2:31241](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31241)

- [`audio\dsp\rresamp_rrrf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L24494)

  Set output scaling for filter, default: \( 2 w \sqrt{P/Q} \)

  **Call shape [`rresamp_rrrf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L24494):**

  ```lm2
  audio\dsp\liquid_dsp\rresamp_rrrf_set_scale(input__q input__scale)
  ```

  **C implementation:** [rresamp.proto.c:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-234)

  Source: [liquid.h:4973](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4973) · [LMX adapter: audio.lm2:24486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24486) · [liquid.h:5051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5051) · [LMX adapter: audio.lm2:24486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24486)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_fe2111aa7f9566d8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5051 (liquid_dsp: rresamp_rrrf_set_scale)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5051) · [LMX adapter: audio.lm2:24486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24486)

- [`audio\dsp\rresamp_rrrf_write`](../../docs/core_catalog/bindings/audio.lm2#L24508)

  Write \(Q\) input samples (after removing greatest common divisor) into buffer, but do not compute output. This effectively updates the internal state of the resampler.

  **Call shape [`rresamp_rrrf_write`](../../docs/core_catalog/bindings/audio.lm2#L24508):**

  ```lm2
  audio\dsp\liquid_dsp\rresamp_rrrf_write(input__q input__buf)
  ```

  **C implementation:** [rresamp.proto.c:296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-296)

  Source: [liquid.h:5011](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5011) · [LMX adapter: audio.lm2:24499](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24499) · [liquid.h:5051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5051) · [LMX adapter: audio.lm2:24499](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24499)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_862bfba08ea95a0c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5051 (liquid_dsp: rresamp_rrrf_write)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5051) · [LMX adapter: audio.lm2:24499](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24499)

[All operator groups](../operators.en.md) · [Signal processing](audio-dsp.en.md)
