# Resampling

Resampling — the liquid-dsp library.

[All operator groups](../operators.en.md) · [Signal processing](audio-dsp.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `audio\dsp`.

Resampling changes sample rate. Interpolation increases the sample count, decimation decreases it, and a rational resampler uses a ratio of two integers. For arbitrary ratios, use the actual number of output samples produced.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| liquid-dsp | [Help](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lm2) · [Example](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#example) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L4873) | Streaming filters, modulation, resampling and signal-processing primitives. |

<a id="purpose-resampling"></a>
## Resampling

Change sample rate through interpolation and decimation.


<a id="family-dsp-dds"></a>
### DDS synthesis and frequency translation

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_x`, `_y` | The DDS decimator takes `2^num_stages` samples and writes one; the interpolator takes one and writes `2^num_stages`. |

- [`audio\dsp\dds_cccf_decim_execute`](../../docs/core_catalog/bindings/audio.lm2#L12451)

  Run DDS object as decimator

  **Call shape [`dds_cccf_decim_execute`](../../docs/core_catalog/bindings/audio.lm2#L12451):**

  ```lm2
  audio\dsp\liquid_dsp\dds_cccf_decim_execute(input__q input__x input__y)
  ```

  **C implementation:** [dds.proto.c:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fdds.proto.c&lang=en#line-288)

  Source: [liquid.h:5421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5421) · [LMX adapter: audio.lm2:12442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12442) · [liquid.h:5437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5437) · [LMX adapter: audio.lm2:12442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12442)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_093a72c8e80d8d4d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5437 (liquid_dsp: dds_cccf_decim_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5437) · [LMX adapter: audio.lm2:12442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12442)

- [`audio\dsp\dds_cccf_get_delay_decim`](../../docs/core_catalog/bindings/audio.lm2#L6400)

  Get delay (samples) when running as decimator

  **Call shape [`dds_cccf_get_delay_decim`](../../docs/core_catalog/bindings/audio.lm2#L6400):**

  ```lm2
  audio\dsp\liquid_dsp\dds_cccf_get_delay_decim(input__q)
  ```

  <a id="worked-capi_2fcd4745ff27e16c"></a>
  **LMX example · `dds_cccf_get_delay_decim`**

  Measure how far the result of `dds_cccf_get_delay_decim` lies from `reference`.

  ```lm2
  float:
      observed := audio\dsp\liquid_dsp\dds_cccf_get_delay_decim(_q)
      difference := observed - reference
  ```

  The sign gives the direction. For 2.5 and 2 the difference is 0.5.

  **C implementation:** [dds.proto.c:273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fdds.proto.c&lang=en#line-273)

  Source: [liquid.h:5418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5418) · [LMX adapter: audio.lm2:6394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6394) · [liquid.h:5437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5437) · [LMX adapter: audio.lm2:6394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6394)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2fcd4745ff27e16c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5437 (liquid_dsp: dds_cccf_get_delay_decim)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5437) · [LMX adapter: audio.lm2:6394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6394)

- [`audio\dsp\dds_cccf_get_delay_interp`](../../docs/core_catalog/bindings/audio.lm2#L6432)

  Get delay (samples) when running as interpolator

  **Call shape [`dds_cccf_get_delay_interp`](../../docs/core_catalog/bindings/audio.lm2#L6432):**

  ```lm2
  audio\dsp\liquid_dsp\dds_cccf_get_delay_interp(input__q)
  ```

  **C implementation:** [dds.proto.c:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fdds.proto.c&lang=en#line-262)

  Source: [liquid.h:5415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5415) · [LMX adapter: audio.lm2:6426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6426) · [liquid.h:5437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5437) · [LMX adapter: audio.lm2:6426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6426)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1b83471513bfbbde).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5437 (liquid_dsp: dds_cccf_get_delay_interp)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5437) · [LMX adapter: audio.lm2:6426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6426)

- [`audio\dsp\dds_cccf_interp_execute`](../../docs/core_catalog/bindings/audio.lm2#L12424)

  Run DDS object as interpolator

  **Call shape [`dds_cccf_interp_execute`](../../docs/core_catalog/bindings/audio.lm2#L12424):**

  ```lm2
  audio\dsp\liquid_dsp\dds_cccf_interp_execute(input__q input__x input__y)
  ```

  **C implementation:** [dds.proto.c:333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fdds.proto.c&lang=en#line-333)

  Source: [liquid.h:5429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5429) · [LMX adapter: audio.lm2:12414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12414) · [liquid.h:5437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5437) · [LMX adapter: audio.lm2:12414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12414)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_af1c32c83d3c1d74).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5437 (liquid_dsp: dds_cccf_interp_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5437) · [LMX adapter: audio.lm2:12414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12414)

<a id="family-dsp-equalizer"></a>
### Adaptive equalizers

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_x`, `_y`, `_k` | The equalizer takes `_k` input samples, advances its history and writes one output `_y`. |

- [`audio\dsp\eqlms_cccf_decim_execute`](../../docs/core_catalog/bindings/audio.lm2#L12966)

  Execute equalizer as decimator

  **Call shape [`eqlms_cccf_decim_execute`](../../docs/core_catalog/bindings/audio.lm2#L12966):**

  ```lm2
  audio\dsp\liquid_dsp\eqlms_cccf_decim_execute(input__q input__x input__y input__k)
  ```

  <a id="worked-capi_0f4a7b6c6528289d"></a>
  **LMX example · `eqlms_cccf_decim_execute`**

  Compare the result of `eqlms_cccf_decim_execute` with a reference value `expected` of the same type.

  ```lm2
  int:
      observed := audio\dsp\liquid_dsp\eqlms_cccf_decim_execute(_q _x _y _k)
      matches := observed = expected
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  **C implementation:** [eqlms.proto.c:354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=en#line-354)

  Source: [liquid.h:1544](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1544) · [LMX adapter: audio.lm2:12955](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12955) · [liquid.h:1597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1597) · [LMX adapter: audio.lm2:12955](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12955)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0f4a7b6c6528289d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1597 (liquid_dsp: eqlms_cccf_decim_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1597) · [LMX adapter: audio.lm2:12955](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12955)

- [`audio\dsp\eqlms_rrrf_decim_execute`](../../docs/core_catalog/bindings/audio.lm2#L13133)

  Execute equalizer as decimator

  **Call shape [`eqlms_rrrf_decim_execute`](../../docs/core_catalog/bindings/audio.lm2#L13133):**

  ```lm2
  audio\dsp\liquid_dsp\eqlms_rrrf_decim_execute(input__q input__x input__y input__k)
  ```

  **C implementation:** [eqlms.proto.c:354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=en#line-354)

  Source: [liquid.h:1544](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1544) · [LMX adapter: audio.lm2:13122](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13122) · [liquid.h:1596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1596) · [LMX adapter: audio.lm2:13122](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13122)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_04d8e8c463176d7c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1596 (liquid_dsp: eqlms_rrrf_decim_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1596) · [LMX adapter: audio.lm2:13122](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13122)

<a id="family-dsp-msresamp"></a>
### Multistage rate changes

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_r`, `_type`, `_num_stages` | Output/input rate ratio, or direction and number of stages with ratio `2^_num_stages`. |
| `_x`, `_nx`, `_y`, `_ny` | Input of `_nx` samples, output buffer and destination for actual output count `_ny`. |
| `_num_input` | Future input count used to calculate required output capacity. |
| `_fc`, `_f0`, `_as` | Frequency/bandwidth are normalized to sample rate; attenuation `_as`/`_As` and passband ripple `_ap` are in dB. |

- [`audio\dsp\msresamp2_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L28549)

  Copy object including all internal objects and state

  **Call shape [`msresamp2_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L28549):**

  ```lm2
  audio\dsp\liquid_dsp\msresamp2_cccf_copy(input__q)
  ```

  **C implementation:** [msresamp2.proto.c:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp2.proto.c&lang=en#line-166)

  Source: [liquid.h:5241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5241) · [LMX adapter: audio.lm2:28543](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28543) · [liquid.h:5285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5285) · [LMX adapter: audio.lm2:28543](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28543)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4b89e5379183ad62).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5285 (liquid_dsp: msresamp2_cccf_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5285) · [LMX adapter: audio.lm2:28543](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28543)

- [`audio\dsp\msresamp2_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L17155)

  Create multi-stage half-band resampler as either decimator or interpolator.

  **Call shape [`msresamp2_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L17155):**

  ```lm2
  audio\dsp\liquid_dsp\msresamp2_cccf_create(input__type input__num_stages input__fc input__f0 input__as)
  ```

  **C implementation:** [msresamp2.proto.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp2.proto.c&lang=en#line-83)

  Source: [liquid.h:5228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5228) · [LMX adapter: audio.lm2:17143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17143) · [liquid.h:5285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5285) · [LMX adapter: audio.lm2:17143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17143)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1d7abb291a9a3de9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5285 (liquid_dsp: msresamp2_cccf_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5285) · [LMX adapter: audio.lm2:17143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17143)

- [`audio\dsp\msresamp2_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L28575)

  Destroy multi-stage half-band resampler, freeing all internal memory

  **Call shape [`msresamp2_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L28575):**

  ```lm2
  audio\dsp\liquid_dsp\msresamp2_cccf_destroy(input__q)
  ```

  **C implementation:** [msresamp2.proto.c:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp2.proto.c&lang=en#line-203)

  Source: [liquid.h:5244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5244) · [LMX adapter: audio.lm2:28569](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28569) · [liquid.h:5285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5285) · [LMX adapter: audio.lm2:28569](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28569)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c451cf72d68c8cca).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5285 (liquid_dsp: msresamp2_cccf_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5285) · [LMX adapter: audio.lm2:28569](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28569)

- [`audio\dsp\msresamp2_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L18576)

  Execute multi-stage resampler, M = 2^num_stages LIQUID_RESAMP_INTERP: input: 1, output: M LIQUID_RESAMP_DECIM: input: M, output: 1

  **Call shape [`msresamp2_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L18576):**

  ```lm2
  audio\dsp\liquid_dsp\msresamp2_cccf_execute(input__q input__x input__y)
  ```

  **C implementation:** [msresamp2.proto.c:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp2.proto.c&lang=en#line-327)

  Source: [liquid.h:5265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5265) · [LMX adapter: audio.lm2:18566](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-18566) · [liquid.h:5285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5285) · [LMX adapter: audio.lm2:18566](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-18566)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_169b100389d97e4a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5285 (liquid_dsp: msresamp2_cccf_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5285) · [LMX adapter: audio.lm2:18566](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-18566)

- [`audio\dsp\msresamp2_cccf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L28559)

  Get group delay (number of output samples)

  **Call shape [`msresamp2_cccf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L28559):**

  ```lm2
  audio\dsp\liquid_dsp\msresamp2_cccf_get_delay(input__q)
  ```

  **C implementation:** [msresamp2.proto.c:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp2.proto.c&lang=en#line-293)

  Source: [liquid.h:5262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5262) · [LMX adapter: audio.lm2:28553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28553) · [liquid.h:5285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5285) · [LMX adapter: audio.lm2:28553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28553)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_67d40e5282a593b2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5285 (liquid_dsp: msresamp2_cccf_get_delay)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5285) · [LMX adapter: audio.lm2:28553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28553)

- [`audio\dsp\msresamp2_cccf_get_num_stages`](../../docs/core_catalog/bindings/audio.lm2#L28603)

  Get number of half-band resampling stages in object

  **Call shape [`msresamp2_cccf_get_num_stages`](../../docs/core_catalog/bindings/audio.lm2#L28603):**

  ```lm2
  audio\dsp\liquid_dsp\msresamp2_cccf_get_num_stages(input__q)
  ```

  **C implementation:** [msresamp2.proto.c:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp2.proto.c&lang=en#line-281)

  Source: [liquid.h:5256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5256) · [LMX adapter: audio.lm2:28597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28597) · [liquid.h:5285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5285) · [LMX adapter: audio.lm2:28597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28597)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_bba7c46a01ce509e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5285 (liquid_dsp: msresamp2_cccf_get_num_stages)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5285) · [LMX adapter: audio.lm2:28597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28597)

- [`audio\dsp\msresamp2_cccf_get_rate`](../../docs/core_catalog/bindings/audio.lm2#L28565)

  Get multi-stage half-band resampling rate

  **Call shape [`msresamp2_cccf_get_rate`](../../docs/core_catalog/bindings/audio.lm2#L28565):**

  ```lm2
  audio\dsp\liquid_dsp\msresamp2_cccf_get_rate(input__q)
  ```

  **C implementation:** [msresamp2.proto.c:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp2.proto.c&lang=en#line-275)

  Source: [liquid.h:5253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5253) · [LMX adapter: audio.lm2:28553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28553) · [liquid.h:5285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5285) · [LMX adapter: audio.lm2:28553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28553)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b4a60785aab4c26d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5285 (liquid_dsp: msresamp2_cccf_get_rate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5285) · [LMX adapter: audio.lm2:28553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28553)

- [`audio\dsp\msresamp2_cccf_get_type`](../../docs/core_catalog/bindings/audio.lm2#L28581)

  Get resampling type (LIQUID_RESAMP_DECIM, LIQUID_RESAMP_INTERP)

  **Call shape [`msresamp2_cccf_get_type`](../../docs/core_catalog/bindings/audio.lm2#L28581):**

  ```lm2
  audio\dsp\liquid_dsp\msresamp2_cccf_get_type(input__q)
  ```

  **C implementation:** [msresamp2.proto.c:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp2.proto.c&lang=en#line-287)

  Source: [liquid.h:5259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5259) · [LMX adapter: audio.lm2:28569](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28569) · [liquid.h:5285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5285) · [LMX adapter: audio.lm2:28569](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28569)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_89cacec65e633c15).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5285 (liquid_dsp: msresamp2_cccf_get_type)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5285) · [LMX adapter: audio.lm2:28569](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28569)

- [`audio\dsp\msresamp2_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L28587)

  Print msresamp object internals to stdout

  **Call shape [`msresamp2_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L28587):**

  ```lm2
  audio\dsp\liquid_dsp\msresamp2_cccf_print(input__q)
  ```

  **C implementation:** [msresamp2.proto.c:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp2.proto.c&lang=en#line-229)

  Source: [liquid.h:5247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5247) · [LMX adapter: audio.lm2:28569](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28569) · [liquid.h:5285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5285) · [LMX adapter: audio.lm2:28569](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28569)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5224dfcb1270c652).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5285 (liquid_dsp: msresamp2_cccf_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5285) · [LMX adapter: audio.lm2:28569](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28569)

- [`audio\dsp\msresamp2_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L28593)

  Reset msresamp object internal state

  **Call shape [`msresamp2_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L28593):**

  ```lm2
  audio\dsp\liquid_dsp\msresamp2_cccf_reset(input__q)
  ```

  **C implementation:** [msresamp2.proto.c:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp2.proto.c&lang=en#line-260)

  Source: [liquid.h:5250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5250) · [LMX adapter: audio.lm2:28569](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28569) · [liquid.h:5285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5285) · [LMX adapter: audio.lm2:28569](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28569)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b4e74262ead2e052).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5285 (liquid_dsp: msresamp2_cccf_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5285) · [LMX adapter: audio.lm2:28569](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28569)

- [`audio\dsp\msresamp2_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L28626)

  Copy object including all internal objects and state

  **Call shape [`msresamp2_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L28626):**

  ```lm2
  audio\dsp\liquid_dsp\msresamp2_crcf_copy(input__q)
  ```

  **C implementation:** [msresamp2.proto.c:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp2.proto.c&lang=en#line-166)

  Source: [liquid.h:5241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5241) · [LMX adapter: audio.lm2:28620](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28620) · [liquid.h:5280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5280) · [LMX adapter: audio.lm2:28620](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28620)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b6f651786145334d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5280 (liquid_dsp: msresamp2_crcf_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5280) · [LMX adapter: audio.lm2:28620](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28620)

- [`audio\dsp\msresamp2_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L17171)

  Create multi-stage half-band resampler as either decimator or interpolator.

  **Call shape [`msresamp2_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L17171):**

  ```lm2
  audio\dsp\liquid_dsp\msresamp2_crcf_create(input__type input__num_stages input__fc input__f0 input__as)
  ```

  **C implementation:** [msresamp2.proto.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp2.proto.c&lang=en#line-83)

  Source: [liquid.h:5228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5228) · [LMX adapter: audio.lm2:17159](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17159) · [liquid.h:5280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5280) · [LMX adapter: audio.lm2:17159](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17159)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_18d18b289af24553).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5280 (liquid_dsp: msresamp2_crcf_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5280) · [LMX adapter: audio.lm2:17159](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17159)

- [`audio\dsp\msresamp2_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L28652)

  Destroy multi-stage half-band resampler, freeing all internal memory

  **Call shape [`msresamp2_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L28652):**

  ```lm2
  audio\dsp\liquid_dsp\msresamp2_crcf_destroy(input__q)
  ```

  **C implementation:** [msresamp2.proto.c:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp2.proto.c&lang=en#line-203)

  Source: [liquid.h:5244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5244) · [LMX adapter: audio.lm2:28646](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28646) · [liquid.h:5280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5280) · [LMX adapter: audio.lm2:28646](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28646)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0e43df49cbdcf504).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5280 (liquid_dsp: msresamp2_crcf_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5280) · [LMX adapter: audio.lm2:28646](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28646)

- [`audio\dsp\msresamp2_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L18591)

  Execute multi-stage resampler, M = 2^num_stages LIQUID_RESAMP_INTERP: input: 1, output: M LIQUID_RESAMP_DECIM: input: M, output: 1

  **Call shape [`msresamp2_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L18591):**

  ```lm2
  audio\dsp\liquid_dsp\msresamp2_crcf_execute(input__q input__x input__y)
  ```

  **C implementation:** [msresamp2.proto.c:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp2.proto.c&lang=en#line-327)

  Source: [liquid.h:5265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5265) · [LMX adapter: audio.lm2:18581](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-18581) · [liquid.h:5280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5280) · [LMX adapter: audio.lm2:18581](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-18581)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2856e364806d25c4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5280 (liquid_dsp: msresamp2_crcf_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5280) · [LMX adapter: audio.lm2:18581](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-18581)

- [`audio\dsp\msresamp2_crcf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L28636)

  Get group delay (number of output samples)

  **Call shape [`msresamp2_crcf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L28636):**

  ```lm2
  audio\dsp\liquid_dsp\msresamp2_crcf_get_delay(input__q)
  ```

  **C implementation:** [msresamp2.proto.c:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp2.proto.c&lang=en#line-293)

  Source: [liquid.h:5262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5262) · [LMX adapter: audio.lm2:28630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28630) · [liquid.h:5280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5280) · [LMX adapter: audio.lm2:28630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28630)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ace094bbffe8ce7b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5280 (liquid_dsp: msresamp2_crcf_get_delay)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5280) · [LMX adapter: audio.lm2:28630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28630)

- [`audio\dsp\msresamp2_crcf_get_num_stages`](../../docs/core_catalog/bindings/audio.lm2#L28680)

  Get number of half-band resampling stages in object

  **Call shape [`msresamp2_crcf_get_num_stages`](../../docs/core_catalog/bindings/audio.lm2#L28680):**

  ```lm2
  audio\dsp\liquid_dsp\msresamp2_crcf_get_num_stages(input__q)
  ```

  **C implementation:** [msresamp2.proto.c:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp2.proto.c&lang=en#line-281)

  Source: [liquid.h:5256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5256) · [LMX adapter: audio.lm2:28674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28674) · [liquid.h:5280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5280) · [LMX adapter: audio.lm2:28674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28674)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_440292606a324f00).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5280 (liquid_dsp: msresamp2_crcf_get_num_stages)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5280) · [LMX adapter: audio.lm2:28674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28674)

- [`audio\dsp\msresamp2_crcf_get_rate`](../../docs/core_catalog/bindings/audio.lm2#L28642)

  Get multi-stage half-band resampling rate

  **Call shape [`msresamp2_crcf_get_rate`](../../docs/core_catalog/bindings/audio.lm2#L28642):**

  ```lm2
  audio\dsp\liquid_dsp\msresamp2_crcf_get_rate(input__q)
  ```

  **C implementation:** [msresamp2.proto.c:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp2.proto.c&lang=en#line-275)

  Source: [liquid.h:5253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5253) · [LMX adapter: audio.lm2:28630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28630) · [liquid.h:5280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5280) · [LMX adapter: audio.lm2:28630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28630)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_397bcb415fb25fcd).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5280 (liquid_dsp: msresamp2_crcf_get_rate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5280) · [LMX adapter: audio.lm2:28630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28630)

- [`audio\dsp\msresamp2_crcf_get_type`](../../docs/core_catalog/bindings/audio.lm2#L28658)

  Get resampling type (LIQUID_RESAMP_DECIM, LIQUID_RESAMP_INTERP)

  **Call shape [`msresamp2_crcf_get_type`](../../docs/core_catalog/bindings/audio.lm2#L28658):**

  ```lm2
  audio\dsp\liquid_dsp\msresamp2_crcf_get_type(input__q)
  ```

  **C implementation:** [msresamp2.proto.c:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp2.proto.c&lang=en#line-287)

  Source: [liquid.h:5259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5259) · [LMX adapter: audio.lm2:28646](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28646) · [liquid.h:5280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5280) · [LMX adapter: audio.lm2:28646](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28646)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d8c0593a000ce20f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5280 (liquid_dsp: msresamp2_crcf_get_type)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5280) · [LMX adapter: audio.lm2:28646](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28646)

- [`audio\dsp\msresamp2_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L28664)

  Print msresamp object internals to stdout

  **Call shape [`msresamp2_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L28664):**

  ```lm2
  audio\dsp\liquid_dsp\msresamp2_crcf_print(input__q)
  ```

  **C implementation:** [msresamp2.proto.c:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp2.proto.c&lang=en#line-229)

  Source: [liquid.h:5247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5247) · [LMX adapter: audio.lm2:28646](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28646) · [liquid.h:5280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5280) · [LMX adapter: audio.lm2:28646](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28646)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e1bc20cd6113a874).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5280 (liquid_dsp: msresamp2_crcf_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5280) · [LMX adapter: audio.lm2:28646](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28646)

- [`audio\dsp\msresamp2_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L28670)

  Reset msresamp object internal state

  **Call shape [`msresamp2_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L28670):**

  ```lm2
  audio\dsp\liquid_dsp\msresamp2_crcf_reset(input__q)
  ```

  **C implementation:** [msresamp2.proto.c:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp2.proto.c&lang=en#line-260)

  Source: [liquid.h:5250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5250) · [LMX adapter: audio.lm2:28646](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28646) · [liquid.h:5280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5280) · [LMX adapter: audio.lm2:28646](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28646)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4e9af44b37bbbbf5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5280 (liquid_dsp: msresamp2_crcf_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5280) · [LMX adapter: audio.lm2:28646](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28646)

- [`audio\dsp\msresamp2_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L28703)

  Copy object including all internal objects and state

  **Call shape [`msresamp2_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L28703):**

  ```lm2
  audio\dsp\liquid_dsp\msresamp2_rrrf_copy(input__q)
  ```

  **C implementation:** [msresamp2.proto.c:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp2.proto.c&lang=en#line-166)

  Source: [liquid.h:5241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5241) · [LMX adapter: audio.lm2:28697](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28697) · [liquid.h:5275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5275) · [LMX adapter: audio.lm2:28697](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28697)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_52ba4f7682233ace).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5275 (liquid_dsp: msresamp2_rrrf_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5275) · [LMX adapter: audio.lm2:28697](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28697)

- [`audio\dsp\msresamp2_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L17187)

  Create multi-stage half-band resampler as either decimator or interpolator.

  **Call shape [`msresamp2_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L17187):**

  ```lm2
  audio\dsp\liquid_dsp\msresamp2_rrrf_create(input__type input__num_stages input__fc input__f0 input__as)
  ```

  **C implementation:** [msresamp2.proto.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp2.proto.c&lang=en#line-83)

  Source: [liquid.h:5228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5228) · [LMX adapter: audio.lm2:17175](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17175) · [liquid.h:5275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5275) · [LMX adapter: audio.lm2:17175](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17175)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_dee35009e32a16a4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5275 (liquid_dsp: msresamp2_rrrf_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5275) · [LMX adapter: audio.lm2:17175](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17175)

- [`audio\dsp\msresamp2_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L28729)

  Destroy multi-stage half-band resampler, freeing all internal memory

  **Call shape [`msresamp2_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L28729):**

  ```lm2
  audio\dsp\liquid_dsp\msresamp2_rrrf_destroy(input__q)
  ```

  **C implementation:** [msresamp2.proto.c:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp2.proto.c&lang=en#line-203)

  Source: [liquid.h:5244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5244) · [LMX adapter: audio.lm2:28723](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28723) · [liquid.h:5275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5275) · [LMX adapter: audio.lm2:28723](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28723)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_8f3f6f0507cb2d14).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5275 (liquid_dsp: msresamp2_rrrf_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5275) · [LMX adapter: audio.lm2:28723](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28723)

- [`audio\dsp\msresamp2_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L18606)

  Execute multi-stage resampler, M = 2^num_stages LIQUID_RESAMP_INTERP: input: 1, output: M LIQUID_RESAMP_DECIM: input: M, output: 1

  **Call shape [`msresamp2_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L18606):**

  ```lm2
  audio\dsp\liquid_dsp\msresamp2_rrrf_execute(input__q input__x input__y)
  ```

  **C implementation:** [msresamp2.proto.c:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp2.proto.c&lang=en#line-327)

  Source: [liquid.h:5265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5265) · [LMX adapter: audio.lm2:18596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-18596) · [liquid.h:5275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5275) · [LMX adapter: audio.lm2:18596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-18596)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_8d6659e474892377).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5275 (liquid_dsp: msresamp2_rrrf_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5275) · [LMX adapter: audio.lm2:18596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-18596)

- [`audio\dsp\msresamp2_rrrf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L28713)

  Get group delay (number of output samples)

  **Call shape [`msresamp2_rrrf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L28713):**

  ```lm2
  audio\dsp\liquid_dsp\msresamp2_rrrf_get_delay(input__q)
  ```

  **C implementation:** [msresamp2.proto.c:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp2.proto.c&lang=en#line-293)

  Source: [liquid.h:5262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5262) · [LMX adapter: audio.lm2:28707](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28707) · [liquid.h:5275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5275) · [LMX adapter: audio.lm2:28707](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28707)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b0070a2ef334e8d9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5275 (liquid_dsp: msresamp2_rrrf_get_delay)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5275) · [LMX adapter: audio.lm2:28707](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28707)

- [`audio\dsp\msresamp2_rrrf_get_num_stages`](../../docs/core_catalog/bindings/audio.lm2#L28757)

  Get number of half-band resampling stages in object

  **Call shape [`msresamp2_rrrf_get_num_stages`](../../docs/core_catalog/bindings/audio.lm2#L28757):**

  ```lm2
  audio\dsp\liquid_dsp\msresamp2_rrrf_get_num_stages(input__q)
  ```

  **C implementation:** [msresamp2.proto.c:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp2.proto.c&lang=en#line-281)

  Source: [liquid.h:5256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5256) · [LMX adapter: audio.lm2:28751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28751) · [liquid.h:5275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5275) · [LMX adapter: audio.lm2:28751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28751)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_37e25009dfabb742).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5275 (liquid_dsp: msresamp2_rrrf_get_num_stages)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5275) · [LMX adapter: audio.lm2:28751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28751)

- [`audio\dsp\msresamp2_rrrf_get_rate`](../../docs/core_catalog/bindings/audio.lm2#L28719)

  Get multi-stage half-band resampling rate

  **Call shape [`msresamp2_rrrf_get_rate`](../../docs/core_catalog/bindings/audio.lm2#L28719):**

  ```lm2
  audio\dsp\liquid_dsp\msresamp2_rrrf_get_rate(input__q)
  ```

  **C implementation:** [msresamp2.proto.c:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp2.proto.c&lang=en#line-275)

  Source: [liquid.h:5253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5253) · [LMX adapter: audio.lm2:28707](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28707) · [liquid.h:5275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5275) · [LMX adapter: audio.lm2:28707](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28707)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_61302de29d75c0ec).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5275 (liquid_dsp: msresamp2_rrrf_get_rate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5275) · [LMX adapter: audio.lm2:28707](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28707)

- [`audio\dsp\msresamp2_rrrf_get_type`](../../docs/core_catalog/bindings/audio.lm2#L28735)

  Get resampling type (LIQUID_RESAMP_DECIM, LIQUID_RESAMP_INTERP)

  **Call shape [`msresamp2_rrrf_get_type`](../../docs/core_catalog/bindings/audio.lm2#L28735):**

  ```lm2
  audio\dsp\liquid_dsp\msresamp2_rrrf_get_type(input__q)
  ```

  **C implementation:** [msresamp2.proto.c:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp2.proto.c&lang=en#line-287)

  Source: [liquid.h:5259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5259) · [LMX adapter: audio.lm2:28723](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28723) · [liquid.h:5275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5275) · [LMX adapter: audio.lm2:28723](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28723)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2b8a5b4c2183df7e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5275 (liquid_dsp: msresamp2_rrrf_get_type)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5275) · [LMX adapter: audio.lm2:28723](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28723)

- [`audio\dsp\msresamp2_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L28741)

  Print msresamp object internals to stdout

  **Call shape [`msresamp2_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L28741):**

  ```lm2
  audio\dsp\liquid_dsp\msresamp2_rrrf_print(input__q)
  ```

  **C implementation:** [msresamp2.proto.c:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp2.proto.c&lang=en#line-229)

  Source: [liquid.h:5247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5247) · [LMX adapter: audio.lm2:28723](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28723) · [liquid.h:5275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5275) · [LMX adapter: audio.lm2:28723](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28723)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4b88605b65b8ff78).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5275 (liquid_dsp: msresamp2_rrrf_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5275) · [LMX adapter: audio.lm2:28723](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28723)

- [`audio\dsp\msresamp2_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L28747)

  Reset msresamp object internal state

  **Call shape [`msresamp2_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L28747):**

  ```lm2
  audio\dsp\liquid_dsp\msresamp2_rrrf_reset(input__q)
  ```

  **C implementation:** [msresamp2.proto.c:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp2.proto.c&lang=en#line-260)

  Source: [liquid.h:5250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5250) · [LMX adapter: audio.lm2:28723](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28723) · [liquid.h:5275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5275) · [LMX adapter: audio.lm2:28723](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28723)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_35bcf0525c0c7227).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5275 (liquid_dsp: msresamp2_rrrf_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5275) · [LMX adapter: audio.lm2:28723](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28723)

- [`audio\dsp\msresamp_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L28780)

  Copy object including all internal objects and state

  **Call shape [`msresamp_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L28780):**

  ```lm2
  audio\dsp\liquid_dsp\msresamp_cccf_copy(input__q)
  ```

  **C implementation:** [msresamp.proto.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp.proto.c&lang=en#line-148)

  Source: [liquid.h:5311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5311) · [LMX adapter: audio.lm2:28774](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28774) · [liquid.h:5362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5362) · [LMX adapter: audio.lm2:28774](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28774)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e9acb43e2dad0c17).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5362 (liquid_dsp: msresamp_cccf_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5362) · [LMX adapter: audio.lm2:28774](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28774)

- [`audio\dsp\msresamp_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L8934)

  Create multi-stage arbitrary resampler

  **Call shape [`msresamp_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L8934):**

  ```lm2
  audio\dsp\liquid_dsp\msresamp_cccf_create(input__r input__as)
  ```

  **C implementation:** [msresamp.proto.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp.proto.c&lang=en#line-83)

  Source: [liquid.h:5305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5305) · [LMX adapter: audio.lm2:8927](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8927) · [liquid.h:5362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5362) · [LMX adapter: audio.lm2:8927](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8927)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_df1e391e1dbbd765).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5362 (liquid_dsp: msresamp_cccf_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5362) · [LMX adapter: audio.lm2:8927](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8927)

- [`audio\dsp\msresamp_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L28806)

  Destroy multi-stage arbitrary resampler

  **Call shape [`msresamp_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L28806):**

  ```lm2
  audio\dsp\liquid_dsp\msresamp_cccf_destroy(input__q)
  ```

  **C implementation:** [msresamp.proto.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp.proto.c&lang=en#line-171)

  Source: [liquid.h:5314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5314) · [LMX adapter: audio.lm2:28800](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28800) · [liquid.h:5362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5362) · [LMX adapter: audio.lm2:28800](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28800)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_500ccf5f3061c64a).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5362 (liquid_dsp: msresamp_cccf_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5362) · [LMX adapter: audio.lm2:28800](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28800)

- [`audio\dsp\msresamp_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L18627)

  Execute multi-stage resampler on one or more input samples. The number of output samples depends upon the resampling rate and the number of input samples. In general it is good practice to allocate at least \( \lceil{ 1 + 2 r n_x \rceil} \) samples in the output array to avoid overflows.

  **Call shape [`msresamp_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L18627):**

  ```lm2
  audio\dsp\liquid_dsp\msresamp_cccf_execute(input__q input__x input__nx input__y input__ny)
  ```

  **C implementation:** [msresamp.proto.c:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp.proto.c&lang=en#line-314)

  Source: [liquid.h:5336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5336) · [LMX adapter: audio.lm2:18611](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-18611) · [liquid.h:5362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5362) · [LMX adapter: audio.lm2:18611](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-18611)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_eb4b4b28c0333f2c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5362 (liquid_dsp: msresamp_cccf_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5362) · [LMX adapter: audio.lm2:18611](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-18611)

- [`audio\dsp\msresamp_cccf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L28790)

  Get filter delay (output samples)

  **Call shape [`msresamp_cccf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L28790):**

  ```lm2
  audio\dsp\liquid_dsp\msresamp_cccf_get_delay(input__q)
  ```

  **C implementation:** [msresamp.proto.c:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp.proto.c&lang=en#line-257)

  Source: [liquid.h:5323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5323) · [LMX adapter: audio.lm2:28784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28784) · [liquid.h:5362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5362) · [LMX adapter: audio.lm2:28784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28784)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4e5f230fb32c2cbf).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5362 (liquid_dsp: msresamp_cccf_get_delay)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5362) · [LMX adapter: audio.lm2:28784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28784)

- [`audio\dsp\msresamp_cccf_get_num_output`](../../docs/core_catalog/bindings/audio.lm2#L18640)

  Get the number of output samples given current state and input buffer size.

  **Call shape [`msresamp_cccf_get_num_output`](../../docs/core_catalog/bindings/audio.lm2#L18640):**

  ```lm2
  audio\dsp\liquid_dsp\msresamp_cccf_get_num_output(input__q input__num_input)
  ```

  **C implementation:** [msresamp.proto.c:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp.proto.c&lang=en#line-290)

  Source: [liquid.h:5329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5329) · [LMX adapter: audio.lm2:18632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-18632) · [liquid.h:5362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5362) · [LMX adapter: audio.lm2:18632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-18632)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_90fefe9c533b6757).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5362 (liquid_dsp: msresamp_cccf_get_num_output)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5362) · [LMX adapter: audio.lm2:18632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-18632)

- [`audio\dsp\msresamp_cccf_get_rate`](../../docs/core_catalog/bindings/audio.lm2#L28796)

  get overall resampling rate

  **Call shape [`msresamp_cccf_get_rate`](../../docs/core_catalog/bindings/audio.lm2#L28796):**

  ```lm2
  audio\dsp\liquid_dsp\msresamp_cccf_get_rate(input__q)
  ```

  <a id="worked-capi_559d985c101e9381"></a>
  **LMX example · `msresamp_cccf_get_rate`**

  Measure how far the result of `msresamp_cccf_get_rate` lies from `reference`.

  ```lm2
  float:
      observed := audio\dsp\liquid_dsp\msresamp_cccf_get_rate(_q)
      difference := observed - reference
  ```

  The sign gives the direction. For 2.5 and 2 the difference is 0.5.

  **C implementation:** [msresamp.proto.c:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp.proto.c&lang=en#line-284)

  Source: [liquid.h:5326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5326) · [LMX adapter: audio.lm2:28784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28784) · [liquid.h:5362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5362) · [LMX adapter: audio.lm2:28784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28784)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_559d985c101e9381).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5362 (liquid_dsp: msresamp_cccf_get_rate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5362) · [LMX adapter: audio.lm2:28784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28784)

- [`audio\dsp\msresamp_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L28812)

  Print msresamp object internals to stdout

  **Call shape [`msresamp_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L28812):**

  ```lm2
  audio\dsp\liquid_dsp\msresamp_cccf_print(input__q)
  ```

  **C implementation:** [msresamp.proto.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp.proto.c&lang=en#line-188)

  Source: [liquid.h:5317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5317) · [LMX adapter: audio.lm2:28800](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28800) · [liquid.h:5362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5362) · [LMX adapter: audio.lm2:28800](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28800)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a0738ec3c3cf080c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5362 (liquid_dsp: msresamp_cccf_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5362) · [LMX adapter: audio.lm2:28800](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28800)

- [`audio\dsp\msresamp_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L28818)

  Reset msresamp object internal state

  **Call shape [`msresamp_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L28818):**

  ```lm2
  audio\dsp\liquid_dsp\msresamp_cccf_reset(input__q)
  ```

  **C implementation:** [msresamp.proto.c:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp.proto.c&lang=en#line-241)

  Source: [liquid.h:5320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5320) · [LMX adapter: audio.lm2:28800](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28800) · [liquid.h:5362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5362) · [LMX adapter: audio.lm2:28800](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28800)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3d688b4bad8f353d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5362 (liquid_dsp: msresamp_cccf_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5362) · [LMX adapter: audio.lm2:28800](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28800)

- [`audio\dsp\msresamp_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L28841)

  Copy object including all internal objects and state

  **Call shape [`msresamp_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L28841):**

  ```lm2
  audio\dsp\liquid_dsp\msresamp_crcf_copy(input__q)
  ```

  **C implementation:** [msresamp.proto.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp.proto.c&lang=en#line-148)

  Source: [liquid.h:5311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5311) · [LMX adapter: audio.lm2:28835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28835) · [liquid.h:5357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5357) · [LMX adapter: audio.lm2:28835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28835)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_19c109e3ebc0c2b7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5357 (liquid_dsp: msresamp_crcf_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5357) · [LMX adapter: audio.lm2:28835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28835)

- [`audio\dsp\msresamp_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L8945)

  Create multi-stage arbitrary resampler

  **Call shape [`msresamp_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L8945):**

  ```lm2
  audio\dsp\liquid_dsp\msresamp_crcf_create(input__r input__as)
  ```

  **C implementation:** [msresamp.proto.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp.proto.c&lang=en#line-83)

  Source: [liquid.h:5305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5305) · [LMX adapter: audio.lm2:8938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8938) · [liquid.h:5357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5357) · [LMX adapter: audio.lm2:8938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8938)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_22e86fb5cf970e09).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5357 (liquid_dsp: msresamp_crcf_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5357) · [LMX adapter: audio.lm2:8938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8938)

- [`audio\dsp\msresamp_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L28867)

  Destroy multi-stage arbitrary resampler

  **Call shape [`msresamp_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L28867):**

  ```lm2
  audio\dsp\liquid_dsp\msresamp_crcf_destroy(input__q)
  ```

  **C implementation:** [msresamp.proto.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp.proto.c&lang=en#line-171)

  Source: [liquid.h:5314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5314) · [LMX adapter: audio.lm2:28861](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28861) · [liquid.h:5357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5357) · [LMX adapter: audio.lm2:28861](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28861)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2e62c70848a5382d).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5357 (liquid_dsp: msresamp_crcf_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5357) · [LMX adapter: audio.lm2:28861](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28861)

- [`audio\dsp\msresamp_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L18661)

  Execute multi-stage resampler on one or more input samples. The number of output samples depends upon the resampling rate and the number of input samples. In general it is good practice to allocate at least \( \lceil{ 1 + 2 r n_x \rceil} \) samples in the output array to avoid overflows.

  **Call shape [`msresamp_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L18661):**

  ```lm2
  audio\dsp\liquid_dsp\msresamp_crcf_execute(input__q input__x input__nx input__y input__ny)
  ```

  **C implementation:** [msresamp.proto.c:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp.proto.c&lang=en#line-314)

  Source: [liquid.h:5336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5336) · [LMX adapter: audio.lm2:18645](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-18645) · [liquid.h:5357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5357) · [LMX adapter: audio.lm2:18645](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-18645)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3de7b102a89ab3b9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5357 (liquid_dsp: msresamp_crcf_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5357) · [LMX adapter: audio.lm2:18645](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-18645)

- [`audio\dsp\msresamp_crcf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L28851)

  Get filter delay (output samples)

  **Call shape [`msresamp_crcf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L28851):**

  ```lm2
  audio\dsp\liquid_dsp\msresamp_crcf_get_delay(input__q)
  ```

  **C implementation:** [msresamp.proto.c:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp.proto.c&lang=en#line-257)

  Source: [liquid.h:5323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5323) · [LMX adapter: audio.lm2:28845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28845) · [liquid.h:5357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5357) · [LMX adapter: audio.lm2:28845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28845)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d9df9a8353faea6f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5357 (liquid_dsp: msresamp_crcf_get_delay)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5357) · [LMX adapter: audio.lm2:28845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28845)

- [`audio\dsp\msresamp_crcf_get_num_output`](../../docs/core_catalog/bindings/audio.lm2#L18674)

  Get the number of output samples given current state and input buffer size.

  **Call shape [`msresamp_crcf_get_num_output`](../../docs/core_catalog/bindings/audio.lm2#L18674):**

  ```lm2
  audio\dsp\liquid_dsp\msresamp_crcf_get_num_output(input__q input__num_input)
  ```

  **C implementation:** [msresamp.proto.c:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp.proto.c&lang=en#line-290)

  Source: [liquid.h:5329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5329) · [LMX adapter: audio.lm2:18666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-18666) · [liquid.h:5357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5357) · [LMX adapter: audio.lm2:18666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-18666)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_dde53d5271d4182e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5357 (liquid_dsp: msresamp_crcf_get_num_output)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5357) · [LMX adapter: audio.lm2:18666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-18666)

- [`audio\dsp\msresamp_crcf_get_rate`](../../docs/core_catalog/bindings/audio.lm2#L28857)

  get overall resampling rate

  **Call shape [`msresamp_crcf_get_rate`](../../docs/core_catalog/bindings/audio.lm2#L28857):**

  ```lm2
  audio\dsp\liquid_dsp\msresamp_crcf_get_rate(input__q)
  ```

  **C implementation:** [msresamp.proto.c:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp.proto.c&lang=en#line-284)

  Source: [liquid.h:5326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5326) · [LMX adapter: audio.lm2:28845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28845) · [liquid.h:5357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5357) · [LMX adapter: audio.lm2:28845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28845)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f69fb1111f2430fd).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5357 (liquid_dsp: msresamp_crcf_get_rate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5357) · [LMX adapter: audio.lm2:28845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28845)

- [`audio\dsp\msresamp_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L28873)

  Print msresamp object internals to stdout

  **Call shape [`msresamp_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L28873):**

  ```lm2
  audio\dsp\liquid_dsp\msresamp_crcf_print(input__q)
  ```

  **C implementation:** [msresamp.proto.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp.proto.c&lang=en#line-188)

  Source: [liquid.h:5317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5317) · [LMX adapter: audio.lm2:28861](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28861) · [liquid.h:5357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5357) · [LMX adapter: audio.lm2:28861](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28861)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0b16ffc979f9f4d6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5357 (liquid_dsp: msresamp_crcf_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5357) · [LMX adapter: audio.lm2:28861](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28861)

- [`audio\dsp\msresamp_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L28879)

  Reset msresamp object internal state

  **Call shape [`msresamp_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L28879):**

  ```lm2
  audio\dsp\liquid_dsp\msresamp_crcf_reset(input__q)
  ```

  **C implementation:** [msresamp.proto.c:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp.proto.c&lang=en#line-241)

  Source: [liquid.h:5320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5320) · [LMX adapter: audio.lm2:28861](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28861) · [liquid.h:5357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5357) · [LMX adapter: audio.lm2:28861](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28861)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f83cbf38f17fbc69).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5357 (liquid_dsp: msresamp_crcf_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5357) · [LMX adapter: audio.lm2:28861](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28861)

- [`audio\dsp\msresamp_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L28902)

  Copy object including all internal objects and state

  **Call shape [`msresamp_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L28902):**

  ```lm2
  audio\dsp\liquid_dsp\msresamp_rrrf_copy(input__q)
  ```

  **C implementation:** [msresamp.proto.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp.proto.c&lang=en#line-148)

  Source: [liquid.h:5311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5311) · [LMX adapter: audio.lm2:28896](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28896) · [liquid.h:5352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5352) · [LMX adapter: audio.lm2:28896](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28896)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_afd74ccfd4b2b777).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5352 (liquid_dsp: msresamp_rrrf_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5352) · [LMX adapter: audio.lm2:28896](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28896)

- [`audio\dsp\msresamp_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L8956)

  Create multi-stage arbitrary resampler

  **Call shape [`msresamp_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L8956):**

  ```lm2
  audio\dsp\liquid_dsp\msresamp_rrrf_create(input__r input__as)
  ```

  **C implementation:** [msresamp.proto.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp.proto.c&lang=en#line-83)

  Source: [liquid.h:5305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5305) · [LMX adapter: audio.lm2:8949](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8949) · [liquid.h:5352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5352) · [LMX adapter: audio.lm2:8949](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8949)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2d9cd7d8c5a1a028).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5352 (liquid_dsp: msresamp_rrrf_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5352) · [LMX adapter: audio.lm2:8949](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8949)

- [`audio\dsp\msresamp_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L28928)

  Destroy multi-stage arbitrary resampler

  **Call shape [`msresamp_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L28928):**

  ```lm2
  audio\dsp\liquid_dsp\msresamp_rrrf_destroy(input__q)
  ```

  **C implementation:** [msresamp.proto.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp.proto.c&lang=en#line-171)

  Source: [liquid.h:5314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5314) · [LMX adapter: audio.lm2:28922](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28922) · [liquid.h:5352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5352) · [LMX adapter: audio.lm2:28922](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28922)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a1ef4d9d03025b38).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5352 (liquid_dsp: msresamp_rrrf_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5352) · [LMX adapter: audio.lm2:28922](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28922)

- [`audio\dsp\msresamp_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L18695)

  Execute multi-stage resampler on one or more input samples. The number of output samples depends upon the resampling rate and the number of input samples. In general it is good practice to allocate at least \( \lceil{ 1 + 2 r n_x \rceil} \) samples in the output array to avoid overflows.

  **Call shape [`msresamp_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L18695):**

  ```lm2
  audio\dsp\liquid_dsp\msresamp_rrrf_execute(input__q input__x input__nx input__y input__ny)
  ```

  **C implementation:** [msresamp.proto.c:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp.proto.c&lang=en#line-314)

  Source: [liquid.h:5336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5336) · [LMX adapter: audio.lm2:18679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-18679) · [liquid.h:5352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5352) · [LMX adapter: audio.lm2:18679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-18679)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_bf651961a6b3c789).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5352 (liquid_dsp: msresamp_rrrf_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5352) · [LMX adapter: audio.lm2:18679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-18679)

- [`audio\dsp\msresamp_rrrf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L28912)

  Get filter delay (output samples)

  **Call shape [`msresamp_rrrf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L28912):**

  ```lm2
  audio\dsp\liquid_dsp\msresamp_rrrf_get_delay(input__q)
  ```

  **C implementation:** [msresamp.proto.c:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp.proto.c&lang=en#line-257)

  Source: [liquid.h:5323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5323) · [LMX adapter: audio.lm2:28906](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28906) · [liquid.h:5352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5352) · [LMX adapter: audio.lm2:28906](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28906)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a631543fb778bd53).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5352 (liquid_dsp: msresamp_rrrf_get_delay)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5352) · [LMX adapter: audio.lm2:28906](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28906)

- [`audio\dsp\msresamp_rrrf_get_num_output`](../../docs/core_catalog/bindings/audio.lm2#L18708)

  Get the number of output samples given current state and input buffer size.

  **Call shape [`msresamp_rrrf_get_num_output`](../../docs/core_catalog/bindings/audio.lm2#L18708):**

  ```lm2
  audio\dsp\liquid_dsp\msresamp_rrrf_get_num_output(input__q input__num_input)
  ```

  **C implementation:** [msresamp.proto.c:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp.proto.c&lang=en#line-290)

  Source: [liquid.h:5329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5329) · [LMX adapter: audio.lm2:18700](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-18700) · [liquid.h:5352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5352) · [LMX adapter: audio.lm2:18700](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-18700)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_bdfc9e6c73c140b2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5352 (liquid_dsp: msresamp_rrrf_get_num_output)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5352) · [LMX adapter: audio.lm2:18700](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-18700)

- [`audio\dsp\msresamp_rrrf_get_rate`](../../docs/core_catalog/bindings/audio.lm2#L28918)

  get overall resampling rate

  **Call shape [`msresamp_rrrf_get_rate`](../../docs/core_catalog/bindings/audio.lm2#L28918):**

  ```lm2
  audio\dsp\liquid_dsp\msresamp_rrrf_get_rate(input__q)
  ```

  **C implementation:** [msresamp.proto.c:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp.proto.c&lang=en#line-284)

  Source: [liquid.h:5326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5326) · [LMX adapter: audio.lm2:28906](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28906) · [liquid.h:5352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5352) · [LMX adapter: audio.lm2:28906](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28906)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3d557417d79764c0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5352 (liquid_dsp: msresamp_rrrf_get_rate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5352) · [LMX adapter: audio.lm2:28906](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28906)

- [`audio\dsp\msresamp_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L28934)

  Print msresamp object internals to stdout

  **Call shape [`msresamp_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L28934):**

  ```lm2
  audio\dsp\liquid_dsp\msresamp_rrrf_print(input__q)
  ```

  **C implementation:** [msresamp.proto.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp.proto.c&lang=en#line-188)

  Source: [liquid.h:5317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5317) · [LMX adapter: audio.lm2:28922](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28922) · [liquid.h:5352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5352) · [LMX adapter: audio.lm2:28922](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28922)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e936cab6e126db3c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5352 (liquid_dsp: msresamp_rrrf_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5352) · [LMX adapter: audio.lm2:28922](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28922)

- [`audio\dsp\msresamp_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L28940)

  Reset msresamp object internal state

  **Call shape [`msresamp_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L28940):**

  ```lm2
  audio\dsp\liquid_dsp\msresamp_rrrf_reset(input__q)
  ```

  **C implementation:** [msresamp.proto.c:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp.proto.c&lang=en#line-241)

  Source: [liquid.h:5320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5320) · [LMX adapter: audio.lm2:28922](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28922) · [liquid.h:5352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5352) · [LMX adapter: audio.lm2:28922](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28922)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b18f80c892a67dd0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5352 (liquid_dsp: msresamp_rrrf_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5352) · [LMX adapter: audio.lm2:28922](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28922)

<a id="family-dsp-polynomial"></a>
### Polynomials

| Arguments | Meaning and use |
| --- | --- |
| `_x`, `_y`, `_n` | Coordinates and values of `_n` known interpolation points. |
| `_x0` | Coordinate at which the interpolated value is evaluated. |

- [`audio\dsp\poly_interp_lagrange`](../../docs/core_catalog/bindings/audio.lm2#L19982)

  Perform Lagrange polynomial interpolation on data set without computing coefficients as an intermediate step.

  **Call shape [`poly_interp_lagrange`](../../docs/core_catalog/bindings/audio.lm2#L19982):**

  ```lm2
  audio\dsp\liquid_dsp\poly_interp_lagrange(input__x input__y input__n input__x0)
  ```

  <a id="worked-capi_f651f985e9bd97c8"></a>
  **LMX example · `poly_interp_lagrange`**

  Measure how far the result of `poly_interp_lagrange` lies from `reference`.

  ```lm2
  double:
      observed := audio\dsp\liquid_dsp\poly_interp_lagrange(_x _y _n _x0)
      difference := observed - reference
  ```

  The sign gives the direction. For 2.5 and 2 the difference is 0.5.

  **C implementation:** [poly.lagrange.proto.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.lagrange.proto.c&lang=en#line-83)

  Source: [liquid.h:8033](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8033) · [LMX adapter: audio.lm2:19971](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19971) · [liquid.h:8156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8156) · [LMX adapter: audio.lm2:19971](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19971)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f651f985e9bd97c8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8156 (liquid_dsp: poly_interp_lagrange)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8156) · [LMX adapter: audio.lm2:19971](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19971)

- [`audio\dsp\polyc_interp_lagrange`](../../docs/core_catalog/bindings/audio.lm2#L21690)

  Perform Lagrange polynomial interpolation on data set without computing coefficients as an intermediate step.

  **Call shape [`polyc_interp_lagrange`](../../docs/core_catalog/bindings/audio.lm2#L21690):**

  ```lm2
  audio\dsp\liquid_dsp\polyc_interp_lagrange(input__x input__y input__n input__x0)
  ```

  **C implementation:** [poly.lagrange.proto.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.lagrange.proto.c&lang=en#line-83)

  Source: [liquid.h:8033](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8033) · [LMX adapter: audio.lm2:21679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21679) · [liquid.h:8164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8164) · [LMX adapter: audio.lm2:21679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21679)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_749736a916f253b9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8164 (liquid_dsp: polyc_interp_lagrange)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8164) · [LMX adapter: audio.lm2:21679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21679)

- [`audio\dsp\polycf_interp_lagrange`](../../docs/core_catalog/bindings/audio.lm2#L22324)

  Perform Lagrange polynomial interpolation on data set without computing coefficients as an intermediate step.

  **Call shape [`polycf_interp_lagrange`](../../docs/core_catalog/bindings/audio.lm2#L22324):**

  ```lm2
  audio\dsp\liquid_dsp\polycf_interp_lagrange(input__x input__y input__n input__x0)
  ```

  **C implementation:** [poly.lagrange.proto.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.lagrange.proto.c&lang=en#line-83)

  Source: [liquid.h:8033](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8033) · [LMX adapter: audio.lm2:22313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22313) · [liquid.h:8168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8168) · [LMX adapter: audio.lm2:22313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22313)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a239127074da03ef).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8168 (liquid_dsp: polycf_interp_lagrange)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8168) · [LMX adapter: audio.lm2:22313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22313)

- [`audio\dsp\polyf_interp_lagrange`](../../docs/core_catalog/bindings/audio.lm2#L20593)

  Perform Lagrange polynomial interpolation on data set without computing coefficients as an intermediate step.

  **Call shape [`polyf_interp_lagrange`](../../docs/core_catalog/bindings/audio.lm2#L20593):**

  ```lm2
  audio\dsp\liquid_dsp\polyf_interp_lagrange(input__x input__y input__n input__x0)
  ```

  **C implementation:** [poly.lagrange.proto.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.lagrange.proto.c&lang=en#line-83)

  Source: [liquid.h:8033](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8033) · [LMX adapter: audio.lm2:20582](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20582) · [liquid.h:8160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8160) · [LMX adapter: audio.lm2:20582](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20582)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6df5f7617dd485e7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8160 (liquid_dsp: polyf_interp_lagrange)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8160) · [LMX adapter: audio.lm2:20582](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20582)

<a id="family-dsp-resamp2"></a>
### Factor-of-two rate changes

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_x`, `_y` | Decimation reads two samples and writes one; interpolation reads one and writes two. |
| `_m`, `_f0`, `_as` | Filter semi-length, normalized center frequency and attenuation in dB. |
| `_scale` | Output-sample scale: a value for `set_scale`, a result location for `get_scale`. |

- [`audio\dsp\resamp2_cccf_analyzer_execute`](../../docs/core_catalog/bindings/audio.lm2#L23650)

  Execute resampler as half-band analysis filterbank on a pair of sequential time-domain input samples. The decimated outputs of the low- and high-pass equivalent filters are stored in \(y_0\) and \(y_1\), respectively.

  **Call shape [`resamp2_cccf_analyzer_execute`](../../docs/core_catalog/bindings/audio.lm2#L23650):**

  ```lm2
  audio\dsp\liquid_dsp\resamp2_cccf_analyzer_execute(input__q input__x input__y)
  ```

  **C implementation:** [resamp2.proto.c:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp2.proto.c&lang=en#line-294)

  Source: [liquid.h:4827](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4827) · [LMX adapter: audio.lm2:23640](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23640) · [liquid.h:4876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4876) · [LMX adapter: audio.lm2:23640](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23640)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f0b83f5578102730).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4876 (liquid_dsp: resamp2_cccf_analyzer_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4876) · [LMX adapter: audio.lm2:23640](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23640)

- [`audio\dsp\resamp2_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L30476)

  Copy object including all internal objects and state

  **Call shape [`resamp2_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L30476):**

  ```lm2
  audio\dsp\liquid_dsp\resamp2_cccf_copy(input__q)
  ```

  **C implementation:** [resamp2.proto.c:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp2.proto.c&lang=en#line-159)

  Source: [liquid.h:4788](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4788) · [LMX adapter: audio.lm2:30470](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30470) · [liquid.h:4876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4876) · [LMX adapter: audio.lm2:30470](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30470)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2998741503718b43).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4876 (liquid_dsp: resamp2_cccf_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4876) · [LMX adapter: audio.lm2:30470](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30470)

- [`audio\dsp\resamp2_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L25934)

  Create half-band resampler from design prototype.

  **Call shape [`resamp2_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L25934):**

  ```lm2
  audio\dsp\liquid_dsp\resamp2_cccf_create(input__m input__f0 input__as)
  ```

  **C implementation:** [resamp2.proto.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp2.proto.c&lang=en#line-55)

  Source: [liquid.h:4770](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4770) · [LMX adapter: audio.lm2:25925](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25925) · [liquid.h:4876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4876) · [LMX adapter: audio.lm2:25925](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25925)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b8737011b19e37c5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4876 (liquid_dsp: resamp2_cccf_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4876) · [LMX adapter: audio.lm2:25925](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25925)

- [`audio\dsp\resamp2_cccf_decim_execute`](../../docs/core_catalog/bindings/audio.lm2#L23658)

  Execute resampler as half-band decimator on a pair of sequential time-domain input samples.

  **Call shape [`resamp2_cccf_decim_execute`](../../docs/core_catalog/bindings/audio.lm2#L23658):**

  ```lm2
  audio\dsp\liquid_dsp\resamp2_cccf_decim_execute(input__q input__x input__y)
  ```

  **C implementation:** [resamp2.proto.c:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp2.proto.c&lang=en#line-349)

  Source: [liquid.h:4849](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4849) · [LMX adapter: audio.lm2:23640](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23640) · [liquid.h:4876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4876) · [LMX adapter: audio.lm2:23640](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23640)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b462776be3faf857).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4876 (liquid_dsp: resamp2_cccf_decim_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4876) · [LMX adapter: audio.lm2:23640](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23640)

- [`audio\dsp\resamp2_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L30486)

  Destroy resampler, freeing all internally-allocated memory

  **Call shape [`resamp2_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L30486):**

  ```lm2
  audio\dsp\liquid_dsp\resamp2_cccf_destroy(input__q)
  ```

  **C implementation:** [resamp2.proto.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp2.proto.c&lang=en#line-187)

  Source: [liquid.h:4791](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4791) · [LMX adapter: audio.lm2:30480](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30480) · [liquid.h:4876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4876) · [LMX adapter: audio.lm2:30480](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30480)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_eb22d9b2de63c7ee).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4876 (liquid_dsp: resamp2_cccf_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4876) · [LMX adapter: audio.lm2:30480](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30480)

- [`audio\dsp\resamp2_cccf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L30508)

  Get resampler filter delay (semi-length m)

  **Call shape [`resamp2_cccf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L30508):**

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

  Source: [liquid.h:4800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4800) · [LMX adapter: audio.lm2:30502](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30502) · [liquid.h:4876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4876) · [LMX adapter: audio.lm2:30502](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30502)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_7a81a8da9d7ceec9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4876 (liquid_dsp: resamp2_cccf_get_delay)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4876) · [LMX adapter: audio.lm2:30502](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30502)

- [`audio\dsp\resamp2_cccf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L23635)

  Get output scaling for resampler

  **Call shape [`resamp2_cccf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L23635):**

  ```lm2
  audio\dsp\liquid_dsp\resamp2_cccf_get_scale(input__q input__scale)
  ```

  **C implementation:** [resamp2.proto.c:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp2.proto.c&lang=en#line-238)

  Source: [liquid.h:4809](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4809) · [LMX adapter: audio.lm2:23627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23627) · [liquid.h:4876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4876) · [LMX adapter: audio.lm2:23627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23627)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5a2ec737b28a6942).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4876 (liquid_dsp: resamp2_cccf_get_scale)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4876) · [LMX adapter: audio.lm2:23627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23627)

- [`audio\dsp\resamp2_cccf_interp_execute`](../../docs/core_catalog/bindings/audio.lm2#L23605)

  Execute resampler as half-band interpolator on a single input sample

  **Call shape [`resamp2_cccf_interp_execute`](../../docs/core_catalog/bindings/audio.lm2#L23605):**

  ```lm2
  audio\dsp\liquid_dsp\resamp2_cccf_interp_execute(input__q input__x input__y)
  ```

  **C implementation:** [resamp2.proto.c:375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp2.proto.c&lang=en#line-375)

  Source: [liquid.h:4858](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4858) · [LMX adapter: audio.lm2:23595](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23595) · [liquid.h:4876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4876) · [LMX adapter: audio.lm2:23595](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23595)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_25bef7d1ae8a2eb5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4876 (liquid_dsp: resamp2_cccf_interp_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4876) · [LMX adapter: audio.lm2:23595](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23595)

- [`audio\dsp\resamp2_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L30492)

  print resampler object's internals to stdout

  **Call shape [`resamp2_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L30492):**

  ```lm2
  audio\dsp\liquid_dsp\resamp2_cccf_print(input__q)
  ```

  **C implementation:** [resamp2.proto.c:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp2.proto.c&lang=en#line-206)

  Source: [liquid.h:4794](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4794) · [LMX adapter: audio.lm2:30480](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30480) · [liquid.h:4876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4876) · [LMX adapter: audio.lm2:30480](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30480)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1f55aa41312e01dd).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4876 (liquid_dsp: resamp2_cccf_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4876) · [LMX adapter: audio.lm2:30480](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30480)

- [`audio\dsp\resamp2_cccf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L23684)

  Re-create half-band resampler with new properties

  **Call shape [`resamp2_cccf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L23684):**

  ```lm2
  audio\dsp\liquid_dsp\resamp2_cccf_recreate(input__q input__m input__f0 input__as)
  ```

  **C implementation:** [resamp2.proto.c:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp2.proto.c&lang=en#line-118)

  Source: [liquid.h:4778](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4778) · [LMX adapter: audio.lm2:23673](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23673) · [liquid.h:4876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4876) · [LMX adapter: audio.lm2:23673](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23673)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a63f1719c1b6d7e0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4876 (liquid_dsp: resamp2_cccf_recreate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4876) · [LMX adapter: audio.lm2:23673](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23673)

- [`audio\dsp\resamp2_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L30498)

  Reset internal buffer

  **Call shape [`resamp2_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L30498):**

  ```lm2
  audio\dsp\liquid_dsp\resamp2_cccf_reset(input__q)
  ```

  **C implementation:** [resamp2.proto.c:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp2.proto.c&lang=en#line-214)

  Source: [liquid.h:4797](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4797) · [LMX adapter: audio.lm2:30480](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30480) · [liquid.h:4876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4876) · [LMX adapter: audio.lm2:30480](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30480)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a852942bf6405d41).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4876 (liquid_dsp: resamp2_cccf_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4876) · [LMX adapter: audio.lm2:30480](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30480)

- [`audio\dsp\resamp2_cccf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L23590)

  Get output scaling for resampler

  **Call shape [`resamp2_cccf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L23590):**

  ```lm2
  audio\dsp\liquid_dsp\resamp2_cccf_set_scale(input__q input__scale)
  ```

  **C implementation:** [resamp2.proto.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp2.proto.c&lang=en#line-230)

  Source: [liquid.h:4803](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4803) · [LMX adapter: audio.lm2:23582](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23582) · [liquid.h:4876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4876) · [LMX adapter: audio.lm2:23582](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23582)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_7a131dafaee373ee).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4876 (liquid_dsp: resamp2_cccf_set_scale)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4876) · [LMX adapter: audio.lm2:23582](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23582)

- [`audio\dsp\resamp2_cccf_synthesizer_execute`](../../docs/core_catalog/bindings/audio.lm2#L23668)

  Execute resampler as half-band synthesis filterbank on a pair of input samples. The low- and high-pass input samples are provided by \(x_0\) and \(x_1\), respectively. The sequential time-domain output samples are stored in \(y_0\) and \(y_1\).

  **Call shape [`resamp2_cccf_synthesizer_execute`](../../docs/core_catalog/bindings/audio.lm2#L23668):**

  ```lm2
  audio\dsp\liquid_dsp\resamp2_cccf_synthesizer_execute(input__q input__x input__y)
  ```

  **C implementation:** [resamp2.proto.c:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp2.proto.c&lang=en#line-321)

  Source: [liquid.h:4838](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4838) · [LMX adapter: audio.lm2:23640](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23640) · [liquid.h:4876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4876) · [LMX adapter: audio.lm2:23640](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23640)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1e2edc7452c07c64).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4876 (liquid_dsp: resamp2_cccf_synthesizer_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4876) · [LMX adapter: audio.lm2:23640](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23640)

- [`audio\dsp\resamp2_crcf_analyzer_execute`](../../docs/core_catalog/bindings/audio.lm2#L23757)

  Execute resampler as half-band analysis filterbank on a pair of sequential time-domain input samples. The decimated outputs of the low- and high-pass equivalent filters are stored in \(y_0\) and \(y_1\), respectively.

  **Call shape [`resamp2_crcf_analyzer_execute`](../../docs/core_catalog/bindings/audio.lm2#L23757):**

  ```lm2
  audio\dsp\liquid_dsp\resamp2_crcf_analyzer_execute(input__q input__x input__y)
  ```

  **C implementation:** [resamp2.proto.c:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp2.proto.c&lang=en#line-294)

  Source: [liquid.h:4827](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4827) · [LMX adapter: audio.lm2:23747](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23747) · [liquid.h:4871](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4871) · [LMX adapter: audio.lm2:23747](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23747)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d82c4d1fc3d50886).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4871 (liquid_dsp: resamp2_crcf_analyzer_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4871) · [LMX adapter: audio.lm2:23747](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23747)

- [`audio\dsp\resamp2_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L30531)

  Copy object including all internal objects and state

  **Call shape [`resamp2_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L30531):**

  ```lm2
  audio\dsp\liquid_dsp\resamp2_crcf_copy(input__q)
  ```

  **C implementation:** [resamp2.proto.c:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp2.proto.c&lang=en#line-159)

  Source: [liquid.h:4788](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4788) · [LMX adapter: audio.lm2:30525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30525) · [liquid.h:4871](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4871) · [LMX adapter: audio.lm2:30525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30525)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2acb7d66bab1c5a9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4871 (liquid_dsp: resamp2_crcf_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4871) · [LMX adapter: audio.lm2:30525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30525)

- [`audio\dsp\resamp2_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L25947)

  Create half-band resampler from design prototype.

  **Call shape [`resamp2_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L25947):**

  ```lm2
  audio\dsp\liquid_dsp\resamp2_crcf_create(input__m input__f0 input__as)
  ```

  **C implementation:** [resamp2.proto.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp2.proto.c&lang=en#line-55)

  Source: [liquid.h:4770](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4770) · [LMX adapter: audio.lm2:25938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25938) · [liquid.h:4871](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4871) · [LMX adapter: audio.lm2:25938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25938)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_bd41345359e8d04a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4871 (liquid_dsp: resamp2_crcf_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4871) · [LMX adapter: audio.lm2:25938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25938)

- [`audio\dsp\resamp2_crcf_decim_execute`](../../docs/core_catalog/bindings/audio.lm2#L23765)

  Execute resampler as half-band decimator on a pair of sequential time-domain input samples.

  **Call shape [`resamp2_crcf_decim_execute`](../../docs/core_catalog/bindings/audio.lm2#L23765):**

  ```lm2
  audio\dsp\liquid_dsp\resamp2_crcf_decim_execute(input__q input__x input__y)
  ```

  **C implementation:** [resamp2.proto.c:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp2.proto.c&lang=en#line-349)

  Source: [liquid.h:4849](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4849) · [LMX adapter: audio.lm2:23747](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23747) · [liquid.h:4871](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4871) · [LMX adapter: audio.lm2:23747](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23747)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d9eb7064732106d7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4871 (liquid_dsp: resamp2_crcf_decim_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4871) · [LMX adapter: audio.lm2:23747](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23747)

- [`audio\dsp\resamp2_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L30541)

  Destroy resampler, freeing all internally-allocated memory

  **Call shape [`resamp2_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L30541):**

  ```lm2
  audio\dsp\liquid_dsp\resamp2_crcf_destroy(input__q)
  ```

  **C implementation:** [resamp2.proto.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp2.proto.c&lang=en#line-187)

  Source: [liquid.h:4791](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4791) · [LMX adapter: audio.lm2:30535](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30535) · [liquid.h:4871](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4871) · [LMX adapter: audio.lm2:30535](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30535)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c115b946f48eb2f7).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4871 (liquid_dsp: resamp2_crcf_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4871) · [LMX adapter: audio.lm2:30535](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30535)

- [`audio\dsp\resamp2_crcf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L30563)

  Get resampler filter delay (semi-length m)

  **Call shape [`resamp2_crcf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L30563):**

  ```lm2
  audio\dsp\liquid_dsp\resamp2_crcf_get_delay(input__q)
  ```

  **C implementation:** [resamp2.proto.c:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp2.proto.c&lang=en#line-224)

  Source: [liquid.h:4800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4800) · [LMX adapter: audio.lm2:30557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30557) · [liquid.h:4871](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4871) · [LMX adapter: audio.lm2:30557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30557)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b821de392818e1a7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4871 (liquid_dsp: resamp2_crcf_get_delay)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4871) · [LMX adapter: audio.lm2:30557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30557)

- [`audio\dsp\resamp2_crcf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L23742)

  Get output scaling for resampler

  **Call shape [`resamp2_crcf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L23742):**

  ```lm2
  audio\dsp\liquid_dsp\resamp2_crcf_get_scale(input__q input__scale)
  ```

  **C implementation:** [resamp2.proto.c:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp2.proto.c&lang=en#line-238)

  Source: [liquid.h:4809](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4809) · [LMX adapter: audio.lm2:23734](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23734) · [liquid.h:4871](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4871) · [LMX adapter: audio.lm2:23734](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23734)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1a8039be679c461c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4871 (liquid_dsp: resamp2_crcf_get_scale)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4871) · [LMX adapter: audio.lm2:23734](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23734)

- [`audio\dsp\resamp2_crcf_interp_execute`](../../docs/core_catalog/bindings/audio.lm2#L23712)

  Execute resampler as half-band interpolator on a single input sample

  **Call shape [`resamp2_crcf_interp_execute`](../../docs/core_catalog/bindings/audio.lm2#L23712):**

  ```lm2
  audio\dsp\liquid_dsp\resamp2_crcf_interp_execute(input__q input__x input__y)
  ```

  **C implementation:** [resamp2.proto.c:375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp2.proto.c&lang=en#line-375)

  Source: [liquid.h:4858](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4858) · [LMX adapter: audio.lm2:23702](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23702) · [liquid.h:4871](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4871) · [LMX adapter: audio.lm2:23702](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23702)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_35697b245136ea04).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4871 (liquid_dsp: resamp2_crcf_interp_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4871) · [LMX adapter: audio.lm2:23702](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23702)

- [`audio\dsp\resamp2_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L30547)

  print resampler object's internals to stdout

  **Call shape [`resamp2_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L30547):**

  ```lm2
  audio\dsp\liquid_dsp\resamp2_crcf_print(input__q)
  ```

  **C implementation:** [resamp2.proto.c:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp2.proto.c&lang=en#line-206)

  Source: [liquid.h:4794](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4794) · [LMX adapter: audio.lm2:30535](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30535) · [liquid.h:4871](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4871) · [LMX adapter: audio.lm2:30535](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30535)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_8d1e5d18f2e8d297).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4871 (liquid_dsp: resamp2_crcf_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4871) · [LMX adapter: audio.lm2:30535](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30535)

- [`audio\dsp\resamp2_crcf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L23791)

  Re-create half-band resampler with new properties

  **Call shape [`resamp2_crcf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L23791):**

  ```lm2
  audio\dsp\liquid_dsp\resamp2_crcf_recreate(input__q input__m input__f0 input__as)
  ```

  **C implementation:** [resamp2.proto.c:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp2.proto.c&lang=en#line-118)

  Source: [liquid.h:4778](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4778) · [LMX adapter: audio.lm2:23780](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23780) · [liquid.h:4871](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4871) · [LMX adapter: audio.lm2:23780](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23780)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_8663b97c338ea14b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4871 (liquid_dsp: resamp2_crcf_recreate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4871) · [LMX adapter: audio.lm2:23780](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23780)

- [`audio\dsp\resamp2_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L30553)

  Reset internal buffer

  **Call shape [`resamp2_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L30553):**

  ```lm2
  audio\dsp\liquid_dsp\resamp2_crcf_reset(input__q)
  ```

  **C implementation:** [resamp2.proto.c:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp2.proto.c&lang=en#line-214)

  Source: [liquid.h:4797](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4797) · [LMX adapter: audio.lm2:30535](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30535) · [liquid.h:4871](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4871) · [LMX adapter: audio.lm2:30535](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30535)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e057246e639919f3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4871 (liquid_dsp: resamp2_crcf_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4871) · [LMX adapter: audio.lm2:30535](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30535)

- [`audio\dsp\resamp2_crcf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L23697)

  Get output scaling for resampler

  **Call shape [`resamp2_crcf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L23697):**

  ```lm2
  audio\dsp\liquid_dsp\resamp2_crcf_set_scale(input__q input__scale)
  ```

  **C implementation:** [resamp2.proto.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp2.proto.c&lang=en#line-230)

  Source: [liquid.h:4803](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4803) · [LMX adapter: audio.lm2:23689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23689) · [liquid.h:4871](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4871) · [LMX adapter: audio.lm2:23689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23689)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f0df0ead8004a1ed).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4871 (liquid_dsp: resamp2_crcf_set_scale)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4871) · [LMX adapter: audio.lm2:23689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23689)

- [`audio\dsp\resamp2_crcf_synthesizer_execute`](../../docs/core_catalog/bindings/audio.lm2#L23775)

  Execute resampler as half-band synthesis filterbank on a pair of input samples. The low- and high-pass input samples are provided by \(x_0\) and \(x_1\), respectively. The sequential time-domain output samples are stored in \(y_0\) and \(y_1\).

  **Call shape [`resamp2_crcf_synthesizer_execute`](../../docs/core_catalog/bindings/audio.lm2#L23775):**

  ```lm2
  audio\dsp\liquid_dsp\resamp2_crcf_synthesizer_execute(input__q input__x input__y)
  ```

  **C implementation:** [resamp2.proto.c:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp2.proto.c&lang=en#line-321)

  Source: [liquid.h:4838](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4838) · [LMX adapter: audio.lm2:23747](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23747) · [liquid.h:4871](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4871) · [LMX adapter: audio.lm2:23747](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23747)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_7c41b5e64b0a471a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4871 (liquid_dsp: resamp2_crcf_synthesizer_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4871) · [LMX adapter: audio.lm2:23747](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23747)

- [`audio\dsp\resamp2_rrrf_analyzer_execute`](../../docs/core_catalog/bindings/audio.lm2#L23864)

  Execute resampler as half-band analysis filterbank on a pair of sequential time-domain input samples. The decimated outputs of the low- and high-pass equivalent filters are stored in \(y_0\) and \(y_1\), respectively.

  **Call shape [`resamp2_rrrf_analyzer_execute`](../../docs/core_catalog/bindings/audio.lm2#L23864):**

  ```lm2
  audio\dsp\liquid_dsp\resamp2_rrrf_analyzer_execute(input__q input__x input__y)
  ```

  **C implementation:** [resamp2.proto.c:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp2.proto.c&lang=en#line-294)

  Source: [liquid.h:4827](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4827) · [LMX adapter: audio.lm2:23854](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23854) · [liquid.h:4866](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4866) · [LMX adapter: audio.lm2:23854](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23854)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4eeef646169da3a5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4866 (liquid_dsp: resamp2_rrrf_analyzer_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4866) · [LMX adapter: audio.lm2:23854](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23854)

- [`audio\dsp\resamp2_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L30586)

  Copy object including all internal objects and state

  **Call shape [`resamp2_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L30586):**

  ```lm2
  audio\dsp\liquid_dsp\resamp2_rrrf_copy(input__q)
  ```

  **C implementation:** [resamp2.proto.c:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp2.proto.c&lang=en#line-159)

  Source: [liquid.h:4788](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4788) · [LMX adapter: audio.lm2:30580](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30580) · [liquid.h:4866](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4866) · [LMX adapter: audio.lm2:30580](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30580)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2089434fd5cadb57).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4866 (liquid_dsp: resamp2_rrrf_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4866) · [LMX adapter: audio.lm2:30580](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30580)

- [`audio\dsp\resamp2_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L25960)

  Create half-band resampler from design prototype.

  **Call shape [`resamp2_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L25960):**

  ```lm2
  audio\dsp\liquid_dsp\resamp2_rrrf_create(input__m input__f0 input__as)
  ```

  **C implementation:** [resamp2.proto.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp2.proto.c&lang=en#line-55)

  Source: [liquid.h:4770](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4770) · [LMX adapter: audio.lm2:25951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25951) · [liquid.h:4866](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4866) · [LMX adapter: audio.lm2:25951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25951)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_66459b230b87072e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4866 (liquid_dsp: resamp2_rrrf_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4866) · [LMX adapter: audio.lm2:25951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25951)

- [`audio\dsp\resamp2_rrrf_decim_execute`](../../docs/core_catalog/bindings/audio.lm2#L23872)

  Execute resampler as half-band decimator on a pair of sequential time-domain input samples.

  **Call shape [`resamp2_rrrf_decim_execute`](../../docs/core_catalog/bindings/audio.lm2#L23872):**

  ```lm2
  audio\dsp\liquid_dsp\resamp2_rrrf_decim_execute(input__q input__x input__y)
  ```

  **C implementation:** [resamp2.proto.c:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp2.proto.c&lang=en#line-349)

  Source: [liquid.h:4849](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4849) · [LMX adapter: audio.lm2:23854](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23854) · [liquid.h:4866](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4866) · [LMX adapter: audio.lm2:23854](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23854)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_82d98aff075d4910).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4866 (liquid_dsp: resamp2_rrrf_decim_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4866) · [LMX adapter: audio.lm2:23854](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23854)

- [`audio\dsp\resamp2_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L30596)

  Destroy resampler, freeing all internally-allocated memory

  **Call shape [`resamp2_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L30596):**

  ```lm2
  audio\dsp\liquid_dsp\resamp2_rrrf_destroy(input__q)
  ```

  **C implementation:** [resamp2.proto.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp2.proto.c&lang=en#line-187)

  Source: [liquid.h:4791](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4791) · [LMX adapter: audio.lm2:30590](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30590) · [liquid.h:4866](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4866) · [LMX adapter: audio.lm2:30590](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30590)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ab6233c324f8816d).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4866 (liquid_dsp: resamp2_rrrf_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4866) · [LMX adapter: audio.lm2:30590](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30590)

- [`audio\dsp\resamp2_rrrf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L30618)

  Get resampler filter delay (semi-length m)

  **Call shape [`resamp2_rrrf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L30618):**

  ```lm2
  audio\dsp\liquid_dsp\resamp2_rrrf_get_delay(input__q)
  ```

  **C implementation:** [resamp2.proto.c:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp2.proto.c&lang=en#line-224)

  Source: [liquid.h:4800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4800) · [LMX adapter: audio.lm2:30612](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30612) · [liquid.h:4866](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4866) · [LMX adapter: audio.lm2:30612](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30612)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_42ed6e4bb798cd6c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4866 (liquid_dsp: resamp2_rrrf_get_delay)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4866) · [LMX adapter: audio.lm2:30612](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30612)

- [`audio\dsp\resamp2_rrrf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L23849)

  Get output scaling for resampler

  **Call shape [`resamp2_rrrf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L23849):**

  ```lm2
  audio\dsp\liquid_dsp\resamp2_rrrf_get_scale(input__q input__scale)
  ```

  **C implementation:** [resamp2.proto.c:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp2.proto.c&lang=en#line-238)

  Source: [liquid.h:4809](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4809) · [LMX adapter: audio.lm2:23841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23841) · [liquid.h:4866](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4866) · [LMX adapter: audio.lm2:23841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23841)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b5506b295954b91f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4866 (liquid_dsp: resamp2_rrrf_get_scale)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4866) · [LMX adapter: audio.lm2:23841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23841)

- [`audio\dsp\resamp2_rrrf_interp_execute`](../../docs/core_catalog/bindings/audio.lm2#L23819)

  Execute resampler as half-band interpolator on a single input sample

  **Call shape [`resamp2_rrrf_interp_execute`](../../docs/core_catalog/bindings/audio.lm2#L23819):**

  ```lm2
  audio\dsp\liquid_dsp\resamp2_rrrf_interp_execute(input__q input__x input__y)
  ```

  **C implementation:** [resamp2.proto.c:375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp2.proto.c&lang=en#line-375)

  Source: [liquid.h:4858](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4858) · [LMX adapter: audio.lm2:23809](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23809) · [liquid.h:4866](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4866) · [LMX adapter: audio.lm2:23809](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23809)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f8a8b0c5383a4824).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4866 (liquid_dsp: resamp2_rrrf_interp_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4866) · [LMX adapter: audio.lm2:23809](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23809)

- [`audio\dsp\resamp2_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L30602)

  print resampler object's internals to stdout

  **Call shape [`resamp2_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L30602):**

  ```lm2
  audio\dsp\liquid_dsp\resamp2_rrrf_print(input__q)
  ```

  **C implementation:** [resamp2.proto.c:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp2.proto.c&lang=en#line-206)

  Source: [liquid.h:4794](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4794) · [LMX adapter: audio.lm2:30590](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30590) · [liquid.h:4866](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4866) · [LMX adapter: audio.lm2:30590](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30590)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a689c3edd5fca994).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4866 (liquid_dsp: resamp2_rrrf_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4866) · [LMX adapter: audio.lm2:30590](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30590)

- [`audio\dsp\resamp2_rrrf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L23898)

  Re-create half-band resampler with new properties

  **Call shape [`resamp2_rrrf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L23898):**

  ```lm2
  audio\dsp\liquid_dsp\resamp2_rrrf_recreate(input__q input__m input__f0 input__as)
  ```

  **C implementation:** [resamp2.proto.c:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp2.proto.c&lang=en#line-118)

  Source: [liquid.h:4778](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4778) · [LMX adapter: audio.lm2:23887](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23887) · [liquid.h:4866](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4866) · [LMX adapter: audio.lm2:23887](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23887)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f8913475d05c59cc).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4866 (liquid_dsp: resamp2_rrrf_recreate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4866) · [LMX adapter: audio.lm2:23887](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23887)

- [`audio\dsp\resamp2_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L30608)

  Reset internal buffer

  **Call shape [`resamp2_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L30608):**

  ```lm2
  audio\dsp\liquid_dsp\resamp2_rrrf_reset(input__q)
  ```

  **C implementation:** [resamp2.proto.c:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp2.proto.c&lang=en#line-214)

  Source: [liquid.h:4797](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4797) · [LMX adapter: audio.lm2:30590](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30590) · [liquid.h:4866](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4866) · [LMX adapter: audio.lm2:30590](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30590)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0cdb89ebeb8323d9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4866 (liquid_dsp: resamp2_rrrf_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4866) · [LMX adapter: audio.lm2:30590](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30590)

- [`audio\dsp\resamp2_rrrf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L23804)

  Get output scaling for resampler

  **Call shape [`resamp2_rrrf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L23804):**

  ```lm2
  audio\dsp\liquid_dsp\resamp2_rrrf_set_scale(input__q input__scale)
  ```

  **C implementation:** [resamp2.proto.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp2.proto.c&lang=en#line-230)

  Source: [liquid.h:4803](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4803) · [LMX adapter: audio.lm2:23796](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23796) · [liquid.h:4866](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4866) · [LMX adapter: audio.lm2:23796](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23796)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a843513ceed63fbd).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4866 (liquid_dsp: resamp2_rrrf_set_scale)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4866) · [LMX adapter: audio.lm2:23796](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23796)

- [`audio\dsp\resamp2_rrrf_synthesizer_execute`](../../docs/core_catalog/bindings/audio.lm2#L23882)

  Execute resampler as half-band synthesis filterbank on a pair of input samples. The low- and high-pass input samples are provided by \(x_0\) and \(x_1\), respectively. The sequential time-domain output samples are stored in \(y_0\) and \(y_1\).

  **Call shape [`resamp2_rrrf_synthesizer_execute`](../../docs/core_catalog/bindings/audio.lm2#L23882):**

  ```lm2
  audio\dsp\liquid_dsp\resamp2_rrrf_synthesizer_execute(input__q input__x input__y)
  ```

  **C implementation:** [resamp2.proto.c:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp2.proto.c&lang=en#line-321)

  Source: [liquid.h:4838](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4838) · [LMX adapter: audio.lm2:23854](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23854) · [liquid.h:4866](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4866) · [LMX adapter: audio.lm2:23854](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23854)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5185827f50c4ba21).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4866 (liquid_dsp: resamp2_rrrf_synthesizer_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4866) · [LMX adapter: audio.lm2:23854](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23854)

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

- [`audio\dsp\resamp_cccf_adjust_rate`](../../docs/core_catalog/bindings/audio.lm2#L23923)

  adjust rate of arbitrary resampler

  **Call shape [`resamp_cccf_adjust_rate`](../../docs/core_catalog/bindings/audio.lm2#L23923):**

  ```lm2
  audio\dsp\liquid_dsp\resamp_cccf_adjust_rate(input__q input__gamma)
  ```

  **C implementation:** [resamp.fixed.proto.c:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=en#line-221)

  Source: [liquid.h:5139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5139) · [LMX adapter: audio.lm2:23915](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23915) · [liquid.h:5202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5202) · [LMX adapter: audio.lm2:23915](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23915)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4c5fc36f63227700).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5202 (liquid_dsp: resamp_cccf_adjust_rate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5202) · [LMX adapter: audio.lm2:23915](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23915)

- [`audio\dsp\resamp_cccf_adjust_timing_phase`](../../docs/core_catalog/bindings/audio.lm2#L23911)

  Adjust resampling timing phase

  **Call shape [`resamp_cccf_adjust_timing_phase`](../../docs/core_catalog/bindings/audio.lm2#L23911):**

  ```lm2
  audio\dsp\liquid_dsp\resamp_cccf_adjust_timing_phase(input__q input__delta)
  ```

  **C implementation:** [resamp.fixed.proto.c:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=en#line-252)

  Source: [liquid.h:5151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5151) · [LMX adapter: audio.lm2:23903](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23903) · [liquid.h:5202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5202) · [LMX adapter: audio.lm2:23903](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23903)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5976ded1c9291fe2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5202 (liquid_dsp: resamp_cccf_adjust_timing_phase)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5202) · [LMX adapter: audio.lm2:23903](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23903)

- [`audio\dsp\resamp_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L30642)

  Copy object including all internal objects and state

  **Call shape [`resamp_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L30642):**

  ```lm2
  audio\dsp\liquid_dsp\resamp_cccf_copy(input__q)
  ```

  **C implementation:** [resamp.fixed.proto.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=en#line-139)

  Source: [liquid.h:5103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5103) · [LMX adapter: audio.lm2:30635](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30635) · [liquid.h:5202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5202) · [LMX adapter: audio.lm2:30635](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30635)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a88bac2c04b2b17a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5202 (liquid_dsp: resamp_cccf_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5202) · [LMX adapter: audio.lm2:30635](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30635)

- [`audio\dsp\resamp_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L15619)

  Create arbitrary resampler object from filter prototype

  **Call shape [`resamp_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L15619):**

  ```lm2
  audio\dsp\liquid_dsp\resamp_cccf_create(input__rate input__m input__fc input__as input__npfb)
  ```

  **C implementation:** [resamp.fixed.proto.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=en#line-54)

  Source: [liquid.h:5079](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5079) · [LMX adapter: audio.lm2:15606](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15606) · [liquid.h:5202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5202) · [LMX adapter: audio.lm2:15606](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15606)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1e0b4d2d8a0788c6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5202 (liquid_dsp: resamp_cccf_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5202) · [LMX adapter: audio.lm2:15606](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15606)

- [`audio\dsp\resamp_cccf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L8969)

  Create arbitrary resampler object with a specified input resampling rate and default parameters. This is a simplified method to provide a basic resampler with a baseline set of parameters, abstracting away some of the complexities with the filterbank design. The default parameters are m = 7 (filter semi-length), fc = min(0.49,_rate/2) (filter cutoff frequency), as = 60 dB (filter stop-band attenuation), and npfb = 64 (number of filters in the bank).

  **Call shape [`resamp_cccf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L8969):**

  ```lm2
  audio\dsp\liquid_dsp\resamp_cccf_create_default(input__rate)
  ```

  **C implementation:** [resamp.fixed.proto.c:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=en#line-122)

  Source: [liquid.h:5091](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5091) · [LMX adapter: audio.lm2:8960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8960) · [liquid.h:5202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5202) · [LMX adapter: audio.lm2:8960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8960)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9b5cba5a27075ff2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5202 (liquid_dsp: resamp_cccf_create_default)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5202) · [LMX adapter: audio.lm2:8960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8960)

- [`audio\dsp\resamp_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L30664)

  Destroy arbitrary resampler object, freeing all internal memory

  **Call shape [`resamp_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L30664):**

  ```lm2
  audio\dsp\liquid_dsp\resamp_cccf_destroy(input__q)
  ```

  **C implementation:** [resamp.fixed.proto.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=en#line-157)

  Source: [liquid.h:5106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5106) · [LMX adapter: audio.lm2:30657](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30657) · [liquid.h:5202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5202) · [LMX adapter: audio.lm2:30657](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30657)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_009ca1361c7cc9a2).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5202 (liquid_dsp: resamp_cccf_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5202) · [LMX adapter: audio.lm2:30657](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30657)

- [`audio\dsp\resamp_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L23978)

  Execute arbitrary resampler on a single input sample and store the resulting samples in the output array. The number of output samples depends upon the resampling rate but will be at most \( \lceil{ r \rceil} \) samples.

  **Call shape [`resamp_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L23978):**

  ```lm2
  audio\dsp\liquid_dsp\resamp_cccf_execute(input__q input__x input__y input__num_written)
  ```

  **C implementation:** [resamp.fixed.proto.c:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=en#line-287)

  Source: [liquid.h:5164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5164) · [LMX adapter: audio.lm2:23965](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23965) · [liquid.h:5202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5202) · [LMX adapter: audio.lm2:23965](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23965)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_582b3b81d0fee0ca).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5202 (liquid_dsp: resamp_cccf_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5202) · [LMX adapter: audio.lm2:23965](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23965)

- [`audio\dsp\resamp_cccf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L24012)

  Execute arbitrary resampler on a block of input samples and store the resulting samples in the output array. The number of output samples depends upon the resampling rate and the number of input samples but will be at most \( \lceil{ r n_x \rceil} \) samples.

  **Call shape [`resamp_cccf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L24012):**

  ```lm2
  audio\dsp\liquid_dsp\resamp_cccf_execute_block(input__q input__x input__nx input__y input__ny)
  ```

  **C implementation:** [resamp.fixed.proto.c:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=en#line-318)

  Source: [liquid.h:5177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5177) · [LMX adapter: audio.lm2:23996](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23996) · [liquid.h:5202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5202) · [LMX adapter: audio.lm2:23996](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23996)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_673bd2eb30a2c598).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5202 (liquid_dsp: resamp_cccf_execute_block)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5202) · [LMX adapter: audio.lm2:23996](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23996)

- [`audio\dsp\resamp_cccf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L30689)

  Get resampler delay (filter semi-length \(m\))

  **Call shape [`resamp_cccf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L30689):**

  ```lm2
  audio\dsp\liquid_dsp\resamp_cccf_get_delay(input__q)
  ```

  **C implementation:** [resamp.fixed.proto.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=en#line-187)

  Source: [liquid.h:5115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5115) · [LMX adapter: audio.lm2:30682](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30682) · [liquid.h:5202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5202) · [LMX adapter: audio.lm2:30682](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30682)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_de37b32a1fd8bda6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5202 (liquid_dsp: resamp_cccf_get_delay)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5202) · [LMX adapter: audio.lm2:30682](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30682)

- [`audio\dsp\resamp_cccf_get_num_output`](../../docs/core_catalog/bindings/audio.lm2#L24025)

  Get the number of output samples given current state and input buffer size.

  **Call shape [`resamp_cccf_get_num_output`](../../docs/core_catalog/bindings/audio.lm2#L24025):**

  ```lm2
  audio\dsp\liquid_dsp\resamp_cccf_get_num_output(input__q input__num_input)
  ```

  **C implementation:** [resamp.fixed.proto.c:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=en#line-266)

  Source: [liquid.h:5157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5157) · [LMX adapter: audio.lm2:24017](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24017) · [liquid.h:5202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5202) · [LMX adapter: audio.lm2:24017](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24017)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a0b33956dc1e9aff).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5202 (liquid_dsp: resamp_cccf_get_num_output)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5202) · [LMX adapter: audio.lm2:24017](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24017)

- [`audio\dsp\resamp_cccf_get_rate`](../../docs/core_catalog/bindings/audio.lm2#L30653)

  Get rate of arbitrary resampler

  **Call shape [`resamp_cccf_get_rate`](../../docs/core_catalog/bindings/audio.lm2#L30653):**

  ```lm2
  audio\dsp\liquid_dsp\resamp_cccf_get_rate(input__q)
  ```

  <a id="worked-capi_ae45ddcc29bdf093"></a>
  **LMX example · `resamp_cccf_get_rate`**

  Measure how far the result of `resamp_cccf_get_rate` lies from `reference`.

  ```lm2
  float:
      observed := audio\dsp\liquid_dsp\resamp_cccf_get_rate(_q)
      difference := observed - reference
  ```

  The sign gives the direction. For 2.5 and 2 the difference is 0.5.

  **C implementation:** [resamp.fixed.proto.c:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=en#line-215)

  Source: [liquid.h:5136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5136) · [LMX adapter: audio.lm2:30646](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30646) · [liquid.h:5202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5202) · [LMX adapter: audio.lm2:30646](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30646)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ae45ddcc29bdf093).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5202 (liquid_dsp: resamp_cccf_get_rate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5202) · [LMX adapter: audio.lm2:30646](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30646)

- [`audio\dsp\resamp_cccf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L23991)

  Get output scaling for resampler

  **Call shape [`resamp_cccf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L23991):**

  ```lm2
  audio\dsp\liquid_dsp\resamp_cccf_get_scale(input__q input__scale)
  ```

  Source: [liquid.h:5124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5124) · [LMX adapter: audio.lm2:23983](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23983) · [liquid.h:5202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5202) · [LMX adapter: audio.lm2:23983](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23983)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d91f8fe106895be7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5202 (liquid_dsp: resamp_cccf_get_scale)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5202) · [LMX adapter: audio.lm2:23983](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23983)

- [`audio\dsp\resamp_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L30671)

  Print resamp object internals to stdout

  **Call shape [`resamp_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L30671):**

  ```lm2
  audio\dsp\liquid_dsp\resamp_cccf_print(input__q)
  ```

  **C implementation:** [resamp.fixed.proto.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=en#line-169)

  Source: [liquid.h:5109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5109) · [LMX adapter: audio.lm2:30657](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30657) · [liquid.h:5202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5202) · [LMX adapter: audio.lm2:30657](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30657)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a3f1f1fe52e1a7f3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5202 (liquid_dsp: resamp_cccf_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5202) · [LMX adapter: audio.lm2:30657](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30657)

- [`audio\dsp\resamp_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L30678)

  Reset resamp object internals

  **Call shape [`resamp_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L30678):**

  ```lm2
  audio\dsp\liquid_dsp\resamp_cccf_reset(input__q)
  ```

  **C implementation:** [resamp.fixed.proto.c:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=en#line-177)

  Source: [liquid.h:5112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5112) · [LMX adapter: audio.lm2:30657](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30657) · [liquid.h:5202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5202) · [LMX adapter: audio.lm2:30657](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30657)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_069887abf984c516).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5202 (liquid_dsp: resamp_cccf_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5202) · [LMX adapter: audio.lm2:30657](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30657)

- [`audio\dsp\resamp_cccf_set_rate`](../../docs/core_catalog/bindings/audio.lm2#L23935)

  Set rate of arbitrary resampler

  **Call shape [`resamp_cccf_set_rate`](../../docs/core_catalog/bindings/audio.lm2#L23935):**

  ```lm2
  audio\dsp\liquid_dsp\resamp_cccf_set_rate(input__q input__rate)
  ```

  **C implementation:** [resamp.fixed.proto.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=en#line-195)

  Source: [liquid.h:5130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5130) · [LMX adapter: audio.lm2:23927](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23927) · [liquid.h:5202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5202) · [LMX adapter: audio.lm2:23927](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23927)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4c5321d30fef0706).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5202 (liquid_dsp: resamp_cccf_set_rate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5202) · [LMX adapter: audio.lm2:23927](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23927)

- [`audio\dsp\resamp_cccf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L23960)

  Set output scaling for resampler

  **Call shape [`resamp_cccf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L23960):**

  ```lm2
  audio\dsp\liquid_dsp\resamp_cccf_set_scale(input__q input__scale)
  ```

  Source: [liquid.h:5118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5118) · [LMX adapter: audio.lm2:23952](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23952) · [liquid.h:5202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5202) · [LMX adapter: audio.lm2:23952](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23952)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0d6381a2b45ac2f5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5202 (liquid_dsp: resamp_cccf_set_scale)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5202) · [LMX adapter: audio.lm2:23952](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23952)

- [`audio\dsp\resamp_cccf_set_timing_phase`](../../docs/core_catalog/bindings/audio.lm2#L23947)

  Set resampling timing phase

  **Call shape [`resamp_cccf_set_timing_phase`](../../docs/core_catalog/bindings/audio.lm2#L23947):**

  ```lm2
  audio\dsp\liquid_dsp\resamp_cccf_set_timing_phase(input__q input__tau)
  ```

  **C implementation:** [resamp.fixed.proto.c:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=en#line-235)

  Source: [liquid.h:5145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5145) · [LMX adapter: audio.lm2:23939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23939) · [liquid.h:5202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5202) · [LMX adapter: audio.lm2:23939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23939)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_937f67eb7381a399).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5202 (liquid_dsp: resamp_cccf_set_timing_phase)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5202) · [LMX adapter: audio.lm2:23939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23939)

- [`audio\dsp\resamp_crcf_adjust_rate`](../../docs/core_catalog/bindings/audio.lm2#L24050)

  adjust rate of arbitrary resampler

  **Call shape [`resamp_crcf_adjust_rate`](../../docs/core_catalog/bindings/audio.lm2#L24050):**

  ```lm2
  audio\dsp\liquid_dsp\resamp_crcf_adjust_rate(input__q input__gamma)
  ```

  **C implementation:** [resamp.fixed.proto.c:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=en#line-221)

  Source: [liquid.h:5139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5139) · [LMX adapter: audio.lm2:24042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24042) · [liquid.h:5197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5197) · [LMX adapter: audio.lm2:24042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24042)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_10cf3a05a8a29fe9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5197 (liquid_dsp: resamp_crcf_adjust_rate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5197) · [LMX adapter: audio.lm2:24042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24042)

- [`audio\dsp\resamp_crcf_adjust_timing_phase`](../../docs/core_catalog/bindings/audio.lm2#L24038)

  Adjust resampling timing phase

  **Call shape [`resamp_crcf_adjust_timing_phase`](../../docs/core_catalog/bindings/audio.lm2#L24038):**

  ```lm2
  audio\dsp\liquid_dsp\resamp_crcf_adjust_timing_phase(input__q input__delta)
  ```

  **C implementation:** [resamp.fixed.proto.c:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=en#line-252)

  Source: [liquid.h:5151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5151) · [LMX adapter: audio.lm2:24030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24030) · [liquid.h:5197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5197) · [LMX adapter: audio.lm2:24030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24030)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_cd9aff2d1424a582).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5197 (liquid_dsp: resamp_crcf_adjust_timing_phase)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5197) · [LMX adapter: audio.lm2:24030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24030)

- [`audio\dsp\resamp_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L30713)

  Copy object including all internal objects and state

  **Call shape [`resamp_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L30713):**

  ```lm2
  audio\dsp\liquid_dsp\resamp_crcf_copy(input__q)
  ```

  **C implementation:** [resamp.fixed.proto.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=en#line-139)

  Source: [liquid.h:5103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5103) · [LMX adapter: audio.lm2:30706](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30706) · [liquid.h:5197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5197) · [LMX adapter: audio.lm2:30706](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30706)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a3be3ac248f79a50).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5197 (liquid_dsp: resamp_crcf_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5197) · [LMX adapter: audio.lm2:30706](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30706)

- [`audio\dsp\resamp_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L15636)

  Create arbitrary resampler object from filter prototype

  **Call shape [`resamp_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L15636):**

  ```lm2
  audio\dsp\liquid_dsp\resamp_crcf_create(input__rate input__m input__fc input__as input__npfb)
  ```

  **C implementation:** [resamp.fixed.proto.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=en#line-54)

  Source: [liquid.h:5079](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5079) · [LMX adapter: audio.lm2:15623](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15623) · [liquid.h:5197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5197) · [LMX adapter: audio.lm2:15623](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15623)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5f2f17dc819108ce).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5197 (liquid_dsp: resamp_crcf_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5197) · [LMX adapter: audio.lm2:15623](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15623)

- [`audio\dsp\resamp_crcf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L8982)

  Create arbitrary resampler object with a specified input resampling rate and default parameters. This is a simplified method to provide a basic resampler with a baseline set of parameters, abstracting away some of the complexities with the filterbank design. The default parameters are m = 7 (filter semi-length), fc = min(0.49,_rate/2) (filter cutoff frequency), as = 60 dB (filter stop-band attenuation), and npfb = 64 (number of filters in the bank).

  **Call shape [`resamp_crcf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L8982):**

  ```lm2
  audio\dsp\liquid_dsp\resamp_crcf_create_default(input__rate)
  ```

  **C implementation:** [resamp.fixed.proto.c:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=en#line-122)

  Source: [liquid.h:5091](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5091) · [LMX adapter: audio.lm2:8973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8973) · [liquid.h:5197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5197) · [LMX adapter: audio.lm2:8973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8973)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_67480e6a7e73e5e9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5197 (liquid_dsp: resamp_crcf_create_default)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5197) · [LMX adapter: audio.lm2:8973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8973)

- [`audio\dsp\resamp_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L30735)

  Destroy arbitrary resampler object, freeing all internal memory

  **Call shape [`resamp_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L30735):**

  ```lm2
  audio\dsp\liquid_dsp\resamp_crcf_destroy(input__q)
  ```

  **C implementation:** [resamp.fixed.proto.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=en#line-157)

  Source: [liquid.h:5106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5106) · [LMX adapter: audio.lm2:30728](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30728) · [liquid.h:5197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5197) · [LMX adapter: audio.lm2:30728](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30728)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3d4d0826147c3597).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5197 (liquid_dsp: resamp_crcf_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5197) · [LMX adapter: audio.lm2:30728](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30728)

- [`audio\dsp\resamp_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L24104)

  Execute arbitrary resampler on a single input sample and store the resulting samples in the output array. The number of output samples depends upon the resampling rate but will be at most \( \lceil{ r \rceil} \) samples.

  **Call shape [`resamp_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L24104):**

  ```lm2
  audio\dsp\liquid_dsp\resamp_crcf_execute(input__q input__x input__y input__num_written)
  ```

  **C implementation:** [resamp.fixed.proto.c:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=en#line-287)

  Source: [liquid.h:5164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5164) · [LMX adapter: audio.lm2:24091](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24091) · [liquid.h:5197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5197) · [LMX adapter: audio.lm2:24091](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24091)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0c22abdace9f5a67).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5197 (liquid_dsp: resamp_crcf_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5197) · [LMX adapter: audio.lm2:24091](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24091)

- [`audio\dsp\resamp_crcf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L24138)

  Execute arbitrary resampler on a block of input samples and store the resulting samples in the output array. The number of output samples depends upon the resampling rate and the number of input samples but will be at most \( \lceil{ r n_x \rceil} \) samples.

  **Call shape [`resamp_crcf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L24138):**

  ```lm2
  audio\dsp\liquid_dsp\resamp_crcf_execute_block(input__q input__x input__nx input__y input__ny)
  ```

  **C implementation:** [resamp.fixed.proto.c:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=en#line-318)

  Source: [liquid.h:5177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5177) · [LMX adapter: audio.lm2:24122](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24122) · [liquid.h:5197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5197) · [LMX adapter: audio.lm2:24122](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24122)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0bb0343e563f0e9e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5197 (liquid_dsp: resamp_crcf_execute_block)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5197) · [LMX adapter: audio.lm2:24122](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24122)

- [`audio\dsp\resamp_crcf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L30760)

  Get resampler delay (filter semi-length \(m\))

  **Call shape [`resamp_crcf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L30760):**

  ```lm2
  audio\dsp\liquid_dsp\resamp_crcf_get_delay(input__q)
  ```

  **C implementation:** [resamp.fixed.proto.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=en#line-187)

  Source: [liquid.h:5115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5115) · [LMX adapter: audio.lm2:30753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30753) · [liquid.h:5197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5197) · [LMX adapter: audio.lm2:30753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30753)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c6f624ac8bd76dc5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5197 (liquid_dsp: resamp_crcf_get_delay)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5197) · [LMX adapter: audio.lm2:30753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30753)

- [`audio\dsp\resamp_crcf_get_num_output`](../../docs/core_catalog/bindings/audio.lm2#L24151)

  Get the number of output samples given current state and input buffer size.

  **Call shape [`resamp_crcf_get_num_output`](../../docs/core_catalog/bindings/audio.lm2#L24151):**

  ```lm2
  audio\dsp\liquid_dsp\resamp_crcf_get_num_output(input__q input__num_input)
  ```

  **C implementation:** [resamp.fixed.proto.c:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=en#line-266)

  Source: [liquid.h:5157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5157) · [LMX adapter: audio.lm2:24143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24143) · [liquid.h:5197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5197) · [LMX adapter: audio.lm2:24143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24143)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e404025ac65f63df).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5197 (liquid_dsp: resamp_crcf_get_num_output)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5197) · [LMX adapter: audio.lm2:24143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24143)

- [`audio\dsp\resamp_crcf_get_rate`](../../docs/core_catalog/bindings/audio.lm2#L30724)

  Get rate of arbitrary resampler

  **Call shape [`resamp_crcf_get_rate`](../../docs/core_catalog/bindings/audio.lm2#L30724):**

  ```lm2
  audio\dsp\liquid_dsp\resamp_crcf_get_rate(input__q)
  ```

  **C implementation:** [resamp.fixed.proto.c:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=en#line-215)

  Source: [liquid.h:5136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5136) · [LMX adapter: audio.lm2:30717](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30717) · [liquid.h:5197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5197) · [LMX adapter: audio.lm2:30717](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30717)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9273b8216ed0bf85).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5197 (liquid_dsp: resamp_crcf_get_rate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5197) · [LMX adapter: audio.lm2:30717](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30717)

- [`audio\dsp\resamp_crcf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L24117)

  Get output scaling for resampler

  **Call shape [`resamp_crcf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L24117):**

  ```lm2
  audio\dsp\liquid_dsp\resamp_crcf_get_scale(input__q input__scale)
  ```

  Source: [liquid.h:5124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5124) · [LMX adapter: audio.lm2:24109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24109) · [liquid.h:5197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5197) · [LMX adapter: audio.lm2:24109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24109)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_56529b48446f92e8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5197 (liquid_dsp: resamp_crcf_get_scale)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5197) · [LMX adapter: audio.lm2:24109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24109)

- [`audio\dsp\resamp_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L30742)

  Print resamp object internals to stdout

  **Call shape [`resamp_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L30742):**

  ```lm2
  audio\dsp\liquid_dsp\resamp_crcf_print(input__q)
  ```

  **C implementation:** [resamp.fixed.proto.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=en#line-169)

  Source: [liquid.h:5109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5109) · [LMX adapter: audio.lm2:30728](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30728) · [liquid.h:5197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5197) · [LMX adapter: audio.lm2:30728](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30728)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9be639d15d9aa312).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5197 (liquid_dsp: resamp_crcf_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5197) · [LMX adapter: audio.lm2:30728](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30728)

- [`audio\dsp\resamp_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L30749)

  Reset resamp object internals

  **Call shape [`resamp_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L30749):**

  ```lm2
  audio\dsp\liquid_dsp\resamp_crcf_reset(input__q)
  ```

  **C implementation:** [resamp.fixed.proto.c:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=en#line-177)

  Source: [liquid.h:5112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5112) · [LMX adapter: audio.lm2:30728](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30728) · [liquid.h:5197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5197) · [LMX adapter: audio.lm2:30728](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30728)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9e6a33a61b23d8df).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5197 (liquid_dsp: resamp_crcf_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5197) · [LMX adapter: audio.lm2:30728](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30728)

- [`audio\dsp\resamp_crcf_set_rate`](../../docs/core_catalog/bindings/audio.lm2#L24062)

  Set rate of arbitrary resampler

  **Call shape [`resamp_crcf_set_rate`](../../docs/core_catalog/bindings/audio.lm2#L24062):**

  ```lm2
  audio\dsp\liquid_dsp\resamp_crcf_set_rate(input__q input__rate)
  ```

  **C implementation:** [resamp.fixed.proto.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=en#line-195)

  Source: [liquid.h:5130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5130) · [LMX adapter: audio.lm2:24054](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24054) · [liquid.h:5197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5197) · [LMX adapter: audio.lm2:24054](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24054)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_fc5793545dbf8719).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5197 (liquid_dsp: resamp_crcf_set_rate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5197) · [LMX adapter: audio.lm2:24054](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24054)

- [`audio\dsp\resamp_crcf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L24074)

  Set output scaling for resampler

  **Call shape [`resamp_crcf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L24074):**

  ```lm2
  audio\dsp\liquid_dsp\resamp_crcf_set_scale(input__q input__scale)
  ```

  Source: [liquid.h:5118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5118) · [LMX adapter: audio.lm2:24066](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24066) · [liquid.h:5197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5197) · [LMX adapter: audio.lm2:24066](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24066)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6d84e3a845a89c85).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5197 (liquid_dsp: resamp_crcf_set_scale)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5197) · [LMX adapter: audio.lm2:24066](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24066)

- [`audio\dsp\resamp_crcf_set_timing_phase`](../../docs/core_catalog/bindings/audio.lm2#L24086)

  Set resampling timing phase

  **Call shape [`resamp_crcf_set_timing_phase`](../../docs/core_catalog/bindings/audio.lm2#L24086):**

  ```lm2
  audio\dsp\liquid_dsp\resamp_crcf_set_timing_phase(input__q input__tau)
  ```

  **C implementation:** [resamp.fixed.proto.c:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=en#line-235)

  Source: [liquid.h:5145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5145) · [LMX adapter: audio.lm2:24078](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24078) · [liquid.h:5197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5197) · [LMX adapter: audio.lm2:24078](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24078)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f7cfe1e2b69f98dc).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5197 (liquid_dsp: resamp_crcf_set_timing_phase)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5197) · [LMX adapter: audio.lm2:24078](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24078)

- [`audio\dsp\resamp_rrrf_adjust_rate`](../../docs/core_catalog/bindings/audio.lm2#L24176)

  adjust rate of arbitrary resampler

  **Call shape [`resamp_rrrf_adjust_rate`](../../docs/core_catalog/bindings/audio.lm2#L24176):**

  ```lm2
  audio\dsp\liquid_dsp\resamp_rrrf_adjust_rate(input__q input__gamma)
  ```

  **C implementation:** [resamp.fixed.proto.c:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=en#line-221)

  Source: [liquid.h:5139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5139) · [LMX adapter: audio.lm2:24168](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24168) · [liquid.h:5192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5192) · [LMX adapter: audio.lm2:24168](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24168)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9d7da12e14e9e22f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5192 (liquid_dsp: resamp_rrrf_adjust_rate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5192) · [LMX adapter: audio.lm2:24168](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24168)

- [`audio\dsp\resamp_rrrf_adjust_timing_phase`](../../docs/core_catalog/bindings/audio.lm2#L24164)

  Adjust resampling timing phase

  **Call shape [`resamp_rrrf_adjust_timing_phase`](../../docs/core_catalog/bindings/audio.lm2#L24164):**

  ```lm2
  audio\dsp\liquid_dsp\resamp_rrrf_adjust_timing_phase(input__q input__delta)
  ```

  **C implementation:** [resamp.fixed.proto.c:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=en#line-252)

  Source: [liquid.h:5151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5151) · [LMX adapter: audio.lm2:24156](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24156) · [liquid.h:5192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5192) · [LMX adapter: audio.lm2:24156](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24156)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_7175414c678754db).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5192 (liquid_dsp: resamp_rrrf_adjust_timing_phase)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5192) · [LMX adapter: audio.lm2:24156](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24156)

- [`audio\dsp\resamp_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L30784)

  Copy object including all internal objects and state

  **Call shape [`resamp_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L30784):**

  ```lm2
  audio\dsp\liquid_dsp\resamp_rrrf_copy(input__q)
  ```

  **C implementation:** [resamp.fixed.proto.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=en#line-139)

  Source: [liquid.h:5103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5103) · [LMX adapter: audio.lm2:30777](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30777) · [liquid.h:5192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5192) · [LMX adapter: audio.lm2:30777](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30777)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_be6a2aed445b72a8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5192 (liquid_dsp: resamp_rrrf_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5192) · [LMX adapter: audio.lm2:30777](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30777)

- [`audio\dsp\resamp_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L15653)

  Create arbitrary resampler object from filter prototype

  **Call shape [`resamp_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L15653):**

  ```lm2
  audio\dsp\liquid_dsp\resamp_rrrf_create(input__rate input__m input__fc input__as input__npfb)
  ```

  **C implementation:** [resamp.fixed.proto.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=en#line-54)

  Source: [liquid.h:5079](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5079) · [LMX adapter: audio.lm2:15640](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15640) · [liquid.h:5192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5192) · [LMX adapter: audio.lm2:15640](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15640)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_20b62bcbd36668ac).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5192 (liquid_dsp: resamp_rrrf_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5192) · [LMX adapter: audio.lm2:15640](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15640)

- [`audio\dsp\resamp_rrrf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L8995)

  Create arbitrary resampler object with a specified input resampling rate and default parameters. This is a simplified method to provide a basic resampler with a baseline set of parameters, abstracting away some of the complexities with the filterbank design. The default parameters are m = 7 (filter semi-length), fc = min(0.49,_rate/2) (filter cutoff frequency), as = 60 dB (filter stop-band attenuation), and npfb = 64 (number of filters in the bank).

  **Call shape [`resamp_rrrf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L8995):**

  ```lm2
  audio\dsp\liquid_dsp\resamp_rrrf_create_default(input__rate)
  ```

  **C implementation:** [resamp.fixed.proto.c:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=en#line-122)

  Source: [liquid.h:5091](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5091) · [LMX adapter: audio.lm2:8986](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8986) · [liquid.h:5192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5192) · [LMX adapter: audio.lm2:8986](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8986)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d49a402293178ff7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5192 (liquid_dsp: resamp_rrrf_create_default)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5192) · [LMX adapter: audio.lm2:8986](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8986)

- [`audio\dsp\resamp_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L30806)

  Destroy arbitrary resampler object, freeing all internal memory

  **Call shape [`resamp_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L30806):**

  ```lm2
  audio\dsp\liquid_dsp\resamp_rrrf_destroy(input__q)
  ```

  **C implementation:** [resamp.fixed.proto.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=en#line-157)

  Source: [liquid.h:5106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5106) · [LMX adapter: audio.lm2:30799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30799) · [liquid.h:5192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5192) · [LMX adapter: audio.lm2:30799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30799)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6337e23185cdf1ea).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5192 (liquid_dsp: resamp_rrrf_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5192) · [LMX adapter: audio.lm2:30799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30799)

- [`audio\dsp\resamp_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L24230)

  Execute arbitrary resampler on a single input sample and store the resulting samples in the output array. The number of output samples depends upon the resampling rate but will be at most \( \lceil{ r \rceil} \) samples.

  **Call shape [`resamp_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L24230):**

  ```lm2
  audio\dsp\liquid_dsp\resamp_rrrf_execute(input__q input__x input__y input__num_written)
  ```

  **C implementation:** [resamp.fixed.proto.c:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=en#line-287)

  Source: [liquid.h:5164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5164) · [LMX adapter: audio.lm2:24217](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24217) · [liquid.h:5192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5192) · [LMX adapter: audio.lm2:24217](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24217)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f3022c6cef289d72).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5192 (liquid_dsp: resamp_rrrf_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5192) · [LMX adapter: audio.lm2:24217](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24217)

- [`audio\dsp\resamp_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L24264)

  Execute arbitrary resampler on a block of input samples and store the resulting samples in the output array. The number of output samples depends upon the resampling rate and the number of input samples but will be at most \( \lceil{ r n_x \rceil} \) samples.

  **Call shape [`resamp_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L24264):**

  ```lm2
  audio\dsp\liquid_dsp\resamp_rrrf_execute_block(input__q input__x input__nx input__y input__ny)
  ```

  **C implementation:** [resamp.fixed.proto.c:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=en#line-318)

  Source: [liquid.h:5177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5177) · [LMX adapter: audio.lm2:24248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24248) · [liquid.h:5192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5192) · [LMX adapter: audio.lm2:24248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24248)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a35bc2f4937db49c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5192 (liquid_dsp: resamp_rrrf_execute_block)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5192) · [LMX adapter: audio.lm2:24248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24248)

- [`audio\dsp\resamp_rrrf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L30831)

  Get resampler delay (filter semi-length \(m\))

  **Call shape [`resamp_rrrf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L30831):**

  ```lm2
  audio\dsp\liquid_dsp\resamp_rrrf_get_delay(input__q)
  ```

  **C implementation:** [resamp.fixed.proto.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=en#line-187)

  Source: [liquid.h:5115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5115) · [LMX adapter: audio.lm2:30824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30824) · [liquid.h:5192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5192) · [LMX adapter: audio.lm2:30824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30824)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_fa6d63b4c32369a8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5192 (liquid_dsp: resamp_rrrf_get_delay)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5192) · [LMX adapter: audio.lm2:30824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30824)

- [`audio\dsp\resamp_rrrf_get_num_output`](../../docs/core_catalog/bindings/audio.lm2#L24277)

  Get the number of output samples given current state and input buffer size.

  **Call shape [`resamp_rrrf_get_num_output`](../../docs/core_catalog/bindings/audio.lm2#L24277):**

  ```lm2
  audio\dsp\liquid_dsp\resamp_rrrf_get_num_output(input__q input__num_input)
  ```

  **C implementation:** [resamp.fixed.proto.c:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=en#line-266)

  Source: [liquid.h:5157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5157) · [LMX adapter: audio.lm2:24269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24269) · [liquid.h:5192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5192) · [LMX adapter: audio.lm2:24269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24269)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5a0081615ff43819).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5192 (liquid_dsp: resamp_rrrf_get_num_output)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5192) · [LMX adapter: audio.lm2:24269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24269)

- [`audio\dsp\resamp_rrrf_get_rate`](../../docs/core_catalog/bindings/audio.lm2#L30795)

  Get rate of arbitrary resampler

  **Call shape [`resamp_rrrf_get_rate`](../../docs/core_catalog/bindings/audio.lm2#L30795):**

  ```lm2
  audio\dsp\liquid_dsp\resamp_rrrf_get_rate(input__q)
  ```

  **C implementation:** [resamp.fixed.proto.c:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=en#line-215)

  Source: [liquid.h:5136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5136) · [LMX adapter: audio.lm2:30788](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30788) · [liquid.h:5192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5192) · [LMX adapter: audio.lm2:30788](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30788)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_df32dbadb8c99c1f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5192 (liquid_dsp: resamp_rrrf_get_rate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5192) · [LMX adapter: audio.lm2:30788](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30788)

- [`audio\dsp\resamp_rrrf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L24243)

  Get output scaling for resampler

  **Call shape [`resamp_rrrf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L24243):**

  ```lm2
  audio\dsp\liquid_dsp\resamp_rrrf_get_scale(input__q input__scale)
  ```

  Source: [liquid.h:5124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5124) · [LMX adapter: audio.lm2:24235](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24235) · [liquid.h:5192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5192) · [LMX adapter: audio.lm2:24235](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24235)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f4078595de5d3916).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5192 (liquid_dsp: resamp_rrrf_get_scale)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5192) · [LMX adapter: audio.lm2:24235](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24235)

- [`audio\dsp\resamp_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L30813)

  Print resamp object internals to stdout

  **Call shape [`resamp_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L30813):**

  ```lm2
  audio\dsp\liquid_dsp\resamp_rrrf_print(input__q)
  ```

  **C implementation:** [resamp.fixed.proto.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=en#line-169)

  Source: [liquid.h:5109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5109) · [LMX adapter: audio.lm2:30799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30799) · [liquid.h:5192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5192) · [LMX adapter: audio.lm2:30799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30799)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_57dd1946a51f8d35).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5192 (liquid_dsp: resamp_rrrf_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5192) · [LMX adapter: audio.lm2:30799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30799)

- [`audio\dsp\resamp_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L30820)

  Reset resamp object internals

  **Call shape [`resamp_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L30820):**

  ```lm2
  audio\dsp\liquid_dsp\resamp_rrrf_reset(input__q)
  ```

  **C implementation:** [resamp.fixed.proto.c:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=en#line-177)

  Source: [liquid.h:5112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5112) · [LMX adapter: audio.lm2:30799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30799) · [liquid.h:5192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5192) · [LMX adapter: audio.lm2:30799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30799)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d57ddb1b95085aa8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5192 (liquid_dsp: resamp_rrrf_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5192) · [LMX adapter: audio.lm2:30799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30799)

- [`audio\dsp\resamp_rrrf_set_rate`](../../docs/core_catalog/bindings/audio.lm2#L24188)

  Set rate of arbitrary resampler

  **Call shape [`resamp_rrrf_set_rate`](../../docs/core_catalog/bindings/audio.lm2#L24188):**

  ```lm2
  audio\dsp\liquid_dsp\resamp_rrrf_set_rate(input__q input__rate)
  ```

  **C implementation:** [resamp.fixed.proto.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=en#line-195)

  Source: [liquid.h:5130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5130) · [LMX adapter: audio.lm2:24180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24180) · [liquid.h:5192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5192) · [LMX adapter: audio.lm2:24180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24180)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4b4212de6300ac2d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5192 (liquid_dsp: resamp_rrrf_set_rate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5192) · [LMX adapter: audio.lm2:24180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24180)

- [`audio\dsp\resamp_rrrf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L24200)

  Set output scaling for resampler

  **Call shape [`resamp_rrrf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L24200):**

  ```lm2
  audio\dsp\liquid_dsp\resamp_rrrf_set_scale(input__q input__scale)
  ```

  Source: [liquid.h:5118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5118) · [LMX adapter: audio.lm2:24192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24192) · [liquid.h:5192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5192) · [LMX adapter: audio.lm2:24192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24192)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4b9cc68419a514f8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5192 (liquid_dsp: resamp_rrrf_set_scale)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5192) · [LMX adapter: audio.lm2:24192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24192)

- [`audio\dsp\resamp_rrrf_set_timing_phase`](../../docs/core_catalog/bindings/audio.lm2#L24212)

  Set resampling timing phase

  **Call shape [`resamp_rrrf_set_timing_phase`](../../docs/core_catalog/bindings/audio.lm2#L24212):**

  ```lm2
  audio\dsp\liquid_dsp\resamp_rrrf_set_timing_phase(input__q input__tau)
  ```

  **C implementation:** [resamp.fixed.proto.c:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=en#line-235)

  Source: [liquid.h:5145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5145) · [LMX adapter: audio.lm2:24204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24204) · [liquid.h:5192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5192) · [LMX adapter: audio.lm2:24204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24204)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c279993f615c7f0c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5192 (liquid_dsp: resamp_rrrf_set_timing_phase)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5192) · [LMX adapter: audio.lm2:24204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24204)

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

- [`audio\dsp\rresamp_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L30855)

  Copy object including all internal objects and state

  **Call shape [`rresamp_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L30855):**

  ```lm2
  audio\dsp\liquid_dsp\rresamp_cccf_copy(input__q)
  ```

  **C implementation:** [rresamp.proto.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-190)

  Source: [liquid.h:4961](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4961) · [LMX adapter: audio.lm2:30848](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30848) · [liquid.h:5061](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5061) · [LMX adapter: audio.lm2:30848](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30848)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1b0ef4915d4a719b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5061 (liquid_dsp: rresamp_cccf_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5061) · [LMX adapter: audio.lm2:30848](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30848)

- [`audio\dsp\rresamp_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L27831)

  Create rational-rate resampler object from external coefficients to resample at an exact rate \(P/Q\) = interp/decim. Note that to preserve the input filter coefficients, the greatest common divisor (gcd) is not removed internally from interp and decim when this method is called.

  **Call shape [`rresamp_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L27831):**

  ```lm2
  audio\dsp\liquid_dsp\rresamp_cccf_create(input__interp input__decim input__m input__h)
  ```

  **C implementation:** [rresamp.proto.c:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-50)

  Source: [liquid.h:4894](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4894) · [LMX adapter: audio.lm2:27819](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27819) · [liquid.h:5061](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5061) · [LMX adapter: audio.lm2:27819](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27819)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_99db3d72da60c3f6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5061 (liquid_dsp: rresamp_cccf_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5061) · [LMX adapter: audio.lm2:27819](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27819)

- [`audio\dsp\rresamp_cccf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L32775)

  Create rational resampler object with a specified resampling rate of exactly interp/decim with default parameters. This is a simplified method to provide a basic resampler with a baseline set of parameters abstracting away some of the complexities with the filterbank design. The default parameters are m = 12 (filter semi-length), bw = 0.5 (filter bandwidth), and as = 60 dB (filter stop-band attenuation)

  **Call shape [`rresamp_cccf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L32775):**

  ```lm2
  audio\dsp\liquid_dsp\rresamp_cccf_create_default(input__interp input__decim)
  ```

  **C implementation:** [rresamp.proto.c:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-177)

  Source: [liquid.h:4947](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4947) · [LMX adapter: audio.lm2:32765](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32765) · [liquid.h:5061](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5061) · [LMX adapter: audio.lm2:32765](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32765)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f3ba1caee7659e07).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5061 (liquid_dsp: rresamp_cccf_create_default)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5061) · [LMX adapter: audio.lm2:32765](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32765)

- [`audio\dsp\rresamp_cccf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L27733)

  Create rational-rate resampler object from filter prototype to resample at an exact rate \(P/Q\) = interp/decim. Note that because the filter coefficients are computed internally here, the greatest common divisor (gcd) from _interp and _decim is internally removed to improve speed. the resampler is configured as an interpolator a value of 0.5 (critically filtered) or less is recommended. When the resampler is configured as a decimator, the critical bandwidth is 0.5*_interp/_decim. When _bw < 0, the object will use the appropriate critical bandwidth (interpolation or decimation), 0 < _bw <= 0.5

  **Call shape [`rresamp_cccf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L27733):**

  ```lm2
  audio\dsp\liquid_dsp\rresamp_cccf_create_kaiser(input__interp input__decim input__m input__bw input__as)
  ```

  **C implementation:** [rresamp.proto.c:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-86)

  Source: [liquid.h:4908](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4908) · [LMX adapter: audio.lm2:27720](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27720) · [liquid.h:5061](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5061) · [LMX adapter: audio.lm2:27720](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27720)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_fa325486585037f6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5061 (liquid_dsp: rresamp_cccf_create_kaiser)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5061) · [LMX adapter: audio.lm2:27720](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27720)

- [`audio\dsp\rresamp_cccf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L17605)

  Create rational-rate resampler object from filter prototype to resample at an exact rate \(P/Q\) = interp/decim. Note that because the filter coefficients are computed internally here, the greatest common divisor (gcd) from _interp and _decim is internally removed to improve speed.

  **Call shape [`rresamp_cccf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L17605):**

  ```lm2
  audio\dsp\liquid_dsp\rresamp_cccf_create_prototype(input__type input__interp input__decim input__m input__beta)
  ```

  **C implementation:** [rresamp.proto.c:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-135)

  Source: [liquid.h:4931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4931) · [LMX adapter: audio.lm2:17591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17591) · [liquid.h:5061](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5061) · [LMX adapter: audio.lm2:17591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17591)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_90b4a7599fe071bf).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5061 (liquid_dsp: rresamp_cccf_create_prototype)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5061) · [LMX adapter: audio.lm2:17591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17591)

- [`audio\dsp\rresamp_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L30877)

  Destroy resampler object, freeing all internal memory

  **Call shape [`rresamp_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L30877):**

  ```lm2
  audio\dsp\liquid_dsp\rresamp_cccf_destroy(input__q)
  ```

  **C implementation:** [rresamp.proto.c:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-206)

  Source: [liquid.h:4964](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4964) · [LMX adapter: audio.lm2:30870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30870) · [liquid.h:5061](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5061) · [LMX adapter: audio.lm2:30870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30870)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_49d501fe74413008).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5061 (liquid_dsp: rresamp_cccf_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5061) · [LMX adapter: audio.lm2:30870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30870)

- [`audio\dsp\rresamp_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L24333)

  Execute rational-rate resampler on a block of input samples and store the resulting samples in the output array. Note that the size of the input and output buffers correspond to the values of the interpolation and decimation rates (\(P\) and \(Q\), respectively) passed when the object was created, even if they share a common divisor. Internally the rational resampler reduces \(P\) and \(Q\) by their greatest common denominator to reduce processing; however sometimes it is convenient to create the object based on expected output/input block sizes.

  **Call shape [`rresamp_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L24333):**

  ```lm2
  audio\dsp\liquid_dsp\rresamp_cccf_execute(input__q input__x input__y)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Execute rational-rate resampler on a block of input samples and store the resulting samples in the output array. Note that the size of the input and output buffers correspond to the values of the interpolation and decimation rates (\(P\) and \(Q\), respectively) passed when the object was created, even if they share a common divisor. Internally the rational resampler reduces \(P\) and \(Q\) by their greatest common denominator to reduce processing; however sometimes it is convenient to create the object based on expected output/input block sizes.

  This expectation is preserved. So if an object is created with an interpolation rate \(P=80\) and a decimation rate \(Q=72\), the object will internally set \(P=10\) and \(Q=9\) (with a g.c.d of 8); however when "execute" is called the resampler will still expect an input buffer of 72 and an output buffer of 80.

  </details>

  **C implementation:** [rresamp.proto.c:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-307)

  Source: [liquid.h:5019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5019) · [LMX adapter: audio.lm2:24321](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24321) · [liquid.h:5061](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5061) · [LMX adapter: audio.lm2:24321](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24321)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b2dcd80890ea562b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5061 (liquid_dsp: rresamp_cccf_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5061) · [LMX adapter: audio.lm2:24321](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24321)

- [`audio\dsp\rresamp_cccf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L24350)

  Execute on a block of samples

  **Call shape [`rresamp_cccf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L24350):**

  ```lm2
  audio\dsp\liquid_dsp\rresamp_cccf_execute_block(input__q input__x input__n input__y)
  ```

  **C implementation:** [rresamp.proto.c:329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-329)

  Source: [liquid.h:5041](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5041) · [LMX adapter: audio.lm2:24338](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24338) · [liquid.h:5061](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5061) · [LMX adapter: audio.lm2:24338](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24338)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d8a537a3bed55453).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5061 (liquid_dsp: rresamp_cccf_execute_block)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5061) · [LMX adapter: audio.lm2:24338](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24338)

- [`audio\dsp\rresamp_cccf_get_P`](../../docs/core_catalog/bindings/audio.lm2#L30902)

  Get original interpolation factor when object was created, before removing greatest common divisor

  **Call shape [`rresamp_cccf_get_P`](../../docs/core_catalog/bindings/audio.lm2#L30902):**

  ```lm2
  audio\dsp\liquid_dsp\rresamp_cccf_get_P(input__q)
  ```

  **C implementation:** [rresamp.proto.c:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-268)

  Source: [liquid.h:4988](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4988) · [LMX adapter: audio.lm2:30895](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30895) · [liquid.h:5061](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5061) · [LMX adapter: audio.lm2:30895](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30895)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e5df59ead0d9acdd).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5061 (liquid_dsp: rresamp_cccf_get_P)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5061) · [LMX adapter: audio.lm2:30895](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30895)

- [`audio\dsp\rresamp_cccf_get_Q`](../../docs/core_catalog/bindings/audio.lm2#L30909)

  Get original decimation factor \(Q\) when object was created before removing greatest common divisor

  **Call shape [`rresamp_cccf_get_Q`](../../docs/core_catalog/bindings/audio.lm2#L30909):**

  ```lm2
  audio\dsp\liquid_dsp\rresamp_cccf_get_Q(input__q)
  ```

  **C implementation:** [rresamp.proto.c:280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-280)

  Source: [liquid.h:4996](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4996) · [LMX adapter: audio.lm2:30895](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30895) · [liquid.h:5061](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5061) · [LMX adapter: audio.lm2:30895](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30895)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d8553f2a50de95ae).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5061 (liquid_dsp: rresamp_cccf_get_Q)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5061) · [LMX adapter: audio.lm2:30895](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30895)

- [`audio\dsp\rresamp_cccf_get_block_len`](../../docs/core_catalog/bindings/audio.lm2#L30917)

  Get block length (e.g. greatest common divisor) between original interpolation rate \(P\) and decimation rate \(Q\) values

  **Call shape [`rresamp_cccf_get_block_len`](../../docs/core_catalog/bindings/audio.lm2#L30917):**

  ```lm2
  audio\dsp\liquid_dsp\rresamp_cccf_get_block_len(input__q)
  ```

  **C implementation:** [rresamp.proto.c:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-256)

  Source: [liquid.h:5004](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5004) · [LMX adapter: audio.lm2:30895](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30895) · [liquid.h:5061](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5061) · [LMX adapter: audio.lm2:30895](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30895)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_424dcf73dadb035d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5061 (liquid_dsp: rresamp_cccf_get_block_len)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5061) · [LMX adapter: audio.lm2:30895](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30895)

- [`audio\dsp\rresamp_cccf_get_decim`](../../docs/core_catalog/bindings/audio.lm2#L30924)

  Get internal decimation factor of resampler, \(Q\), after removing greatest common divisor

  **Call shape [`rresamp_cccf_get_decim`](../../docs/core_catalog/bindings/audio.lm2#L30924):**

  ```lm2
  audio\dsp\liquid_dsp\rresamp_cccf_get_decim(input__q)
  ```

  **C implementation:** [rresamp.proto.c:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-286)

  Source: [liquid.h:5000](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5000) · [LMX adapter: audio.lm2:30895](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30895) · [liquid.h:5061](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5061) · [LMX adapter: audio.lm2:30895](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30895)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3dc45252da98728f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5061 (liquid_dsp: rresamp_cccf_get_decim)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5061) · [LMX adapter: audio.lm2:30895](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30895)

- [`audio\dsp\rresamp_cccf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L30931)

  Get resampler delay (filter semi-length \(m\))

  **Call shape [`rresamp_cccf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L30931):**

  ```lm2
  audio\dsp\liquid_dsp\rresamp_cccf_get_delay(input__q)
  ```

  **C implementation:** [rresamp.proto.c:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-250)

  Source: [liquid.h:4985](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4985) · [LMX adapter: audio.lm2:30895](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30895) · [liquid.h:5061](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5061) · [LMX adapter: audio.lm2:30895](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30895)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2fd5b344ef20bd08).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5061 (liquid_dsp: rresamp_cccf_get_delay)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5061) · [LMX adapter: audio.lm2:30895](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30895)

- [`audio\dsp\rresamp_cccf_get_interp`](../../docs/core_catalog/bindings/audio.lm2#L30938)

  Get internal interpolation factor of resampler, \(P\), after removing greatest common divisor

  **Call shape [`rresamp_cccf_get_interp`](../../docs/core_catalog/bindings/audio.lm2#L30938):**

  ```lm2
  audio\dsp\liquid_dsp\rresamp_cccf_get_interp(input__q)
  ```

  **C implementation:** [rresamp.proto.c:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-274)

  Source: [liquid.h:4992](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4992) · [LMX adapter: audio.lm2:30895](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30895) · [liquid.h:5061](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5061) · [LMX adapter: audio.lm2:30895](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30895)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_03871d04a9be81ed).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5061 (liquid_dsp: rresamp_cccf_get_interp)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5061) · [LMX adapter: audio.lm2:30895](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30895)

- [`audio\dsp\rresamp_cccf_get_rate`](../../docs/core_catalog/bindings/audio.lm2#L30866)

  Get rate of resampler, \(r = P/Q\) = interp/decim

  **Call shape [`rresamp_cccf_get_rate`](../../docs/core_catalog/bindings/audio.lm2#L30866):**

  ```lm2
  audio\dsp\liquid_dsp\rresamp_cccf_get_rate(input__q)
  ```

  <a id="worked-capi_e444deeb6fa5f4a7"></a>
  **LMX example · `rresamp_cccf_get_rate`**

  Measure how far the result of `rresamp_cccf_get_rate` lies from `reference`.

  ```lm2
  float:
      observed := audio\dsp\liquid_dsp\rresamp_cccf_get_rate(_q)
      difference := observed - reference
  ```

  The sign gives the direction. For 2.5 and 2 the difference is 0.5.

  **C implementation:** [rresamp.proto.c:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-262)

  Source: [liquid.h:5008](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5008) · [LMX adapter: audio.lm2:30859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30859) · [liquid.h:5061](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5061) · [LMX adapter: audio.lm2:30859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30859)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e444deeb6fa5f4a7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5061 (liquid_dsp: rresamp_cccf_get_rate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5061) · [LMX adapter: audio.lm2:30859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30859)

- [`audio\dsp\rresamp_cccf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L24316)

  Get output scaling for filter

  **Call shape [`rresamp_cccf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L24316):**

  ```lm2
  audio\dsp\liquid_dsp\rresamp_cccf_get_scale(input__q input__scale)
  ```

  **C implementation:** [rresamp.proto.c:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-243)

  Source: [liquid.h:4979](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4979) · [LMX adapter: audio.lm2:24308](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24308) · [liquid.h:5061](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5061) · [LMX adapter: audio.lm2:24308](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24308)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4f95f210b79c8ead).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5061 (liquid_dsp: rresamp_cccf_get_scale)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5061) · [LMX adapter: audio.lm2:24308](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24308)

- [`audio\dsp\rresamp_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L30884)

  Print resampler object internals to stdout

  **Call shape [`rresamp_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L30884):**

  ```lm2
  audio\dsp\liquid_dsp\rresamp_cccf_print(input__q)
  ```

  **C implementation:** [rresamp.proto.c:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-217)

  Source: [liquid.h:4967](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4967) · [LMX adapter: audio.lm2:30870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30870) · [liquid.h:5061](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5061) · [LMX adapter: audio.lm2:30870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30870)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c5bd053029834794).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5061 (liquid_dsp: rresamp_cccf_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5061) · [LMX adapter: audio.lm2:30870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30870)

- [`audio\dsp\rresamp_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L30891)

  Reset resampler object internals

  **Call shape [`rresamp_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L30891):**

  ```lm2
  audio\dsp\liquid_dsp\rresamp_cccf_reset(input__q)
  ```

  **C implementation:** [rresamp.proto.c:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-225)

  Source: [liquid.h:4970](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4970) · [LMX adapter: audio.lm2:30870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30870) · [liquid.h:5061](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5061) · [LMX adapter: audio.lm2:30870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30870)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6daac952aa266035).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5061 (liquid_dsp: rresamp_cccf_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5061) · [LMX adapter: audio.lm2:30870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30870)

- [`audio\dsp\rresamp_cccf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L24290)

  Set output scaling for filter, default: \( 2 w \sqrt{P/Q} \)

  **Call shape [`rresamp_cccf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L24290):**

  ```lm2
  audio\dsp\liquid_dsp\rresamp_cccf_set_scale(input__q input__scale)
  ```

  **C implementation:** [rresamp.proto.c:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-234)

  Source: [liquid.h:4973](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4973) · [LMX adapter: audio.lm2:24282](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24282) · [liquid.h:5061](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5061) · [LMX adapter: audio.lm2:24282](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24282)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_16cbfa80912b7b95).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5061 (liquid_dsp: rresamp_cccf_set_scale)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5061) · [LMX adapter: audio.lm2:24282](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24282)

- [`audio\dsp\rresamp_cccf_write`](../../docs/core_catalog/bindings/audio.lm2#L24304)

  Write \(Q\) input samples (after removing greatest common divisor) into buffer, but do not compute output. This effectively updates the internal state of the resampler.

  **Call shape [`rresamp_cccf_write`](../../docs/core_catalog/bindings/audio.lm2#L24304):**

  ```lm2
  audio\dsp\liquid_dsp\rresamp_cccf_write(input__q input__buf)
  ```

  **C implementation:** [rresamp.proto.c:296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-296)

  Source: [liquid.h:5011](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5011) · [LMX adapter: audio.lm2:24295](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24295) · [liquid.h:5061](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5061) · [LMX adapter: audio.lm2:24295](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24295)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6f30ee2583c99193).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5061 (liquid_dsp: rresamp_cccf_write)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5061) · [LMX adapter: audio.lm2:24295](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24295)

- [`audio\dsp\rresamp_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L30962)

  Copy object including all internal objects and state

  **Call shape [`rresamp_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L30962):**

  ```lm2
  audio\dsp\liquid_dsp\rresamp_crcf_copy(input__q)
  ```

  **C implementation:** [rresamp.proto.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-190)

  Source: [liquid.h:4961](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4961) · [LMX adapter: audio.lm2:30955](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30955) · [liquid.h:5056](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5056) · [LMX adapter: audio.lm2:30955](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30955)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2cd8520efdec585e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5056 (liquid_dsp: rresamp_crcf_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5056) · [LMX adapter: audio.lm2:30955](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30955)

- [`audio\dsp\rresamp_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L27798)

  Create rational-rate resampler object from external coefficients to resample at an exact rate \(P/Q\) = interp/decim. Note that to preserve the input filter coefficients, the greatest common divisor (gcd) is not removed internally from interp and decim when this method is called.

  **Call shape [`rresamp_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L27798):**

  ```lm2
  audio\dsp\liquid_dsp\rresamp_crcf_create(input__interp input__decim input__m input__h)
  ```

  **C implementation:** [rresamp.proto.c:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-50)

  Source: [liquid.h:4894](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4894) · [LMX adapter: audio.lm2:27786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27786) · [liquid.h:5056](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5056) · [LMX adapter: audio.lm2:27786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27786)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2b40abe2fb118dc3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5056 (liquid_dsp: rresamp_crcf_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5056) · [LMX adapter: audio.lm2:27786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27786)

- [`audio\dsp\rresamp_crcf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L32789)

  Create rational resampler object with a specified resampling rate of exactly interp/decim with default parameters. This is a simplified method to provide a basic resampler with a baseline set of parameters abstracting away some of the complexities with the filterbank design. The default parameters are m = 12 (filter semi-length), bw = 0.5 (filter bandwidth), and as = 60 dB (filter stop-band attenuation)

  **Call shape [`rresamp_crcf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L32789):**

  ```lm2
  audio\dsp\liquid_dsp\rresamp_crcf_create_default(input__interp input__decim)
  ```

  **C implementation:** [rresamp.proto.c:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-177)

  Source: [liquid.h:4947](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4947) · [LMX adapter: audio.lm2:32779](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32779) · [liquid.h:5056](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5056) · [LMX adapter: audio.lm2:32779](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32779)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1ddfa74e1248befc).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5056 (liquid_dsp: rresamp_crcf_create_default)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5056) · [LMX adapter: audio.lm2:32779](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32779)

- [`audio\dsp\rresamp_crcf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L27750)

  Create rational-rate resampler object from filter prototype to resample at an exact rate \(P/Q\) = interp/decim. Note that because the filter coefficients are computed internally here, the greatest common divisor (gcd) from _interp and _decim is internally removed to improve speed. the resampler is configured as an interpolator a value of 0.5 (critically filtered) or less is recommended. When the resampler is configured as a decimator, the critical bandwidth is 0.5*_interp/_decim. When _bw < 0, the object will use the appropriate critical bandwidth (interpolation or decimation), 0 < _bw <= 0.5

  **Call shape [`rresamp_crcf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L27750):**

  ```lm2
  audio\dsp\liquid_dsp\rresamp_crcf_create_kaiser(input__interp input__decim input__m input__bw input__as)
  ```

  **C implementation:** [rresamp.proto.c:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-86)

  Source: [liquid.h:4908](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4908) · [LMX adapter: audio.lm2:27737](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27737) · [liquid.h:5056](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5056) · [LMX adapter: audio.lm2:27737](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27737)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2844b6f54dab6965).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5056 (liquid_dsp: rresamp_crcf_create_kaiser)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5056) · [LMX adapter: audio.lm2:27737](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27737)

- [`audio\dsp\rresamp_crcf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L17623)

  Create rational-rate resampler object from filter prototype to resample at an exact rate \(P/Q\) = interp/decim. Note that because the filter coefficients are computed internally here, the greatest common divisor (gcd) from _interp and _decim is internally removed to improve speed.

  **Call shape [`rresamp_crcf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L17623):**

  ```lm2
  audio\dsp\liquid_dsp\rresamp_crcf_create_prototype(input__type input__interp input__decim input__m input__beta)
  ```

  **C implementation:** [rresamp.proto.c:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-135)

  Source: [liquid.h:4931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4931) · [LMX adapter: audio.lm2:17609](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17609) · [liquid.h:5056](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5056) · [LMX adapter: audio.lm2:17609](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17609)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5631912ddda7f604).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5056 (liquid_dsp: rresamp_crcf_create_prototype)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5056) · [LMX adapter: audio.lm2:17609](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17609)

- [`audio\dsp\rresamp_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L30984)

  Destroy resampler object, freeing all internal memory

  **Call shape [`rresamp_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L30984):**

  ```lm2
  audio\dsp\liquid_dsp\rresamp_crcf_destroy(input__q)
  ```

  **C implementation:** [rresamp.proto.c:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-206)

  Source: [liquid.h:4964](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4964) · [LMX adapter: audio.lm2:30977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30977) · [liquid.h:5056](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5056) · [LMX adapter: audio.lm2:30977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30977)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_45e784357f67f5ae).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5056 (liquid_dsp: rresamp_crcf_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5056) · [LMX adapter: audio.lm2:30977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30977)

- [`audio\dsp\rresamp_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L24407)

  Execute rational-rate resampler on a block of input samples and store the resulting samples in the output array. Note that the size of the input and output buffers correspond to the values of the interpolation and decimation rates (\(P\) and \(Q\), respectively) passed when the object was created, even if they share a common divisor. Internally the rational resampler reduces \(P\) and \(Q\) by their greatest common denominator to reduce processing; however sometimes it is convenient to create the object based on expected output/input block sizes.

  **Call shape [`rresamp_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L24407):**

  ```lm2
  audio\dsp\liquid_dsp\rresamp_crcf_execute(input__q input__x input__y)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Execute rational-rate resampler on a block of input samples and store the resulting samples in the output array. Note that the size of the input and output buffers correspond to the values of the interpolation and decimation rates (\(P\) and \(Q\), respectively) passed when the object was created, even if they share a common divisor. Internally the rational resampler reduces \(P\) and \(Q\) by their greatest common denominator to reduce processing; however sometimes it is convenient to create the object based on expected output/input block sizes.

  This expectation is preserved. So if an object is created with an interpolation rate \(P=80\) and a decimation rate \(Q=72\), the object will internally set \(P=10\) and \(Q=9\) (with a g.c.d of 8); however when "execute" is called the resampler will still expect an input buffer of 72 and an output buffer of 80.

  </details>

  **C implementation:** [rresamp.proto.c:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-307)

  Source: [liquid.h:5019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5019) · [LMX adapter: audio.lm2:24395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24395) · [liquid.h:5056](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5056) · [LMX adapter: audio.lm2:24395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24395)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ec2662f8f121addc).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5056 (liquid_dsp: rresamp_crcf_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5056) · [LMX adapter: audio.lm2:24395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24395)

- [`audio\dsp\rresamp_crcf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L24424)

  Execute on a block of samples

  **Call shape [`rresamp_crcf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L24424):**

  ```lm2
  audio\dsp\liquid_dsp\rresamp_crcf_execute_block(input__q input__x input__n input__y)
  ```

  **C implementation:** [rresamp.proto.c:329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-329)

  Source: [liquid.h:5041](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5041) · [LMX adapter: audio.lm2:24412](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24412) · [liquid.h:5056](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5056) · [LMX adapter: audio.lm2:24412](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24412)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b49dca1afcefb3fd).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5056 (liquid_dsp: rresamp_crcf_execute_block)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5056) · [LMX adapter: audio.lm2:24412](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24412)

- [`audio\dsp\rresamp_crcf_get_P`](../../docs/core_catalog/bindings/audio.lm2#L31009)

  Get original interpolation factor when object was created, before removing greatest common divisor

  **Call shape [`rresamp_crcf_get_P`](../../docs/core_catalog/bindings/audio.lm2#L31009):**

  ```lm2
  audio\dsp\liquid_dsp\rresamp_crcf_get_P(input__q)
  ```

  **C implementation:** [rresamp.proto.c:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-268)

  Source: [liquid.h:4988](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4988) · [LMX adapter: audio.lm2:31002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31002) · [liquid.h:5056](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5056) · [LMX adapter: audio.lm2:31002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31002)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9c7d48f559558089).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5056 (liquid_dsp: rresamp_crcf_get_P)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5056) · [LMX adapter: audio.lm2:31002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31002)

- [`audio\dsp\rresamp_crcf_get_Q`](../../docs/core_catalog/bindings/audio.lm2#L31016)

  Get original decimation factor \(Q\) when object was created before removing greatest common divisor

  **Call shape [`rresamp_crcf_get_Q`](../../docs/core_catalog/bindings/audio.lm2#L31016):**

  ```lm2
  audio\dsp\liquid_dsp\rresamp_crcf_get_Q(input__q)
  ```

  **C implementation:** [rresamp.proto.c:280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-280)

  Source: [liquid.h:4996](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4996) · [LMX adapter: audio.lm2:31002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31002) · [liquid.h:5056](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5056) · [LMX adapter: audio.lm2:31002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31002)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1a3d051f08f9dfa3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5056 (liquid_dsp: rresamp_crcf_get_Q)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5056) · [LMX adapter: audio.lm2:31002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31002)

- [`audio\dsp\rresamp_crcf_get_block_len`](../../docs/core_catalog/bindings/audio.lm2#L31024)

  Get block length (e.g. greatest common divisor) between original interpolation rate \(P\) and decimation rate \(Q\) values

  **Call shape [`rresamp_crcf_get_block_len`](../../docs/core_catalog/bindings/audio.lm2#L31024):**

  ```lm2
  audio\dsp\liquid_dsp\rresamp_crcf_get_block_len(input__q)
  ```

  **C implementation:** [rresamp.proto.c:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-256)

  Source: [liquid.h:5004](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5004) · [LMX adapter: audio.lm2:31002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31002) · [liquid.h:5056](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5056) · [LMX adapter: audio.lm2:31002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31002)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0ba3eee49c07751d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5056 (liquid_dsp: rresamp_crcf_get_block_len)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5056) · [LMX adapter: audio.lm2:31002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31002)

- [`audio\dsp\rresamp_crcf_get_decim`](../../docs/core_catalog/bindings/audio.lm2#L31031)

  Get internal decimation factor of resampler, \(Q\), after removing greatest common divisor

  **Call shape [`rresamp_crcf_get_decim`](../../docs/core_catalog/bindings/audio.lm2#L31031):**

  ```lm2
  audio\dsp\liquid_dsp\rresamp_crcf_get_decim(input__q)
  ```

  **C implementation:** [rresamp.proto.c:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-286)

  Source: [liquid.h:5000](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5000) · [LMX adapter: audio.lm2:31002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31002) · [liquid.h:5056](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5056) · [LMX adapter: audio.lm2:31002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31002)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c8b860460062a3c5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5056 (liquid_dsp: rresamp_crcf_get_decim)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5056) · [LMX adapter: audio.lm2:31002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31002)

- [`audio\dsp\rresamp_crcf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L31038)

  Get resampler delay (filter semi-length \(m\))

  **Call shape [`rresamp_crcf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L31038):**

  ```lm2
  audio\dsp\liquid_dsp\rresamp_crcf_get_delay(input__q)
  ```

  **C implementation:** [rresamp.proto.c:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-250)

  Source: [liquid.h:4985](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4985) · [LMX adapter: audio.lm2:31002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31002) · [liquid.h:5056](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5056) · [LMX adapter: audio.lm2:31002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31002)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_fbdd41ab50e2ee6e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5056 (liquid_dsp: rresamp_crcf_get_delay)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5056) · [LMX adapter: audio.lm2:31002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31002)

- [`audio\dsp\rresamp_crcf_get_interp`](../../docs/core_catalog/bindings/audio.lm2#L31045)

  Get internal interpolation factor of resampler, \(P\), after removing greatest common divisor

  **Call shape [`rresamp_crcf_get_interp`](../../docs/core_catalog/bindings/audio.lm2#L31045):**

  ```lm2
  audio\dsp\liquid_dsp\rresamp_crcf_get_interp(input__q)
  ```

  **C implementation:** [rresamp.proto.c:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-274)

  Source: [liquid.h:4992](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4992) · [LMX adapter: audio.lm2:31002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31002) · [liquid.h:5056](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5056) · [LMX adapter: audio.lm2:31002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31002)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b1558c41981983e9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5056 (liquid_dsp: rresamp_crcf_get_interp)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5056) · [LMX adapter: audio.lm2:31002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31002)

- [`audio\dsp\rresamp_crcf_get_rate`](../../docs/core_catalog/bindings/audio.lm2#L30973)

  Get rate of resampler, \(r = P/Q\) = interp/decim

  **Call shape [`rresamp_crcf_get_rate`](../../docs/core_catalog/bindings/audio.lm2#L30973):**

  ```lm2
  audio\dsp\liquid_dsp\rresamp_crcf_get_rate(input__q)
  ```

  **C implementation:** [rresamp.proto.c:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-262)

  Source: [liquid.h:5008](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5008) · [LMX adapter: audio.lm2:30966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30966) · [liquid.h:5056](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5056) · [LMX adapter: audio.lm2:30966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30966)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2718894cb2e7d58e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5056 (liquid_dsp: rresamp_crcf_get_rate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5056) · [LMX adapter: audio.lm2:30966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30966)

- [`audio\dsp\rresamp_crcf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L24376)

  Get output scaling for filter

  **Call shape [`rresamp_crcf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L24376):**

  ```lm2
  audio\dsp\liquid_dsp\rresamp_crcf_get_scale(input__q input__scale)
  ```

  **C implementation:** [rresamp.proto.c:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-243)

  Source: [liquid.h:4979](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4979) · [LMX adapter: audio.lm2:24368](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24368) · [liquid.h:5056](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5056) · [LMX adapter: audio.lm2:24368](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24368)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_42495804164d3e5c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5056 (liquid_dsp: rresamp_crcf_get_scale)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5056) · [LMX adapter: audio.lm2:24368](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24368)

- [`audio\dsp\rresamp_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L30991)

  Print resampler object internals to stdout

  **Call shape [`rresamp_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L30991):**

  ```lm2
  audio\dsp\liquid_dsp\rresamp_crcf_print(input__q)
  ```

  **C implementation:** [rresamp.proto.c:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-217)

  Source: [liquid.h:4967](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4967) · [LMX adapter: audio.lm2:30977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30977) · [liquid.h:5056](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5056) · [LMX adapter: audio.lm2:30977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30977)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6114fe9a65f4c3d0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5056 (liquid_dsp: rresamp_crcf_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5056) · [LMX adapter: audio.lm2:30977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30977)

- [`audio\dsp\rresamp_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L30998)

  Reset resampler object internals

  **Call shape [`rresamp_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L30998):**

  ```lm2
  audio\dsp\liquid_dsp\rresamp_crcf_reset(input__q)
  ```

  **C implementation:** [rresamp.proto.c:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-225)

  Source: [liquid.h:4970](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4970) · [LMX adapter: audio.lm2:30977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30977) · [liquid.h:5056](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5056) · [LMX adapter: audio.lm2:30977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30977)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b4db84657fc13b6b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5056 (liquid_dsp: rresamp_crcf_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5056) · [LMX adapter: audio.lm2:30977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30977)

- [`audio\dsp\rresamp_crcf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L24363)

  Set output scaling for filter, default: \( 2 w \sqrt{P/Q} \)

  **Call shape [`rresamp_crcf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L24363):**

  ```lm2
  audio\dsp\liquid_dsp\rresamp_crcf_set_scale(input__q input__scale)
  ```

  **C implementation:** [rresamp.proto.c:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-234)

  Source: [liquid.h:4973](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4973) · [LMX adapter: audio.lm2:24355](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24355) · [liquid.h:5056](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5056) · [LMX adapter: audio.lm2:24355](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24355)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_15b8a0bdc6287d9a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5056 (liquid_dsp: rresamp_crcf_set_scale)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5056) · [LMX adapter: audio.lm2:24355](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24355)

- [`audio\dsp\rresamp_crcf_write`](../../docs/core_catalog/bindings/audio.lm2#L24390)

  Write \(Q\) input samples (after removing greatest common divisor) into buffer, but do not compute output. This effectively updates the internal state of the resampler.

  **Call shape [`rresamp_crcf_write`](../../docs/core_catalog/bindings/audio.lm2#L24390):**

  ```lm2
  audio\dsp\liquid_dsp\rresamp_crcf_write(input__q input__buf)
  ```

  **C implementation:** [rresamp.proto.c:296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-296)

  Source: [liquid.h:5011](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5011) · [LMX adapter: audio.lm2:24381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24381) · [liquid.h:5056](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5056) · [LMX adapter: audio.lm2:24381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24381)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_fbee1878a83cc17c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5056 (liquid_dsp: rresamp_crcf_write)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5056) · [LMX adapter: audio.lm2:24381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24381)

- [`audio\dsp\rresamp_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L31069)

  Copy object including all internal objects and state

  **Call shape [`rresamp_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L31069):**

  ```lm2
  audio\dsp\liquid_dsp\rresamp_rrrf_copy(input__q)
  ```

  **C implementation:** [rresamp.proto.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-190)

  Source: [liquid.h:4961](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4961) · [LMX adapter: audio.lm2:31062](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31062) · [liquid.h:5051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5051) · [LMX adapter: audio.lm2:31062](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31062)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9d444744228ba1b9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5051 (liquid_dsp: rresamp_rrrf_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5051) · [LMX adapter: audio.lm2:31062](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31062)

- [`audio\dsp\rresamp_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L27814)

  Create rational-rate resampler object from external coefficients to resample at an exact rate \(P/Q\) = interp/decim. Note that to preserve the input filter coefficients, the greatest common divisor (gcd) is not removed internally from interp and decim when this method is called.

  **Call shape [`rresamp_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L27814):**

  ```lm2
  audio\dsp\liquid_dsp\rresamp_rrrf_create(input__interp input__decim input__m input__h)
  ```

  **C implementation:** [rresamp.proto.c:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-50)

  Source: [liquid.h:4894](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4894) · [LMX adapter: audio.lm2:27802](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27802) · [liquid.h:5051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5051) · [LMX adapter: audio.lm2:27802](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27802)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_75ff3a875062fbad).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5051 (liquid_dsp: rresamp_rrrf_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5051) · [LMX adapter: audio.lm2:27802](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27802)

- [`audio\dsp\rresamp_rrrf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L32803)

  Create rational resampler object with a specified resampling rate of exactly interp/decim with default parameters. This is a simplified method to provide a basic resampler with a baseline set of parameters abstracting away some of the complexities with the filterbank design. The default parameters are m = 12 (filter semi-length), bw = 0.5 (filter bandwidth), and as = 60 dB (filter stop-band attenuation)

  **Call shape [`rresamp_rrrf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L32803):**

  ```lm2
  audio\dsp\liquid_dsp\rresamp_rrrf_create_default(input__interp input__decim)
  ```

  **C implementation:** [rresamp.proto.c:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-177)

  Source: [liquid.h:4947](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4947) · [LMX adapter: audio.lm2:32793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32793) · [liquid.h:5051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5051) · [LMX adapter: audio.lm2:32793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32793)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_401e1e0a21367f33).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5051 (liquid_dsp: rresamp_rrrf_create_default)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5051) · [LMX adapter: audio.lm2:32793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32793)

- [`audio\dsp\rresamp_rrrf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L27767)

  Create rational-rate resampler object from filter prototype to resample at an exact rate \(P/Q\) = interp/decim. Note that because the filter coefficients are computed internally here, the greatest common divisor (gcd) from _interp and _decim is internally removed to improve speed. the resampler is configured as an interpolator a value of 0.5 (critically filtered) or less is recommended. When the resampler is configured as a decimator, the critical bandwidth is 0.5*_interp/_decim. When _bw < 0, the object will use the appropriate critical bandwidth (interpolation or decimation), 0 < _bw <= 0.5

  **Call shape [`rresamp_rrrf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L27767):**

  ```lm2
  audio\dsp\liquid_dsp\rresamp_rrrf_create_kaiser(input__interp input__decim input__m input__bw input__as)
  ```

  **C implementation:** [rresamp.proto.c:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-86)

  Source: [liquid.h:4908](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4908) · [LMX adapter: audio.lm2:27754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27754) · [liquid.h:5051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5051) · [LMX adapter: audio.lm2:27754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27754)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_79b6647595da3117).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5051 (liquid_dsp: rresamp_rrrf_create_kaiser)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5051) · [LMX adapter: audio.lm2:27754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27754)

- [`audio\dsp\rresamp_rrrf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L17641)

  Create rational-rate resampler object from filter prototype to resample at an exact rate \(P/Q\) = interp/decim. Note that because the filter coefficients are computed internally here, the greatest common divisor (gcd) from _interp and _decim is internally removed to improve speed.

  **Call shape [`rresamp_rrrf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L17641):**

  ```lm2
  audio\dsp\liquid_dsp\rresamp_rrrf_create_prototype(input__type input__interp input__decim input__m input__beta)
  ```

  **C implementation:** [rresamp.proto.c:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-135)

  Source: [liquid.h:4931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4931) · [LMX adapter: audio.lm2:17627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17627) · [liquid.h:5051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5051) · [LMX adapter: audio.lm2:17627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17627)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_dbb04469f8536402).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5051 (liquid_dsp: rresamp_rrrf_create_prototype)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5051) · [LMX adapter: audio.lm2:17627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17627)

- [`audio\dsp\rresamp_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L31091)

  Destroy resampler object, freeing all internal memory

  **Call shape [`rresamp_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L31091):**

  ```lm2
  audio\dsp\liquid_dsp\rresamp_rrrf_destroy(input__q)
  ```

  **C implementation:** [rresamp.proto.c:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-206)

  Source: [liquid.h:4964](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4964) · [LMX adapter: audio.lm2:31084](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31084) · [liquid.h:5051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5051) · [LMX adapter: audio.lm2:31084](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31084)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a49cea896d8bcbe2).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5051 (liquid_dsp: rresamp_rrrf_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5051) · [LMX adapter: audio.lm2:31084](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31084)

- [`audio\dsp\rresamp_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L24480)

  Execute rational-rate resampler on a block of input samples and store the resulting samples in the output array. Note that the size of the input and output buffers correspond to the values of the interpolation and decimation rates (\(P\) and \(Q\), respectively) passed when the object was created, even if they share a common divisor. Internally the rational resampler reduces \(P\) and \(Q\) by their greatest common denominator to reduce processing; however sometimes it is convenient to create the object based on expected output/input block sizes.

  **Call shape [`rresamp_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L24480):**

  ```lm2
  audio\dsp\liquid_dsp\rresamp_rrrf_execute(input__q input__x input__y)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Execute rational-rate resampler on a block of input samples and store the resulting samples in the output array. Note that the size of the input and output buffers correspond to the values of the interpolation and decimation rates (\(P\) and \(Q\), respectively) passed when the object was created, even if they share a common divisor. Internally the rational resampler reduces \(P\) and \(Q\) by their greatest common denominator to reduce processing; however sometimes it is convenient to create the object based on expected output/input block sizes.

  This expectation is preserved. So if an object is created with an interpolation rate \(P=80\) and a decimation rate \(Q=72\), the object will internally set \(P=10\) and \(Q=9\) (with a g.c.d of 8); however when "execute" is called the resampler will still expect an input buffer of 72 and an output buffer of 80.

  </details>

  **C implementation:** [rresamp.proto.c:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-307)

  Source: [liquid.h:5019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5019) · [LMX adapter: audio.lm2:24468](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24468) · [liquid.h:5051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5051) · [LMX adapter: audio.lm2:24468](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24468)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a02e06ef19e1e40c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5051 (liquid_dsp: rresamp_rrrf_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5051) · [LMX adapter: audio.lm2:24468](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24468)

- [`audio\dsp\rresamp_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L24497)

  Execute on a block of samples

  **Call shape [`rresamp_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L24497):**

  ```lm2
  audio\dsp\liquid_dsp\rresamp_rrrf_execute_block(input__q input__x input__n input__y)
  ```

  **C implementation:** [rresamp.proto.c:329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-329)

  Source: [liquid.h:5041](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5041) · [LMX adapter: audio.lm2:24485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24485) · [liquid.h:5051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5051) · [LMX adapter: audio.lm2:24485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24485)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_edc61766b50f3425).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5051 (liquid_dsp: rresamp_rrrf_execute_block)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5051) · [LMX adapter: audio.lm2:24485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24485)

- [`audio\dsp\rresamp_rrrf_get_P`](../../docs/core_catalog/bindings/audio.lm2#L31116)

  Get original interpolation factor when object was created, before removing greatest common divisor

  **Call shape [`rresamp_rrrf_get_P`](../../docs/core_catalog/bindings/audio.lm2#L31116):**

  ```lm2
  audio\dsp\liquid_dsp\rresamp_rrrf_get_P(input__q)
  ```

  **C implementation:** [rresamp.proto.c:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-268)

  Source: [liquid.h:4988](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4988) · [LMX adapter: audio.lm2:31109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31109) · [liquid.h:5051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5051) · [LMX adapter: audio.lm2:31109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31109)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_11edf9e53330ec5b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5051 (liquid_dsp: rresamp_rrrf_get_P)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5051) · [LMX adapter: audio.lm2:31109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31109)

- [`audio\dsp\rresamp_rrrf_get_Q`](../../docs/core_catalog/bindings/audio.lm2#L31123)

  Get original decimation factor \(Q\) when object was created before removing greatest common divisor

  **Call shape [`rresamp_rrrf_get_Q`](../../docs/core_catalog/bindings/audio.lm2#L31123):**

  ```lm2
  audio\dsp\liquid_dsp\rresamp_rrrf_get_Q(input__q)
  ```

  **C implementation:** [rresamp.proto.c:280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-280)

  Source: [liquid.h:4996](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4996) · [LMX adapter: audio.lm2:31109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31109) · [liquid.h:5051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5051) · [LMX adapter: audio.lm2:31109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31109)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_20131e3c7c5d886e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5051 (liquid_dsp: rresamp_rrrf_get_Q)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5051) · [LMX adapter: audio.lm2:31109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31109)

- [`audio\dsp\rresamp_rrrf_get_block_len`](../../docs/core_catalog/bindings/audio.lm2#L31131)

  Get block length (e.g. greatest common divisor) between original interpolation rate \(P\) and decimation rate \(Q\) values

  **Call shape [`rresamp_rrrf_get_block_len`](../../docs/core_catalog/bindings/audio.lm2#L31131):**

  ```lm2
  audio\dsp\liquid_dsp\rresamp_rrrf_get_block_len(input__q)
  ```

  **C implementation:** [rresamp.proto.c:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-256)

  Source: [liquid.h:5004](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5004) · [LMX adapter: audio.lm2:31109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31109) · [liquid.h:5051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5051) · [LMX adapter: audio.lm2:31109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31109)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_548979685d7e0b97).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5051 (liquid_dsp: rresamp_rrrf_get_block_len)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5051) · [LMX adapter: audio.lm2:31109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31109)

- [`audio\dsp\rresamp_rrrf_get_decim`](../../docs/core_catalog/bindings/audio.lm2#L31138)

  Get internal decimation factor of resampler, \(Q\), after removing greatest common divisor

  **Call shape [`rresamp_rrrf_get_decim`](../../docs/core_catalog/bindings/audio.lm2#L31138):**

  ```lm2
  audio\dsp\liquid_dsp\rresamp_rrrf_get_decim(input__q)
  ```

  **C implementation:** [rresamp.proto.c:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-286)

  Source: [liquid.h:5000](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5000) · [LMX adapter: audio.lm2:31109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31109) · [liquid.h:5051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5051) · [LMX adapter: audio.lm2:31109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31109)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b824d4fea8696001).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5051 (liquid_dsp: rresamp_rrrf_get_decim)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5051) · [LMX adapter: audio.lm2:31109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31109)

- [`audio\dsp\rresamp_rrrf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L31145)

  Get resampler delay (filter semi-length \(m\))

  **Call shape [`rresamp_rrrf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L31145):**

  ```lm2
  audio\dsp\liquid_dsp\rresamp_rrrf_get_delay(input__q)
  ```

  **C implementation:** [rresamp.proto.c:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-250)

  Source: [liquid.h:4985](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4985) · [LMX adapter: audio.lm2:31109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31109) · [liquid.h:5051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5051) · [LMX adapter: audio.lm2:31109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31109)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f607334ffabee4fb).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5051 (liquid_dsp: rresamp_rrrf_get_delay)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5051) · [LMX adapter: audio.lm2:31109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31109)

- [`audio\dsp\rresamp_rrrf_get_interp`](../../docs/core_catalog/bindings/audio.lm2#L31152)

  Get internal interpolation factor of resampler, \(P\), after removing greatest common divisor

  **Call shape [`rresamp_rrrf_get_interp`](../../docs/core_catalog/bindings/audio.lm2#L31152):**

  ```lm2
  audio\dsp\liquid_dsp\rresamp_rrrf_get_interp(input__q)
  ```

  **C implementation:** [rresamp.proto.c:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-274)

  Source: [liquid.h:4992](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4992) · [LMX adapter: audio.lm2:31109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31109) · [liquid.h:5051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5051) · [LMX adapter: audio.lm2:31109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31109)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b8c69fb469849d50).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5051 (liquid_dsp: rresamp_rrrf_get_interp)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5051) · [LMX adapter: audio.lm2:31109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31109)

- [`audio\dsp\rresamp_rrrf_get_rate`](../../docs/core_catalog/bindings/audio.lm2#L31080)

  Get rate of resampler, \(r = P/Q\) = interp/decim

  **Call shape [`rresamp_rrrf_get_rate`](../../docs/core_catalog/bindings/audio.lm2#L31080):**

  ```lm2
  audio\dsp\liquid_dsp\rresamp_rrrf_get_rate(input__q)
  ```

  **C implementation:** [rresamp.proto.c:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-262)

  Source: [liquid.h:5008](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5008) · [LMX adapter: audio.lm2:31073](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31073) · [liquid.h:5051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5051) · [LMX adapter: audio.lm2:31073](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31073)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4e27a3d8baed6580).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5051 (liquid_dsp: rresamp_rrrf_get_rate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5051) · [LMX adapter: audio.lm2:31073](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31073)

- [`audio\dsp\rresamp_rrrf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L24463)

  Get output scaling for filter

  **Call shape [`rresamp_rrrf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L24463):**

  ```lm2
  audio\dsp\liquid_dsp\rresamp_rrrf_get_scale(input__q input__scale)
  ```

  **C implementation:** [rresamp.proto.c:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-243)

  Source: [liquid.h:4979](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4979) · [LMX adapter: audio.lm2:24455](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24455) · [liquid.h:5051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5051) · [LMX adapter: audio.lm2:24455](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24455)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6a8348fd4285e178).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5051 (liquid_dsp: rresamp_rrrf_get_scale)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5051) · [LMX adapter: audio.lm2:24455](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24455)

- [`audio\dsp\rresamp_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L31098)

  Print resampler object internals to stdout

  **Call shape [`rresamp_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L31098):**

  ```lm2
  audio\dsp\liquid_dsp\rresamp_rrrf_print(input__q)
  ```

  **C implementation:** [rresamp.proto.c:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-217)

  Source: [liquid.h:4967](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4967) · [LMX adapter: audio.lm2:31084](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31084) · [liquid.h:5051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5051) · [LMX adapter: audio.lm2:31084](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31084)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3759a0c677a84b01).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5051 (liquid_dsp: rresamp_rrrf_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5051) · [LMX adapter: audio.lm2:31084](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31084)

- [`audio\dsp\rresamp_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L31105)

  Reset resampler object internals

  **Call shape [`rresamp_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L31105):**

  ```lm2
  audio\dsp\liquid_dsp\rresamp_rrrf_reset(input__q)
  ```

  **C implementation:** [rresamp.proto.c:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-225)

  Source: [liquid.h:4970](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4970) · [LMX adapter: audio.lm2:31084](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31084) · [liquid.h:5051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5051) · [LMX adapter: audio.lm2:31084](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31084)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_98a01bd46cb04fab).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5051 (liquid_dsp: rresamp_rrrf_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5051) · [LMX adapter: audio.lm2:31084](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31084)

- [`audio\dsp\rresamp_rrrf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L24437)

  Set output scaling for filter, default: \( 2 w \sqrt{P/Q} \)

  **Call shape [`rresamp_rrrf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L24437):**

  ```lm2
  audio\dsp\liquid_dsp\rresamp_rrrf_set_scale(input__q input__scale)
  ```

  **C implementation:** [rresamp.proto.c:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-234)

  Source: [liquid.h:4973](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4973) · [LMX adapter: audio.lm2:24429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24429) · [liquid.h:5051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5051) · [LMX adapter: audio.lm2:24429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24429)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_fe2111aa7f9566d8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5051 (liquid_dsp: rresamp_rrrf_set_scale)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5051) · [LMX adapter: audio.lm2:24429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24429)

- [`audio\dsp\rresamp_rrrf_write`](../../docs/core_catalog/bindings/audio.lm2#L24451)

  Write \(Q\) input samples (after removing greatest common divisor) into buffer, but do not compute output. This effectively updates the internal state of the resampler.

  **Call shape [`rresamp_rrrf_write`](../../docs/core_catalog/bindings/audio.lm2#L24451):**

  ```lm2
  audio\dsp\liquid_dsp\rresamp_rrrf_write(input__q input__buf)
  ```

  **C implementation:** [rresamp.proto.c:296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-296)

  Source: [liquid.h:5011](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5011) · [LMX adapter: audio.lm2:24442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24442) · [liquid.h:5051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5051) · [LMX adapter: audio.lm2:24442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24442)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_862bfba08ea95a0c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5051 (liquid_dsp: rresamp_rrrf_write)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5051) · [LMX adapter: audio.lm2:24442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24442)

[All operator groups](../operators.en.md) · [Signal processing](audio-dsp.en.md)
