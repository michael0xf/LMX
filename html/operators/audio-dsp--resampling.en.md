# Resampling

Resampling — the liquid-dsp library.

[All operator groups](../operators.en.md) · [Signal processing](audio-dsp.en.md)

An **adapter** is an LMX method that passes arguments to an external library function. Tables use that function's parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `audio.dsp`.

Resampling changes sample rate. Interpolation increases the sample count, decimation decreases it, and a rational resampler uses a ratio of two integers. For arbitrary ratios, use the actual number of output samples produced.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| liquid-dsp | [Help](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lm2) · [Example](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#example) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L4719) | Streaming filters, modulation, resampling and signal-processing primitives. |

<a id="purpose-resampling"></a>
## Resampling

Change sample rate through interpolation and decimation.


<a id="family-dsp-dds"></a>
### DDS synthesis and frequency translation

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_x`, `_y` | The DDS decimator takes `2^num_stages` samples and writes one; the interpolator takes one and writes `2^num_stages`. |

- [`audio.dsp\dds_cccf_decim_execute`](../../docs/core_catalog/bindings/audio.lm2#L10984)

  Run DDS object as decimator

  **Call shape [`dds_cccf_decim_execute`](../../docs/core_catalog/bindings/audio.lm2#L10984):**

  ```lm2
  audio.dsp\liquid_dsp\dds_cccf_decim_execute(input__q input__x input__y)
  ```

  **C implementation:** [dds.proto.c:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fdds.proto.c&lang=en#line-288)

  Source: [liquid.h:5421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5421) · [LMX adapter: audio.lm2:10975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10975) · [liquid.h:5437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5437) · [LMX adapter: audio.lm2:10975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10975)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_093a72c8e80d8d4d).

  <a id="reading-method-capi_093a72c8e80d8d4d"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\dds_cccf_get_delay_decim`](../../docs/core_catalog/bindings/audio.lm2#L6109)

  Get delay (samples) when running as decimator

  **Call shape [`dds_cccf_get_delay_decim`](../../docs/core_catalog/bindings/audio.lm2#L6109):**

  ```lm2
  audio.dsp\liquid_dsp\dds_cccf_get_delay_decim(input__q)
  ```

  <a id="worked-capi_2fcd4745ff27e16c"></a>
  **LMX example · `dds_cccf_get_delay_decim`**

  Measure how far the result of `dds_cccf_get_delay_decim` lies from `reference`.

  ```lm2
  float:
      observed := audio.dsp\liquid_dsp\dds_cccf_get_delay_decim(_q)
      difference := observed - reference
  ```

  The sign gives the direction. For 2.5 and 2 the difference is 0.5.

  **C implementation:** [dds.proto.c:273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fdds.proto.c&lang=en#line-273)

  Source: [liquid.h:5418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5418) · [LMX adapter: audio.lm2:6103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6103) · [liquid.h:5437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5437) · [LMX adapter: audio.lm2:6103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6103)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2fcd4745ff27e16c).

  <a id="reading-method-capi_2fcd4745ff27e16c"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\dds_cccf_get_delay_interp`](../../docs/core_catalog/bindings/audio.lm2#L6141)

  Get delay (samples) when running as interpolator

  **Call shape [`dds_cccf_get_delay_interp`](../../docs/core_catalog/bindings/audio.lm2#L6141):**

  ```lm2
  audio.dsp\liquid_dsp\dds_cccf_get_delay_interp(input__q)
  ```

  **C implementation:** [dds.proto.c:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fdds.proto.c&lang=en#line-262)

  Source: [liquid.h:5415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5415) · [LMX adapter: audio.lm2:6135](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6135) · [liquid.h:5437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5437) · [LMX adapter: audio.lm2:6135](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6135)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1b83471513bfbbde).

  <a id="reading-method-capi_1b83471513bfbbde"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\dds_cccf_interp_execute`](../../docs/core_catalog/bindings/audio.lm2#L10957)

  Run DDS object as interpolator

  **Call shape [`dds_cccf_interp_execute`](../../docs/core_catalog/bindings/audio.lm2#L10957):**

  ```lm2
  audio.dsp\liquid_dsp\dds_cccf_interp_execute(input__q input__x input__y)
  ```

  **C implementation:** [dds.proto.c:333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fdds.proto.c&lang=en#line-333)

  Source: [liquid.h:5429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5429) · [LMX adapter: audio.lm2:10947](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10947) · [liquid.h:5437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5437) · [LMX adapter: audio.lm2:10947](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10947)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_af1c32c83d3c1d74).

  <a id="reading-method-capi_af1c32c83d3c1d74"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

<a id="family-dsp-equalizer"></a>
### Adaptive equalizers

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_x`, `_y`, `_k` | The equalizer takes `_k` input samples, advances its history and writes one output `_y`. |

- [`audio.dsp\eqlms_cccf_decim_execute`](../../docs/core_catalog/bindings/audio.lm2#L11499)

  Execute equalizer as decimator

  **Call shape [`eqlms_cccf_decim_execute`](../../docs/core_catalog/bindings/audio.lm2#L11499):**

  ```lm2
  audio.dsp\liquid_dsp\eqlms_cccf_decim_execute(input__q input__x input__y input__k)
  ```

  <a id="worked-capi_0f4a7b6c6528289d"></a>
  **LMX example · `eqlms_cccf_decim_execute`**

  Compare the result of `eqlms_cccf_decim_execute` with a reference value `expected` of the same type.

  ```lm2
  int:
      observed := audio.dsp\liquid_dsp\eqlms_cccf_decim_execute(_q _x _y _k)
      matches := observed = expected
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  **C implementation:** [eqlms.proto.c:354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=en#line-354)

  Source: [liquid.h:1544](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1544) · [LMX adapter: audio.lm2:11488](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11488) · [liquid.h:1597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1597) · [LMX adapter: audio.lm2:11488](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11488)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0f4a7b6c6528289d).

  <a id="reading-method-capi_0f4a7b6c6528289d"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\eqlms_rrrf_decim_execute`](../../docs/core_catalog/bindings/audio.lm2#L11666)

  Execute equalizer as decimator

  **Call shape [`eqlms_rrrf_decim_execute`](../../docs/core_catalog/bindings/audio.lm2#L11666):**

  ```lm2
  audio.dsp\liquid_dsp\eqlms_rrrf_decim_execute(input__q input__x input__y input__k)
  ```

  **C implementation:** [eqlms.proto.c:354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fequalization%2Fsrc%2Feqlms.proto.c&lang=en#line-354)

  Source: [liquid.h:1544](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1544) · [LMX adapter: audio.lm2:11655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11655) · [liquid.h:1596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1596) · [LMX adapter: audio.lm2:11655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11655)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_04d8e8c463176d7c).

  <a id="reading-method-capi_04d8e8c463176d7c"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

<a id="family-dsp-msresamp"></a>
### Multistage rate changes

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_r`, `_type`, `_num_stages` | Output/input rate ratio, or direction and number of stages with ratio `2^_num_stages`. |
| `_x`, `_nx`, `_y`, `_ny` | Input of `_nx` samples, output buffer and destination for actual output count `_ny`. |
| `_num_input` | Future input count used to calculate required output capacity. |
| `_fc`, `_f0`, `_as` | Frequency/bandwidth are normalized to sample rate; attenuation `_as`/`_As` and passband ripple `_ap` are in dB. |

- [`audio.dsp\msresamp2_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L26998)

  Copy object including all internal objects and state

  **Call shape [`msresamp2_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L26998):**

  ```lm2
  audio.dsp\liquid_dsp\msresamp2_cccf_copy(input__q)
  ```

  **C implementation:** [msresamp2.proto.c:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp2.proto.c&lang=en#line-166)

  Source: [liquid.h:5241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5241) · [LMX adapter: audio.lm2:26992](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26992) · [liquid.h:5285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5285) · [LMX adapter: audio.lm2:26992](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26992)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4b89e5379183ad62).

  <a id="reading-method-capi_4b89e5379183ad62"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\msresamp2_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L15688)

  Create multi-stage half-band resampler as either decimator or interpolator.

  **Call shape [`msresamp2_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L15688):**

  ```lm2
  audio.dsp\liquid_dsp\msresamp2_cccf_create(input__type input__num_stages input__fc input__f0 input__as)
  ```

  **C implementation:** [msresamp2.proto.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp2.proto.c&lang=en#line-83)

  Source: [liquid.h:5228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5228) · [LMX adapter: audio.lm2:15676](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15676) · [liquid.h:5285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5285) · [LMX adapter: audio.lm2:15676](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15676)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1d7abb291a9a3de9).

  <a id="reading-method-capi_1d7abb291a9a3de9"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\msresamp2_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L27024)

  Destroy multi-stage half-band resampler, freeing all internal memory

  **Call shape [`msresamp2_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L27024):**

  ```lm2
  audio.dsp\liquid_dsp\msresamp2_cccf_destroy(input__q)
  ```

  **C implementation:** [msresamp2.proto.c:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp2.proto.c&lang=en#line-203)

  Source: [liquid.h:5244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5244) · [LMX adapter: audio.lm2:27018](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27018) · [liquid.h:5285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5285) · [LMX adapter: audio.lm2:27018](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27018)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c451cf72d68c8cca).

  <a id="reading-method-capi_c451cf72d68c8cca"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\msresamp2_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L17109)

  Execute multi-stage resampler, M = 2^num_stages LIQUID_RESAMP_INTERP: input: 1, output: M LIQUID_RESAMP_DECIM: input: M, output: 1

  **Call shape [`msresamp2_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L17109):**

  ```lm2
  audio.dsp\liquid_dsp\msresamp2_cccf_execute(input__q input__x input__y)
  ```

  **C implementation:** [msresamp2.proto.c:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp2.proto.c&lang=en#line-327)

  Source: [liquid.h:5265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5265) · [LMX adapter: audio.lm2:17099](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17099) · [liquid.h:5285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5285) · [LMX adapter: audio.lm2:17099](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17099)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_169b100389d97e4a).

  <a id="reading-method-capi_169b100389d97e4a"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\msresamp2_cccf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L27008)

  Get group delay (number of output samples)

  **Call shape [`msresamp2_cccf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L27008):**

  ```lm2
  audio.dsp\liquid_dsp\msresamp2_cccf_get_delay(input__q)
  ```

  **C implementation:** [msresamp2.proto.c:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp2.proto.c&lang=en#line-293)

  Source: [liquid.h:5262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5262) · [LMX adapter: audio.lm2:27002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27002) · [liquid.h:5285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5285) · [LMX adapter: audio.lm2:27002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27002)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_67d40e5282a593b2).

  <a id="reading-method-capi_67d40e5282a593b2"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\msresamp2_cccf_get_num_stages`](../../docs/core_catalog/bindings/audio.lm2#L27052)

  Get number of half-band resampling stages in object

  **Call shape [`msresamp2_cccf_get_num_stages`](../../docs/core_catalog/bindings/audio.lm2#L27052):**

  ```lm2
  audio.dsp\liquid_dsp\msresamp2_cccf_get_num_stages(input__q)
  ```

  **C implementation:** [msresamp2.proto.c:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp2.proto.c&lang=en#line-281)

  Source: [liquid.h:5256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5256) · [LMX adapter: audio.lm2:27046](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27046) · [liquid.h:5285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5285) · [LMX adapter: audio.lm2:27046](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27046)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_bba7c46a01ce509e).

  <a id="reading-method-capi_bba7c46a01ce509e"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\msresamp2_cccf_get_rate`](../../docs/core_catalog/bindings/audio.lm2#L27014)

  Get multi-stage half-band resampling rate

  **Call shape [`msresamp2_cccf_get_rate`](../../docs/core_catalog/bindings/audio.lm2#L27014):**

  ```lm2
  audio.dsp\liquid_dsp\msresamp2_cccf_get_rate(input__q)
  ```

  **C implementation:** [msresamp2.proto.c:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp2.proto.c&lang=en#line-275)

  Source: [liquid.h:5253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5253) · [LMX adapter: audio.lm2:27002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27002) · [liquid.h:5285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5285) · [LMX adapter: audio.lm2:27002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27002)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b4a60785aab4c26d).

  <a id="reading-method-capi_b4a60785aab4c26d"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\msresamp2_cccf_get_type`](../../docs/core_catalog/bindings/audio.lm2#L27030)

  Get resampling type (LIQUID_RESAMP_DECIM, LIQUID_RESAMP_INTERP)

  **Call shape [`msresamp2_cccf_get_type`](../../docs/core_catalog/bindings/audio.lm2#L27030):**

  ```lm2
  audio.dsp\liquid_dsp\msresamp2_cccf_get_type(input__q)
  ```

  **C implementation:** [msresamp2.proto.c:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp2.proto.c&lang=en#line-287)

  Source: [liquid.h:5259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5259) · [LMX adapter: audio.lm2:27018](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27018) · [liquid.h:5285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5285) · [LMX adapter: audio.lm2:27018](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27018)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_89cacec65e633c15).

  <a id="reading-method-capi_89cacec65e633c15"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\msresamp2_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L27036)

  Print msresamp object internals to stdout

  **Call shape [`msresamp2_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L27036):**

  ```lm2
  audio.dsp\liquid_dsp\msresamp2_cccf_print(input__q)
  ```

  **C implementation:** [msresamp2.proto.c:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp2.proto.c&lang=en#line-229)

  Source: [liquid.h:5247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5247) · [LMX adapter: audio.lm2:27018](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27018) · [liquid.h:5285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5285) · [LMX adapter: audio.lm2:27018](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27018)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5224dfcb1270c652).

  <a id="reading-method-capi_5224dfcb1270c652"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\msresamp2_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L27042)

  Reset msresamp object internal state

  **Call shape [`msresamp2_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L27042):**

  ```lm2
  audio.dsp\liquid_dsp\msresamp2_cccf_reset(input__q)
  ```

  **C implementation:** [msresamp2.proto.c:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp2.proto.c&lang=en#line-260)

  Source: [liquid.h:5250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5250) · [LMX adapter: audio.lm2:27018](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27018) · [liquid.h:5285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5285) · [LMX adapter: audio.lm2:27018](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27018)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b4e74262ead2e052).

  <a id="reading-method-capi_b4e74262ead2e052"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\msresamp2_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L27063)

  Copy object including all internal objects and state

  **Call shape [`msresamp2_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L27063):**

  ```lm2
  audio.dsp\liquid_dsp\msresamp2_crcf_copy(input__q)
  ```

  **C implementation:** [msresamp2.proto.c:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp2.proto.c&lang=en#line-166)

  Source: [liquid.h:5241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5241) · [LMX adapter: audio.lm2:27057](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27057) · [liquid.h:5280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5280) · [LMX adapter: audio.lm2:27057](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27057)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b6f651786145334d).

  <a id="reading-method-capi_b6f651786145334d"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\msresamp2_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L15704)

  Create multi-stage half-band resampler as either decimator or interpolator.

  **Call shape [`msresamp2_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L15704):**

  ```lm2
  audio.dsp\liquid_dsp\msresamp2_crcf_create(input__type input__num_stages input__fc input__f0 input__as)
  ```

  **C implementation:** [msresamp2.proto.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp2.proto.c&lang=en#line-83)

  Source: [liquid.h:5228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5228) · [LMX adapter: audio.lm2:15692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15692) · [liquid.h:5280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5280) · [LMX adapter: audio.lm2:15692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15692)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_18d18b289af24553).

  <a id="reading-method-capi_18d18b289af24553"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\msresamp2_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L27089)

  Destroy multi-stage half-band resampler, freeing all internal memory

  **Call shape [`msresamp2_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L27089):**

  ```lm2
  audio.dsp\liquid_dsp\msresamp2_crcf_destroy(input__q)
  ```

  **C implementation:** [msresamp2.proto.c:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp2.proto.c&lang=en#line-203)

  Source: [liquid.h:5244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5244) · [LMX adapter: audio.lm2:27083](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27083) · [liquid.h:5280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5280) · [LMX adapter: audio.lm2:27083](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27083)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0e43df49cbdcf504).

  <a id="reading-method-capi_0e43df49cbdcf504"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\msresamp2_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L17124)

  Execute multi-stage resampler, M = 2^num_stages LIQUID_RESAMP_INTERP: input: 1, output: M LIQUID_RESAMP_DECIM: input: M, output: 1

  **Call shape [`msresamp2_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L17124):**

  ```lm2
  audio.dsp\liquid_dsp\msresamp2_crcf_execute(input__q input__x input__y)
  ```

  **C implementation:** [msresamp2.proto.c:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp2.proto.c&lang=en#line-327)

  Source: [liquid.h:5265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5265) · [LMX adapter: audio.lm2:17114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17114) · [liquid.h:5280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5280) · [LMX adapter: audio.lm2:17114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17114)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2856e364806d25c4).

  <a id="reading-method-capi_2856e364806d25c4"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\msresamp2_crcf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L27073)

  Get group delay (number of output samples)

  **Call shape [`msresamp2_crcf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L27073):**

  ```lm2
  audio.dsp\liquid_dsp\msresamp2_crcf_get_delay(input__q)
  ```

  **C implementation:** [msresamp2.proto.c:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp2.proto.c&lang=en#line-293)

  Source: [liquid.h:5262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5262) · [LMX adapter: audio.lm2:27067](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27067) · [liquid.h:5280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5280) · [LMX adapter: audio.lm2:27067](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27067)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ace094bbffe8ce7b).

  <a id="reading-method-capi_ace094bbffe8ce7b"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\msresamp2_crcf_get_num_stages`](../../docs/core_catalog/bindings/audio.lm2#L27117)

  Get number of half-band resampling stages in object

  **Call shape [`msresamp2_crcf_get_num_stages`](../../docs/core_catalog/bindings/audio.lm2#L27117):**

  ```lm2
  audio.dsp\liquid_dsp\msresamp2_crcf_get_num_stages(input__q)
  ```

  **C implementation:** [msresamp2.proto.c:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp2.proto.c&lang=en#line-281)

  Source: [liquid.h:5256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5256) · [LMX adapter: audio.lm2:27111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27111) · [liquid.h:5280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5280) · [LMX adapter: audio.lm2:27111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27111)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_440292606a324f00).

  <a id="reading-method-capi_440292606a324f00"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\msresamp2_crcf_get_rate`](../../docs/core_catalog/bindings/audio.lm2#L27079)

  Get multi-stage half-band resampling rate

  **Call shape [`msresamp2_crcf_get_rate`](../../docs/core_catalog/bindings/audio.lm2#L27079):**

  ```lm2
  audio.dsp\liquid_dsp\msresamp2_crcf_get_rate(input__q)
  ```

  **C implementation:** [msresamp2.proto.c:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp2.proto.c&lang=en#line-275)

  Source: [liquid.h:5253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5253) · [LMX adapter: audio.lm2:27067](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27067) · [liquid.h:5280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5280) · [LMX adapter: audio.lm2:27067](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27067)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_397bcb415fb25fcd).

  <a id="reading-method-capi_397bcb415fb25fcd"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\msresamp2_crcf_get_type`](../../docs/core_catalog/bindings/audio.lm2#L27095)

  Get resampling type (LIQUID_RESAMP_DECIM, LIQUID_RESAMP_INTERP)

  **Call shape [`msresamp2_crcf_get_type`](../../docs/core_catalog/bindings/audio.lm2#L27095):**

  ```lm2
  audio.dsp\liquid_dsp\msresamp2_crcf_get_type(input__q)
  ```

  **C implementation:** [msresamp2.proto.c:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp2.proto.c&lang=en#line-287)

  Source: [liquid.h:5259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5259) · [LMX adapter: audio.lm2:27083](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27083) · [liquid.h:5280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5280) · [LMX adapter: audio.lm2:27083](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27083)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d8c0593a000ce20f).

  <a id="reading-method-capi_d8c0593a000ce20f"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\msresamp2_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L27101)

  Print msresamp object internals to stdout

  **Call shape [`msresamp2_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L27101):**

  ```lm2
  audio.dsp\liquid_dsp\msresamp2_crcf_print(input__q)
  ```

  **C implementation:** [msresamp2.proto.c:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp2.proto.c&lang=en#line-229)

  Source: [liquid.h:5247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5247) · [LMX adapter: audio.lm2:27083](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27083) · [liquid.h:5280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5280) · [LMX adapter: audio.lm2:27083](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27083)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e1bc20cd6113a874).

  <a id="reading-method-capi_e1bc20cd6113a874"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\msresamp2_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L27107)

  Reset msresamp object internal state

  **Call shape [`msresamp2_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L27107):**

  ```lm2
  audio.dsp\liquid_dsp\msresamp2_crcf_reset(input__q)
  ```

  **C implementation:** [msresamp2.proto.c:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp2.proto.c&lang=en#line-260)

  Source: [liquid.h:5250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5250) · [LMX adapter: audio.lm2:27083](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27083) · [liquid.h:5280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5280) · [LMX adapter: audio.lm2:27083](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27083)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4e9af44b37bbbbf5).

  <a id="reading-method-capi_4e9af44b37bbbbf5"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\msresamp2_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L27128)

  Copy object including all internal objects and state

  **Call shape [`msresamp2_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L27128):**

  ```lm2
  audio.dsp\liquid_dsp\msresamp2_rrrf_copy(input__q)
  ```

  **C implementation:** [msresamp2.proto.c:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp2.proto.c&lang=en#line-166)

  Source: [liquid.h:5241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5241) · [LMX adapter: audio.lm2:27122](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27122) · [liquid.h:5275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5275) · [LMX adapter: audio.lm2:27122](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27122)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_52ba4f7682233ace).

  <a id="reading-method-capi_52ba4f7682233ace"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\msresamp2_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L15720)

  Create multi-stage half-band resampler as either decimator or interpolator.

  **Call shape [`msresamp2_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L15720):**

  ```lm2
  audio.dsp\liquid_dsp\msresamp2_rrrf_create(input__type input__num_stages input__fc input__f0 input__as)
  ```

  **C implementation:** [msresamp2.proto.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp2.proto.c&lang=en#line-83)

  Source: [liquid.h:5228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5228) · [LMX adapter: audio.lm2:15708](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15708) · [liquid.h:5275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5275) · [LMX adapter: audio.lm2:15708](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15708)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_dee35009e32a16a4).

  <a id="reading-method-capi_dee35009e32a16a4"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\msresamp2_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L27154)

  Destroy multi-stage half-band resampler, freeing all internal memory

  **Call shape [`msresamp2_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L27154):**

  ```lm2
  audio.dsp\liquid_dsp\msresamp2_rrrf_destroy(input__q)
  ```

  **C implementation:** [msresamp2.proto.c:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp2.proto.c&lang=en#line-203)

  Source: [liquid.h:5244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5244) · [LMX adapter: audio.lm2:27148](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27148) · [liquid.h:5275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5275) · [LMX adapter: audio.lm2:27148](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27148)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_8f3f6f0507cb2d14).

  <a id="reading-method-capi_8f3f6f0507cb2d14"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\msresamp2_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L17139)

  Execute multi-stage resampler, M = 2^num_stages LIQUID_RESAMP_INTERP: input: 1, output: M LIQUID_RESAMP_DECIM: input: M, output: 1

  **Call shape [`msresamp2_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L17139):**

  ```lm2
  audio.dsp\liquid_dsp\msresamp2_rrrf_execute(input__q input__x input__y)
  ```

  **C implementation:** [msresamp2.proto.c:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp2.proto.c&lang=en#line-327)

  Source: [liquid.h:5265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5265) · [LMX adapter: audio.lm2:17129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17129) · [liquid.h:5275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5275) · [LMX adapter: audio.lm2:17129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17129)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_8d6659e474892377).

  <a id="reading-method-capi_8d6659e474892377"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\msresamp2_rrrf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L27138)

  Get group delay (number of output samples)

  **Call shape [`msresamp2_rrrf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L27138):**

  ```lm2
  audio.dsp\liquid_dsp\msresamp2_rrrf_get_delay(input__q)
  ```

  **C implementation:** [msresamp2.proto.c:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp2.proto.c&lang=en#line-293)

  Source: [liquid.h:5262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5262) · [LMX adapter: audio.lm2:27132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27132) · [liquid.h:5275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5275) · [LMX adapter: audio.lm2:27132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27132)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b0070a2ef334e8d9).

  <a id="reading-method-capi_b0070a2ef334e8d9"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\msresamp2_rrrf_get_num_stages`](../../docs/core_catalog/bindings/audio.lm2#L27182)

  Get number of half-band resampling stages in object

  **Call shape [`msresamp2_rrrf_get_num_stages`](../../docs/core_catalog/bindings/audio.lm2#L27182):**

  ```lm2
  audio.dsp\liquid_dsp\msresamp2_rrrf_get_num_stages(input__q)
  ```

  **C implementation:** [msresamp2.proto.c:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp2.proto.c&lang=en#line-281)

  Source: [liquid.h:5256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5256) · [LMX adapter: audio.lm2:27176](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27176) · [liquid.h:5275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5275) · [LMX adapter: audio.lm2:27176](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27176)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_37e25009dfabb742).

  <a id="reading-method-capi_37e25009dfabb742"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\msresamp2_rrrf_get_rate`](../../docs/core_catalog/bindings/audio.lm2#L27144)

  Get multi-stage half-band resampling rate

  **Call shape [`msresamp2_rrrf_get_rate`](../../docs/core_catalog/bindings/audio.lm2#L27144):**

  ```lm2
  audio.dsp\liquid_dsp\msresamp2_rrrf_get_rate(input__q)
  ```

  **C implementation:** [msresamp2.proto.c:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp2.proto.c&lang=en#line-275)

  Source: [liquid.h:5253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5253) · [LMX adapter: audio.lm2:27132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27132) · [liquid.h:5275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5275) · [LMX adapter: audio.lm2:27132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27132)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_61302de29d75c0ec).

  <a id="reading-method-capi_61302de29d75c0ec"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\msresamp2_rrrf_get_type`](../../docs/core_catalog/bindings/audio.lm2#L27160)

  Get resampling type (LIQUID_RESAMP_DECIM, LIQUID_RESAMP_INTERP)

  **Call shape [`msresamp2_rrrf_get_type`](../../docs/core_catalog/bindings/audio.lm2#L27160):**

  ```lm2
  audio.dsp\liquid_dsp\msresamp2_rrrf_get_type(input__q)
  ```

  **C implementation:** [msresamp2.proto.c:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp2.proto.c&lang=en#line-287)

  Source: [liquid.h:5259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5259) · [LMX adapter: audio.lm2:27148](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27148) · [liquid.h:5275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5275) · [LMX adapter: audio.lm2:27148](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27148)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2b8a5b4c2183df7e).

  <a id="reading-method-capi_2b8a5b4c2183df7e"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\msresamp2_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L27166)

  Print msresamp object internals to stdout

  **Call shape [`msresamp2_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L27166):**

  ```lm2
  audio.dsp\liquid_dsp\msresamp2_rrrf_print(input__q)
  ```

  **C implementation:** [msresamp2.proto.c:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp2.proto.c&lang=en#line-229)

  Source: [liquid.h:5247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5247) · [LMX adapter: audio.lm2:27148](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27148) · [liquid.h:5275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5275) · [LMX adapter: audio.lm2:27148](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27148)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4b88605b65b8ff78).

  <a id="reading-method-capi_4b88605b65b8ff78"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\msresamp2_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L27172)

  Reset msresamp object internal state

  **Call shape [`msresamp2_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L27172):**

  ```lm2
  audio.dsp\liquid_dsp\msresamp2_rrrf_reset(input__q)
  ```

  **C implementation:** [msresamp2.proto.c:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp2.proto.c&lang=en#line-260)

  Source: [liquid.h:5250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5250) · [LMX adapter: audio.lm2:27148](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27148) · [liquid.h:5275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5275) · [LMX adapter: audio.lm2:27148](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27148)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_35bcf0525c0c7227).

  <a id="reading-method-capi_35bcf0525c0c7227"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\msresamp_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L27193)

  Copy object including all internal objects and state

  **Call shape [`msresamp_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L27193):**

  ```lm2
  audio.dsp\liquid_dsp\msresamp_cccf_copy(input__q)
  ```

  **C implementation:** [msresamp.proto.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp.proto.c&lang=en#line-148)

  Source: [liquid.h:5311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5311) · [LMX adapter: audio.lm2:27187](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27187) · [liquid.h:5362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5362) · [LMX adapter: audio.lm2:27187](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27187)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e9acb43e2dad0c17).

  <a id="reading-method-capi_e9acb43e2dad0c17"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\msresamp_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L8103)

  Create multi-stage arbitrary resampler

  **Call shape [`msresamp_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L8103):**

  ```lm2
  audio.dsp\liquid_dsp\msresamp_cccf_create(input__r input__as)
  ```

  **C implementation:** [msresamp.proto.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp.proto.c&lang=en#line-83)

  Source: [liquid.h:5305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5305) · [LMX adapter: audio.lm2:8096](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8096) · [liquid.h:5362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5362) · [LMX adapter: audio.lm2:8096](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8096)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_df1e391e1dbbd765).

  <a id="reading-method-capi_df1e391e1dbbd765"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\msresamp_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L27219)

  Destroy multi-stage arbitrary resampler

  **Call shape [`msresamp_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L27219):**

  ```lm2
  audio.dsp\liquid_dsp\msresamp_cccf_destroy(input__q)
  ```

  **C implementation:** [msresamp.proto.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp.proto.c&lang=en#line-171)

  Source: [liquid.h:5314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5314) · [LMX adapter: audio.lm2:27213](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27213) · [liquid.h:5362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5362) · [LMX adapter: audio.lm2:27213](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27213)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_500ccf5f3061c64a).

  <a id="reading-method-capi_500ccf5f3061c64a"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\msresamp_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L17160)

  Execute multi-stage resampler on one or more input samples. The number of output samples depends upon the resampling rate and the number of input samples. In general it is good practice to allocate at least \( \lceil{ 1 + 2 r n_x \rceil} \) samples in the output array to avoid overflows.

  **Call shape [`msresamp_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L17160):**

  ```lm2
  audio.dsp\liquid_dsp\msresamp_cccf_execute(input__q input__x input__nx input__y input__ny)
  ```

  **C implementation:** [msresamp.proto.c:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp.proto.c&lang=en#line-314)

  Source: [liquid.h:5336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5336) · [LMX adapter: audio.lm2:17144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17144) · [liquid.h:5362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5362) · [LMX adapter: audio.lm2:17144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17144)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_eb4b4b28c0333f2c).

  <a id="reading-method-capi_eb4b4b28c0333f2c"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\msresamp_cccf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L27203)

  Get filter delay (output samples)

  **Call shape [`msresamp_cccf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L27203):**

  ```lm2
  audio.dsp\liquid_dsp\msresamp_cccf_get_delay(input__q)
  ```

  **C implementation:** [msresamp.proto.c:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp.proto.c&lang=en#line-257)

  Source: [liquid.h:5323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5323) · [LMX adapter: audio.lm2:27197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27197) · [liquid.h:5362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5362) · [LMX adapter: audio.lm2:27197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27197)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4e5f230fb32c2cbf).

  <a id="reading-method-capi_4e5f230fb32c2cbf"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\msresamp_cccf_get_num_output`](../../docs/core_catalog/bindings/audio.lm2#L17173)

  Get the number of output samples given current state and input buffer size.

  **Call shape [`msresamp_cccf_get_num_output`](../../docs/core_catalog/bindings/audio.lm2#L17173):**

  ```lm2
  audio.dsp\liquid_dsp\msresamp_cccf_get_num_output(input__q input__num_input)
  ```

  **C implementation:** [msresamp.proto.c:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp.proto.c&lang=en#line-290)

  Source: [liquid.h:5329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5329) · [LMX adapter: audio.lm2:17165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17165) · [liquid.h:5362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5362) · [LMX adapter: audio.lm2:17165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17165)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_90fefe9c533b6757).

  <a id="reading-method-capi_90fefe9c533b6757"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\msresamp_cccf_get_rate`](../../docs/core_catalog/bindings/audio.lm2#L27209)

  get overall resampling rate

  **Call shape [`msresamp_cccf_get_rate`](../../docs/core_catalog/bindings/audio.lm2#L27209):**

  ```lm2
  audio.dsp\liquid_dsp\msresamp_cccf_get_rate(input__q)
  ```

  <a id="worked-capi_559d985c101e9381"></a>
  **LMX example · `msresamp_cccf_get_rate`**

  Measure how far the result of `msresamp_cccf_get_rate` lies from `reference`.

  ```lm2
  float:
      observed := audio.dsp\liquid_dsp\msresamp_cccf_get_rate(_q)
      difference := observed - reference
  ```

  The sign gives the direction. For 2.5 and 2 the difference is 0.5.

  **C implementation:** [msresamp.proto.c:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp.proto.c&lang=en#line-284)

  Source: [liquid.h:5326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5326) · [LMX adapter: audio.lm2:27197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27197) · [liquid.h:5362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5362) · [LMX adapter: audio.lm2:27197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27197)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_559d985c101e9381).

  <a id="reading-method-capi_559d985c101e9381"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\msresamp_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L27225)

  Print msresamp object internals to stdout

  **Call shape [`msresamp_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L27225):**

  ```lm2
  audio.dsp\liquid_dsp\msresamp_cccf_print(input__q)
  ```

  **C implementation:** [msresamp.proto.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp.proto.c&lang=en#line-188)

  Source: [liquid.h:5317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5317) · [LMX adapter: audio.lm2:27213](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27213) · [liquid.h:5362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5362) · [LMX adapter: audio.lm2:27213](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27213)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a0738ec3c3cf080c).

  <a id="reading-method-capi_a0738ec3c3cf080c"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\msresamp_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L27231)

  Reset msresamp object internal state

  **Call shape [`msresamp_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L27231):**

  ```lm2
  audio.dsp\liquid_dsp\msresamp_cccf_reset(input__q)
  ```

  **C implementation:** [msresamp.proto.c:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp.proto.c&lang=en#line-241)

  Source: [liquid.h:5320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5320) · [LMX adapter: audio.lm2:27213](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27213) · [liquid.h:5362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5362) · [LMX adapter: audio.lm2:27213](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27213)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3d688b4bad8f353d).

  <a id="reading-method-capi_3d688b4bad8f353d"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\msresamp_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L27242)

  Copy object including all internal objects and state

  **Call shape [`msresamp_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L27242):**

  ```lm2
  audio.dsp\liquid_dsp\msresamp_crcf_copy(input__q)
  ```

  **C implementation:** [msresamp.proto.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp.proto.c&lang=en#line-148)

  Source: [liquid.h:5311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5311) · [LMX adapter: audio.lm2:27236](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27236) · [liquid.h:5357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5357) · [LMX adapter: audio.lm2:27236](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27236)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_19c109e3ebc0c2b7).

  <a id="reading-method-capi_19c109e3ebc0c2b7"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\msresamp_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L8114)

  Create multi-stage arbitrary resampler

  **Call shape [`msresamp_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L8114):**

  ```lm2
  audio.dsp\liquid_dsp\msresamp_crcf_create(input__r input__as)
  ```

  **C implementation:** [msresamp.proto.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp.proto.c&lang=en#line-83)

  Source: [liquid.h:5305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5305) · [LMX adapter: audio.lm2:8107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8107) · [liquid.h:5357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5357) · [LMX adapter: audio.lm2:8107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8107)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_22e86fb5cf970e09).

  <a id="reading-method-capi_22e86fb5cf970e09"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\msresamp_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L27268)

  Destroy multi-stage arbitrary resampler

  **Call shape [`msresamp_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L27268):**

  ```lm2
  audio.dsp\liquid_dsp\msresamp_crcf_destroy(input__q)
  ```

  **C implementation:** [msresamp.proto.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp.proto.c&lang=en#line-171)

  Source: [liquid.h:5314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5314) · [LMX adapter: audio.lm2:27262](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27262) · [liquid.h:5357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5357) · [LMX adapter: audio.lm2:27262](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27262)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2e62c70848a5382d).

  <a id="reading-method-capi_2e62c70848a5382d"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\msresamp_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L17194)

  Execute multi-stage resampler on one or more input samples. The number of output samples depends upon the resampling rate and the number of input samples. In general it is good practice to allocate at least \( \lceil{ 1 + 2 r n_x \rceil} \) samples in the output array to avoid overflows.

  **Call shape [`msresamp_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L17194):**

  ```lm2
  audio.dsp\liquid_dsp\msresamp_crcf_execute(input__q input__x input__nx input__y input__ny)
  ```

  **C implementation:** [msresamp.proto.c:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp.proto.c&lang=en#line-314)

  Source: [liquid.h:5336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5336) · [LMX adapter: audio.lm2:17178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17178) · [liquid.h:5357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5357) · [LMX adapter: audio.lm2:17178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17178)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3de7b102a89ab3b9).

  <a id="reading-method-capi_3de7b102a89ab3b9"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\msresamp_crcf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L27252)

  Get filter delay (output samples)

  **Call shape [`msresamp_crcf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L27252):**

  ```lm2
  audio.dsp\liquid_dsp\msresamp_crcf_get_delay(input__q)
  ```

  **C implementation:** [msresamp.proto.c:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp.proto.c&lang=en#line-257)

  Source: [liquid.h:5323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5323) · [LMX adapter: audio.lm2:27246](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27246) · [liquid.h:5357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5357) · [LMX adapter: audio.lm2:27246](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27246)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d9df9a8353faea6f).

  <a id="reading-method-capi_d9df9a8353faea6f"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\msresamp_crcf_get_num_output`](../../docs/core_catalog/bindings/audio.lm2#L17207)

  Get the number of output samples given current state and input buffer size.

  **Call shape [`msresamp_crcf_get_num_output`](../../docs/core_catalog/bindings/audio.lm2#L17207):**

  ```lm2
  audio.dsp\liquid_dsp\msresamp_crcf_get_num_output(input__q input__num_input)
  ```

  **C implementation:** [msresamp.proto.c:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp.proto.c&lang=en#line-290)

  Source: [liquid.h:5329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5329) · [LMX adapter: audio.lm2:17199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17199) · [liquid.h:5357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5357) · [LMX adapter: audio.lm2:17199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17199)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_dde53d5271d4182e).

  <a id="reading-method-capi_dde53d5271d4182e"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\msresamp_crcf_get_rate`](../../docs/core_catalog/bindings/audio.lm2#L27258)

  get overall resampling rate

  **Call shape [`msresamp_crcf_get_rate`](../../docs/core_catalog/bindings/audio.lm2#L27258):**

  ```lm2
  audio.dsp\liquid_dsp\msresamp_crcf_get_rate(input__q)
  ```

  **C implementation:** [msresamp.proto.c:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp.proto.c&lang=en#line-284)

  Source: [liquid.h:5326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5326) · [LMX adapter: audio.lm2:27246](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27246) · [liquid.h:5357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5357) · [LMX adapter: audio.lm2:27246](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27246)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f69fb1111f2430fd).

  <a id="reading-method-capi_f69fb1111f2430fd"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\msresamp_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L27274)

  Print msresamp object internals to stdout

  **Call shape [`msresamp_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L27274):**

  ```lm2
  audio.dsp\liquid_dsp\msresamp_crcf_print(input__q)
  ```

  **C implementation:** [msresamp.proto.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp.proto.c&lang=en#line-188)

  Source: [liquid.h:5317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5317) · [LMX adapter: audio.lm2:27262](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27262) · [liquid.h:5357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5357) · [LMX adapter: audio.lm2:27262](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27262)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0b16ffc979f9f4d6).

  <a id="reading-method-capi_0b16ffc979f9f4d6"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\msresamp_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L27280)

  Reset msresamp object internal state

  **Call shape [`msresamp_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L27280):**

  ```lm2
  audio.dsp\liquid_dsp\msresamp_crcf_reset(input__q)
  ```

  **C implementation:** [msresamp.proto.c:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp.proto.c&lang=en#line-241)

  Source: [liquid.h:5320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5320) · [LMX adapter: audio.lm2:27262](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27262) · [liquid.h:5357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5357) · [LMX adapter: audio.lm2:27262](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27262)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f83cbf38f17fbc69).

  <a id="reading-method-capi_f83cbf38f17fbc69"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\msresamp_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L27291)

  Copy object including all internal objects and state

  **Call shape [`msresamp_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L27291):**

  ```lm2
  audio.dsp\liquid_dsp\msresamp_rrrf_copy(input__q)
  ```

  **C implementation:** [msresamp.proto.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp.proto.c&lang=en#line-148)

  Source: [liquid.h:5311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5311) · [LMX adapter: audio.lm2:27285](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27285) · [liquid.h:5352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5352) · [LMX adapter: audio.lm2:27285](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27285)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_afd74ccfd4b2b777).

  <a id="reading-method-capi_afd74ccfd4b2b777"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\msresamp_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L8125)

  Create multi-stage arbitrary resampler

  **Call shape [`msresamp_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L8125):**

  ```lm2
  audio.dsp\liquid_dsp\msresamp_rrrf_create(input__r input__as)
  ```

  **C implementation:** [msresamp.proto.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp.proto.c&lang=en#line-83)

  Source: [liquid.h:5305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5305) · [LMX adapter: audio.lm2:8118](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8118) · [liquid.h:5352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5352) · [LMX adapter: audio.lm2:8118](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8118)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2d9cd7d8c5a1a028).

  <a id="reading-method-capi_2d9cd7d8c5a1a028"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\msresamp_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L27317)

  Destroy multi-stage arbitrary resampler

  **Call shape [`msresamp_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L27317):**

  ```lm2
  audio.dsp\liquid_dsp\msresamp_rrrf_destroy(input__q)
  ```

  **C implementation:** [msresamp.proto.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp.proto.c&lang=en#line-171)

  Source: [liquid.h:5314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5314) · [LMX adapter: audio.lm2:27311](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27311) · [liquid.h:5352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5352) · [LMX adapter: audio.lm2:27311](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27311)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a1ef4d9d03025b38).

  <a id="reading-method-capi_a1ef4d9d03025b38"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\msresamp_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L17228)

  Execute multi-stage resampler on one or more input samples. The number of output samples depends upon the resampling rate and the number of input samples. In general it is good practice to allocate at least \( \lceil{ 1 + 2 r n_x \rceil} \) samples in the output array to avoid overflows.

  **Call shape [`msresamp_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L17228):**

  ```lm2
  audio.dsp\liquid_dsp\msresamp_rrrf_execute(input__q input__x input__nx input__y input__ny)
  ```

  **C implementation:** [msresamp.proto.c:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp.proto.c&lang=en#line-314)

  Source: [liquid.h:5336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5336) · [LMX adapter: audio.lm2:17212](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17212) · [liquid.h:5352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5352) · [LMX adapter: audio.lm2:17212](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17212)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_bf651961a6b3c789).

  <a id="reading-method-capi_bf651961a6b3c789"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\msresamp_rrrf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L27301)

  Get filter delay (output samples)

  **Call shape [`msresamp_rrrf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L27301):**

  ```lm2
  audio.dsp\liquid_dsp\msresamp_rrrf_get_delay(input__q)
  ```

  **C implementation:** [msresamp.proto.c:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp.proto.c&lang=en#line-257)

  Source: [liquid.h:5323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5323) · [LMX adapter: audio.lm2:27295](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27295) · [liquid.h:5352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5352) · [LMX adapter: audio.lm2:27295](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27295)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a631543fb778bd53).

  <a id="reading-method-capi_a631543fb778bd53"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\msresamp_rrrf_get_num_output`](../../docs/core_catalog/bindings/audio.lm2#L17241)

  Get the number of output samples given current state and input buffer size.

  **Call shape [`msresamp_rrrf_get_num_output`](../../docs/core_catalog/bindings/audio.lm2#L17241):**

  ```lm2
  audio.dsp\liquid_dsp\msresamp_rrrf_get_num_output(input__q input__num_input)
  ```

  **C implementation:** [msresamp.proto.c:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp.proto.c&lang=en#line-290)

  Source: [liquid.h:5329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5329) · [LMX adapter: audio.lm2:17233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17233) · [liquid.h:5352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5352) · [LMX adapter: audio.lm2:17233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17233)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_bdfc9e6c73c140b2).

  <a id="reading-method-capi_bdfc9e6c73c140b2"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\msresamp_rrrf_get_rate`](../../docs/core_catalog/bindings/audio.lm2#L27307)

  get overall resampling rate

  **Call shape [`msresamp_rrrf_get_rate`](../../docs/core_catalog/bindings/audio.lm2#L27307):**

  ```lm2
  audio.dsp\liquid_dsp\msresamp_rrrf_get_rate(input__q)
  ```

  **C implementation:** [msresamp.proto.c:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp.proto.c&lang=en#line-284)

  Source: [liquid.h:5326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5326) · [LMX adapter: audio.lm2:27295](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27295) · [liquid.h:5352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5352) · [LMX adapter: audio.lm2:27295](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27295)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3d557417d79764c0).

  <a id="reading-method-capi_3d557417d79764c0"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\msresamp_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L27323)

  Print msresamp object internals to stdout

  **Call shape [`msresamp_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L27323):**

  ```lm2
  audio.dsp\liquid_dsp\msresamp_rrrf_print(input__q)
  ```

  **C implementation:** [msresamp.proto.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp.proto.c&lang=en#line-188)

  Source: [liquid.h:5317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5317) · [LMX adapter: audio.lm2:27311](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27311) · [liquid.h:5352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5352) · [LMX adapter: audio.lm2:27311](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27311)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e936cab6e126db3c).

  <a id="reading-method-capi_e936cab6e126db3c"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\msresamp_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L27329)

  Reset msresamp object internal state

  **Call shape [`msresamp_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L27329):**

  ```lm2
  audio.dsp\liquid_dsp\msresamp_rrrf_reset(input__q)
  ```

  **C implementation:** [msresamp.proto.c:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fmsresamp.proto.c&lang=en#line-241)

  Source: [liquid.h:5320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5320) · [LMX adapter: audio.lm2:27311](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27311) · [liquid.h:5352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5352) · [LMX adapter: audio.lm2:27311](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27311)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b18f80c892a67dd0).

  <a id="reading-method-capi_b18f80c892a67dd0"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

<a id="family-dsp-polynomial"></a>
### Polynomials

| Arguments | Meaning and use |
| --- | --- |
| `_x`, `_y`, `_n` | Coordinates and values of `_n` known interpolation points. |
| `_x0` | Coordinate at which the interpolated value is evaluated. |

- [`audio.dsp\poly_interp_lagrange`](../../docs/core_catalog/bindings/audio.lm2#L18515)

  Perform Lagrange polynomial interpolation on data set without computing coefficients as an intermediate step.

  **Call shape [`poly_interp_lagrange`](../../docs/core_catalog/bindings/audio.lm2#L18515):**

  ```lm2
  audio.dsp\liquid_dsp\poly_interp_lagrange(input__x input__y input__n input__x0)
  ```

  <a id="worked-capi_f651f985e9bd97c8"></a>
  **LMX example · `poly_interp_lagrange`**

  Measure how far the result of `poly_interp_lagrange` lies from `reference`.

  ```lm2
  double:
      observed := audio.dsp\liquid_dsp\poly_interp_lagrange(_x _y _n _x0)
      difference := observed - reference
  ```

  The sign gives the direction. For 2.5 and 2 the difference is 0.5.

  **C implementation:** [poly.lagrange.proto.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.lagrange.proto.c&lang=en#line-83)

  Source: [liquid.h:8033](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8033) · [LMX adapter: audio.lm2:18504](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-18504) · [liquid.h:8156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8156) · [LMX adapter: audio.lm2:18504](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-18504)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f651f985e9bd97c8).

  <a id="reading-method-capi_f651f985e9bd97c8"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\polyc_interp_lagrange`](../../docs/core_catalog/bindings/audio.lm2#L20223)

  Perform Lagrange polynomial interpolation on data set without computing coefficients as an intermediate step.

  **Call shape [`polyc_interp_lagrange`](../../docs/core_catalog/bindings/audio.lm2#L20223):**

  ```lm2
  audio.dsp\liquid_dsp\polyc_interp_lagrange(input__x input__y input__n input__x0)
  ```

  **C implementation:** [poly.lagrange.proto.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.lagrange.proto.c&lang=en#line-83)

  Source: [liquid.h:8033](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8033) · [LMX adapter: audio.lm2:20212](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20212) · [liquid.h:8164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8164) · [LMX adapter: audio.lm2:20212](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20212)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_749736a916f253b9).

  <a id="reading-method-capi_749736a916f253b9"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\polycf_interp_lagrange`](../../docs/core_catalog/bindings/audio.lm2#L20857)

  Perform Lagrange polynomial interpolation on data set without computing coefficients as an intermediate step.

  **Call shape [`polycf_interp_lagrange`](../../docs/core_catalog/bindings/audio.lm2#L20857):**

  ```lm2
  audio.dsp\liquid_dsp\polycf_interp_lagrange(input__x input__y input__n input__x0)
  ```

  **C implementation:** [poly.lagrange.proto.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.lagrange.proto.c&lang=en#line-83)

  Source: [liquid.h:8033](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8033) · [LMX adapter: audio.lm2:20846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20846) · [liquid.h:8168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8168) · [LMX adapter: audio.lm2:20846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20846)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a239127074da03ef).

  <a id="reading-method-capi_a239127074da03ef"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\polyf_interp_lagrange`](../../docs/core_catalog/bindings/audio.lm2#L19126)

  Perform Lagrange polynomial interpolation on data set without computing coefficients as an intermediate step.

  **Call shape [`polyf_interp_lagrange`](../../docs/core_catalog/bindings/audio.lm2#L19126):**

  ```lm2
  audio.dsp\liquid_dsp\polyf_interp_lagrange(input__x input__y input__n input__x0)
  ```

  **C implementation:** [poly.lagrange.proto.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.lagrange.proto.c&lang=en#line-83)

  Source: [liquid.h:8033](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8033) · [LMX adapter: audio.lm2:19115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19115) · [liquid.h:8160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8160) · [LMX adapter: audio.lm2:19115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19115)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6df5f7617dd485e7).

  <a id="reading-method-capi_6df5f7617dd485e7"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

<a id="family-dsp-resamp2"></a>
### Factor-of-two rate changes

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_x`, `_y` | Decimation reads two samples and writes one; interpolation reads one and writes two. |
| `_m`, `_f0`, `_as` | Filter semi-length, normalized center frequency and attenuation in dB. |
| `_scale` | Output-sample scale: a value for `set_scale`, a result location for `get_scale`. |

- [`audio.dsp\resamp2_cccf_analyzer_execute`](../../docs/core_catalog/bindings/audio.lm2#L22183)

  Execute resampler as half-band analysis filterbank on a pair of sequential time-domain input samples. The decimated outputs of the low- and high-pass equivalent filters are stored in \(y_0\) and \(y_1\), respectively.

  **Call shape [`resamp2_cccf_analyzer_execute`](../../docs/core_catalog/bindings/audio.lm2#L22183):**

  ```lm2
  audio.dsp\liquid_dsp\resamp2_cccf_analyzer_execute(input__q input__x input__y)
  ```

  **C implementation:** [resamp2.proto.c:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp2.proto.c&lang=en#line-294)

  Source: [liquid.h:4827](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4827) · [LMX adapter: audio.lm2:22173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22173) · [liquid.h:4876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4876) · [LMX adapter: audio.lm2:22173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22173)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f0b83f5578102730).

  <a id="reading-method-capi_f0b83f5578102730"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\resamp2_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L28613)

  Copy object including all internal objects and state

  **Call shape [`resamp2_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L28613):**

  ```lm2
  audio.dsp\liquid_dsp\resamp2_cccf_copy(input__q)
  ```

  **C implementation:** [resamp2.proto.c:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp2.proto.c&lang=en#line-159)

  Source: [liquid.h:4788](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4788) · [LMX adapter: audio.lm2:28607](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28607) · [liquid.h:4876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4876) · [LMX adapter: audio.lm2:28607](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28607)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2998741503718b43).

  <a id="reading-method-capi_2998741503718b43"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\resamp2_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L24467)

  Create half-band resampler from design prototype.

  **Call shape [`resamp2_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L24467):**

  ```lm2
  audio.dsp\liquid_dsp\resamp2_cccf_create(input__m input__f0 input__as)
  ```

  **C implementation:** [resamp2.proto.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp2.proto.c&lang=en#line-55)

  Source: [liquid.h:4770](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4770) · [LMX adapter: audio.lm2:24458](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24458) · [liquid.h:4876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4876) · [LMX adapter: audio.lm2:24458](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24458)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b8737011b19e37c5).

  <a id="reading-method-capi_b8737011b19e37c5"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\resamp2_cccf_decim_execute`](../../docs/core_catalog/bindings/audio.lm2#L22191)

  Execute resampler as half-band decimator on a pair of sequential time-domain input samples.

  **Call shape [`resamp2_cccf_decim_execute`](../../docs/core_catalog/bindings/audio.lm2#L22191):**

  ```lm2
  audio.dsp\liquid_dsp\resamp2_cccf_decim_execute(input__q input__x input__y)
  ```

  **C implementation:** [resamp2.proto.c:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp2.proto.c&lang=en#line-349)

  Source: [liquid.h:4849](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4849) · [LMX adapter: audio.lm2:22173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22173) · [liquid.h:4876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4876) · [LMX adapter: audio.lm2:22173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22173)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b462776be3faf857).

  <a id="reading-method-capi_b462776be3faf857"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\resamp2_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L28623)

  Destroy resampler, freeing all internally-allocated memory

  **Call shape [`resamp2_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L28623):**

  ```lm2
  audio.dsp\liquid_dsp\resamp2_cccf_destroy(input__q)
  ```

  **C implementation:** [resamp2.proto.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp2.proto.c&lang=en#line-187)

  Source: [liquid.h:4791](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4791) · [LMX adapter: audio.lm2:28617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28617) · [liquid.h:4876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4876) · [LMX adapter: audio.lm2:28617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28617)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_eb22d9b2de63c7ee).

  <a id="reading-method-capi_eb22d9b2de63c7ee"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\resamp2_cccf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L28645)

  Get resampler filter delay (semi-length m)

  **Call shape [`resamp2_cccf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L28645):**

  ```lm2
  audio.dsp\liquid_dsp\resamp2_cccf_get_delay(input__q)
  ```

  <a id="worked-capi_7a81a8da9d7ceec9"></a>
  **LMX example · `resamp2_cccf_get_delay`**

  Compare the result of `resamp2_cccf_get_delay` with a reference value `expected` of the same type.

  ```lm2
  observed :uint audio.dsp\liquid_dsp\resamp2_cccf_get_delay(_q)
  matches :int (observed = expected)
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  **C implementation:** [resamp2.proto.c:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp2.proto.c&lang=en#line-224)

  Source: [liquid.h:4800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4800) · [LMX adapter: audio.lm2:28639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28639) · [liquid.h:4876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4876) · [LMX adapter: audio.lm2:28639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28639)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_7a81a8da9d7ceec9).

  <a id="reading-method-capi_7a81a8da9d7ceec9"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\resamp2_cccf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L22168)

  Get output scaling for resampler

  **Call shape [`resamp2_cccf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L22168):**

  ```lm2
  audio.dsp\liquid_dsp\resamp2_cccf_get_scale(input__q input__scale)
  ```

  **C implementation:** [resamp2.proto.c:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp2.proto.c&lang=en#line-238)

  Source: [liquid.h:4809](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4809) · [LMX adapter: audio.lm2:22160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22160) · [liquid.h:4876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4876) · [LMX adapter: audio.lm2:22160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22160)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5a2ec737b28a6942).

  <a id="reading-method-capi_5a2ec737b28a6942"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\resamp2_cccf_interp_execute`](../../docs/core_catalog/bindings/audio.lm2#L22138)

  Execute resampler as half-band interpolator on a single input sample

  **Call shape [`resamp2_cccf_interp_execute`](../../docs/core_catalog/bindings/audio.lm2#L22138):**

  ```lm2
  audio.dsp\liquid_dsp\resamp2_cccf_interp_execute(input__q input__x input__y)
  ```

  **C implementation:** [resamp2.proto.c:375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp2.proto.c&lang=en#line-375)

  Source: [liquid.h:4858](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4858) · [LMX adapter: audio.lm2:22128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22128) · [liquid.h:4876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4876) · [LMX adapter: audio.lm2:22128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22128)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_25bef7d1ae8a2eb5).

  <a id="reading-method-capi_25bef7d1ae8a2eb5"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\resamp2_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L28629)

  print resampler object's internals to stdout

  **Call shape [`resamp2_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L28629):**

  ```lm2
  audio.dsp\liquid_dsp\resamp2_cccf_print(input__q)
  ```

  **C implementation:** [resamp2.proto.c:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp2.proto.c&lang=en#line-206)

  Source: [liquid.h:4794](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4794) · [LMX adapter: audio.lm2:28617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28617) · [liquid.h:4876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4876) · [LMX adapter: audio.lm2:28617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28617)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1f55aa41312e01dd).

  <a id="reading-method-capi_1f55aa41312e01dd"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\resamp2_cccf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L22217)

  Re-create half-band resampler with new properties

  **Call shape [`resamp2_cccf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L22217):**

  ```lm2
  audio.dsp\liquid_dsp\resamp2_cccf_recreate(input__q input__m input__f0 input__as)
  ```

  **C implementation:** [resamp2.proto.c:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp2.proto.c&lang=en#line-118)

  Source: [liquid.h:4778](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4778) · [LMX adapter: audio.lm2:22206](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22206) · [liquid.h:4876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4876) · [LMX adapter: audio.lm2:22206](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22206)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a63f1719c1b6d7e0).

  <a id="reading-method-capi_a63f1719c1b6d7e0"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\resamp2_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L28635)

  Reset internal buffer

  **Call shape [`resamp2_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L28635):**

  ```lm2
  audio.dsp\liquid_dsp\resamp2_cccf_reset(input__q)
  ```

  **C implementation:** [resamp2.proto.c:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp2.proto.c&lang=en#line-214)

  Source: [liquid.h:4797](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4797) · [LMX adapter: audio.lm2:28617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28617) · [liquid.h:4876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4876) · [LMX adapter: audio.lm2:28617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28617)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a852942bf6405d41).

  <a id="reading-method-capi_a852942bf6405d41"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\resamp2_cccf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L22123)

  Get output scaling for resampler

  **Call shape [`resamp2_cccf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L22123):**

  ```lm2
  audio.dsp\liquid_dsp\resamp2_cccf_set_scale(input__q input__scale)
  ```

  **C implementation:** [resamp2.proto.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp2.proto.c&lang=en#line-230)

  Source: [liquid.h:4803](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4803) · [LMX adapter: audio.lm2:22115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22115) · [liquid.h:4876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4876) · [LMX adapter: audio.lm2:22115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22115)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_7a131dafaee373ee).

  <a id="reading-method-capi_7a131dafaee373ee"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\resamp2_cccf_synthesizer_execute`](../../docs/core_catalog/bindings/audio.lm2#L22201)

  Execute resampler as half-band synthesis filterbank on a pair of input samples. The low- and high-pass input samples are provided by \(x_0\) and \(x_1\), respectively. The sequential time-domain output samples are stored in \(y_0\) and \(y_1\).

  **Call shape [`resamp2_cccf_synthesizer_execute`](../../docs/core_catalog/bindings/audio.lm2#L22201):**

  ```lm2
  audio.dsp\liquid_dsp\resamp2_cccf_synthesizer_execute(input__q input__x input__y)
  ```

  **C implementation:** [resamp2.proto.c:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp2.proto.c&lang=en#line-321)

  Source: [liquid.h:4838](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4838) · [LMX adapter: audio.lm2:22173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22173) · [liquid.h:4876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4876) · [LMX adapter: audio.lm2:22173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22173)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1e2edc7452c07c64).

  <a id="reading-method-capi_1e2edc7452c07c64"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\resamp2_crcf_analyzer_execute`](../../docs/core_catalog/bindings/audio.lm2#L22290)

  Execute resampler as half-band analysis filterbank on a pair of sequential time-domain input samples. The decimated outputs of the low- and high-pass equivalent filters are stored in \(y_0\) and \(y_1\), respectively.

  **Call shape [`resamp2_crcf_analyzer_execute`](../../docs/core_catalog/bindings/audio.lm2#L22290):**

  ```lm2
  audio.dsp\liquid_dsp\resamp2_crcf_analyzer_execute(input__q input__x input__y)
  ```

  **C implementation:** [resamp2.proto.c:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp2.proto.c&lang=en#line-294)

  Source: [liquid.h:4827](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4827) · [LMX adapter: audio.lm2:22280](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22280) · [liquid.h:4871](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4871) · [LMX adapter: audio.lm2:22280](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22280)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d82c4d1fc3d50886).

  <a id="reading-method-capi_d82c4d1fc3d50886"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\resamp2_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L28656)

  Copy object including all internal objects and state

  **Call shape [`resamp2_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L28656):**

  ```lm2
  audio.dsp\liquid_dsp\resamp2_crcf_copy(input__q)
  ```

  **C implementation:** [resamp2.proto.c:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp2.proto.c&lang=en#line-159)

  Source: [liquid.h:4788](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4788) · [LMX adapter: audio.lm2:28650](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28650) · [liquid.h:4871](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4871) · [LMX adapter: audio.lm2:28650](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28650)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2acb7d66bab1c5a9).

  <a id="reading-method-capi_2acb7d66bab1c5a9"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\resamp2_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L24480)

  Create half-band resampler from design prototype.

  **Call shape [`resamp2_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L24480):**

  ```lm2
  audio.dsp\liquid_dsp\resamp2_crcf_create(input__m input__f0 input__as)
  ```

  **C implementation:** [resamp2.proto.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp2.proto.c&lang=en#line-55)

  Source: [liquid.h:4770](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4770) · [LMX adapter: audio.lm2:24471](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24471) · [liquid.h:4871](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4871) · [LMX adapter: audio.lm2:24471](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24471)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_bd41345359e8d04a).

  <a id="reading-method-capi_bd41345359e8d04a"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\resamp2_crcf_decim_execute`](../../docs/core_catalog/bindings/audio.lm2#L22298)

  Execute resampler as half-band decimator on a pair of sequential time-domain input samples.

  **Call shape [`resamp2_crcf_decim_execute`](../../docs/core_catalog/bindings/audio.lm2#L22298):**

  ```lm2
  audio.dsp\liquid_dsp\resamp2_crcf_decim_execute(input__q input__x input__y)
  ```

  **C implementation:** [resamp2.proto.c:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp2.proto.c&lang=en#line-349)

  Source: [liquid.h:4849](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4849) · [LMX adapter: audio.lm2:22280](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22280) · [liquid.h:4871](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4871) · [LMX adapter: audio.lm2:22280](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22280)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d9eb7064732106d7).

  <a id="reading-method-capi_d9eb7064732106d7"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\resamp2_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L28666)

  Destroy resampler, freeing all internally-allocated memory

  **Call shape [`resamp2_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L28666):**

  ```lm2
  audio.dsp\liquid_dsp\resamp2_crcf_destroy(input__q)
  ```

  **C implementation:** [resamp2.proto.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp2.proto.c&lang=en#line-187)

  Source: [liquid.h:4791](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4791) · [LMX adapter: audio.lm2:28660](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28660) · [liquid.h:4871](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4871) · [LMX adapter: audio.lm2:28660](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28660)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c115b946f48eb2f7).

  <a id="reading-method-capi_c115b946f48eb2f7"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\resamp2_crcf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L28688)

  Get resampler filter delay (semi-length m)

  **Call shape [`resamp2_crcf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L28688):**

  ```lm2
  audio.dsp\liquid_dsp\resamp2_crcf_get_delay(input__q)
  ```

  **C implementation:** [resamp2.proto.c:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp2.proto.c&lang=en#line-224)

  Source: [liquid.h:4800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4800) · [LMX adapter: audio.lm2:28682](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28682) · [liquid.h:4871](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4871) · [LMX adapter: audio.lm2:28682](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28682)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b821de392818e1a7).

  <a id="reading-method-capi_b821de392818e1a7"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\resamp2_crcf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L22275)

  Get output scaling for resampler

  **Call shape [`resamp2_crcf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L22275):**

  ```lm2
  audio.dsp\liquid_dsp\resamp2_crcf_get_scale(input__q input__scale)
  ```

  **C implementation:** [resamp2.proto.c:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp2.proto.c&lang=en#line-238)

  Source: [liquid.h:4809](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4809) · [LMX adapter: audio.lm2:22267](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22267) · [liquid.h:4871](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4871) · [LMX adapter: audio.lm2:22267](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22267)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1a8039be679c461c).

  <a id="reading-method-capi_1a8039be679c461c"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\resamp2_crcf_interp_execute`](../../docs/core_catalog/bindings/audio.lm2#L22245)

  Execute resampler as half-band interpolator on a single input sample

  **Call shape [`resamp2_crcf_interp_execute`](../../docs/core_catalog/bindings/audio.lm2#L22245):**

  ```lm2
  audio.dsp\liquid_dsp\resamp2_crcf_interp_execute(input__q input__x input__y)
  ```

  **C implementation:** [resamp2.proto.c:375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp2.proto.c&lang=en#line-375)

  Source: [liquid.h:4858](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4858) · [LMX adapter: audio.lm2:22235](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22235) · [liquid.h:4871](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4871) · [LMX adapter: audio.lm2:22235](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22235)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_35697b245136ea04).

  <a id="reading-method-capi_35697b245136ea04"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\resamp2_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L28672)

  print resampler object's internals to stdout

  **Call shape [`resamp2_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L28672):**

  ```lm2
  audio.dsp\liquid_dsp\resamp2_crcf_print(input__q)
  ```

  **C implementation:** [resamp2.proto.c:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp2.proto.c&lang=en#line-206)

  Source: [liquid.h:4794](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4794) · [LMX adapter: audio.lm2:28660](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28660) · [liquid.h:4871](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4871) · [LMX adapter: audio.lm2:28660](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28660)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_8d1e5d18f2e8d297).

  <a id="reading-method-capi_8d1e5d18f2e8d297"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\resamp2_crcf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L22324)

  Re-create half-band resampler with new properties

  **Call shape [`resamp2_crcf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L22324):**

  ```lm2
  audio.dsp\liquid_dsp\resamp2_crcf_recreate(input__q input__m input__f0 input__as)
  ```

  **C implementation:** [resamp2.proto.c:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp2.proto.c&lang=en#line-118)

  Source: [liquid.h:4778](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4778) · [LMX adapter: audio.lm2:22313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22313) · [liquid.h:4871](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4871) · [LMX adapter: audio.lm2:22313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22313)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_8663b97c338ea14b).

  <a id="reading-method-capi_8663b97c338ea14b"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\resamp2_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L28678)

  Reset internal buffer

  **Call shape [`resamp2_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L28678):**

  ```lm2
  audio.dsp\liquid_dsp\resamp2_crcf_reset(input__q)
  ```

  **C implementation:** [resamp2.proto.c:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp2.proto.c&lang=en#line-214)

  Source: [liquid.h:4797](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4797) · [LMX adapter: audio.lm2:28660](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28660) · [liquid.h:4871](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4871) · [LMX adapter: audio.lm2:28660](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28660)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e057246e639919f3).

  <a id="reading-method-capi_e057246e639919f3"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\resamp2_crcf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L22230)

  Get output scaling for resampler

  **Call shape [`resamp2_crcf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L22230):**

  ```lm2
  audio.dsp\liquid_dsp\resamp2_crcf_set_scale(input__q input__scale)
  ```

  **C implementation:** [resamp2.proto.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp2.proto.c&lang=en#line-230)

  Source: [liquid.h:4803](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4803) · [LMX adapter: audio.lm2:22222](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22222) · [liquid.h:4871](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4871) · [LMX adapter: audio.lm2:22222](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22222)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f0df0ead8004a1ed).

  <a id="reading-method-capi_f0df0ead8004a1ed"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\resamp2_crcf_synthesizer_execute`](../../docs/core_catalog/bindings/audio.lm2#L22308)

  Execute resampler as half-band synthesis filterbank on a pair of input samples. The low- and high-pass input samples are provided by \(x_0\) and \(x_1\), respectively. The sequential time-domain output samples are stored in \(y_0\) and \(y_1\).

  **Call shape [`resamp2_crcf_synthesizer_execute`](../../docs/core_catalog/bindings/audio.lm2#L22308):**

  ```lm2
  audio.dsp\liquid_dsp\resamp2_crcf_synthesizer_execute(input__q input__x input__y)
  ```

  **C implementation:** [resamp2.proto.c:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp2.proto.c&lang=en#line-321)

  Source: [liquid.h:4838](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4838) · [LMX adapter: audio.lm2:22280](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22280) · [liquid.h:4871](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4871) · [LMX adapter: audio.lm2:22280](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22280)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_7c41b5e64b0a471a).

  <a id="reading-method-capi_7c41b5e64b0a471a"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\resamp2_rrrf_analyzer_execute`](../../docs/core_catalog/bindings/audio.lm2#L22397)

  Execute resampler as half-band analysis filterbank on a pair of sequential time-domain input samples. The decimated outputs of the low- and high-pass equivalent filters are stored in \(y_0\) and \(y_1\), respectively.

  **Call shape [`resamp2_rrrf_analyzer_execute`](../../docs/core_catalog/bindings/audio.lm2#L22397):**

  ```lm2
  audio.dsp\liquid_dsp\resamp2_rrrf_analyzer_execute(input__q input__x input__y)
  ```

  **C implementation:** [resamp2.proto.c:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp2.proto.c&lang=en#line-294)

  Source: [liquid.h:4827](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4827) · [LMX adapter: audio.lm2:22387](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22387) · [liquid.h:4866](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4866) · [LMX adapter: audio.lm2:22387](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22387)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4eeef646169da3a5).

  <a id="reading-method-capi_4eeef646169da3a5"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\resamp2_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L28699)

  Copy object including all internal objects and state

  **Call shape [`resamp2_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L28699):**

  ```lm2
  audio.dsp\liquid_dsp\resamp2_rrrf_copy(input__q)
  ```

  **C implementation:** [resamp2.proto.c:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp2.proto.c&lang=en#line-159)

  Source: [liquid.h:4788](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4788) · [LMX adapter: audio.lm2:28693](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28693) · [liquid.h:4866](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4866) · [LMX adapter: audio.lm2:28693](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28693)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2089434fd5cadb57).

  <a id="reading-method-capi_2089434fd5cadb57"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\resamp2_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L24493)

  Create half-band resampler from design prototype.

  **Call shape [`resamp2_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L24493):**

  ```lm2
  audio.dsp\liquid_dsp\resamp2_rrrf_create(input__m input__f0 input__as)
  ```

  **C implementation:** [resamp2.proto.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp2.proto.c&lang=en#line-55)

  Source: [liquid.h:4770](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4770) · [LMX adapter: audio.lm2:24484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24484) · [liquid.h:4866](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4866) · [LMX adapter: audio.lm2:24484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24484)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_66459b230b87072e).

  <a id="reading-method-capi_66459b230b87072e"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\resamp2_rrrf_decim_execute`](../../docs/core_catalog/bindings/audio.lm2#L22405)

  Execute resampler as half-band decimator on a pair of sequential time-domain input samples.

  **Call shape [`resamp2_rrrf_decim_execute`](../../docs/core_catalog/bindings/audio.lm2#L22405):**

  ```lm2
  audio.dsp\liquid_dsp\resamp2_rrrf_decim_execute(input__q input__x input__y)
  ```

  **C implementation:** [resamp2.proto.c:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp2.proto.c&lang=en#line-349)

  Source: [liquid.h:4849](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4849) · [LMX adapter: audio.lm2:22387](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22387) · [liquid.h:4866](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4866) · [LMX adapter: audio.lm2:22387](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22387)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_82d98aff075d4910).

  <a id="reading-method-capi_82d98aff075d4910"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\resamp2_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L28709)

  Destroy resampler, freeing all internally-allocated memory

  **Call shape [`resamp2_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L28709):**

  ```lm2
  audio.dsp\liquid_dsp\resamp2_rrrf_destroy(input__q)
  ```

  **C implementation:** [resamp2.proto.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp2.proto.c&lang=en#line-187)

  Source: [liquid.h:4791](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4791) · [LMX adapter: audio.lm2:28703](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28703) · [liquid.h:4866](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4866) · [LMX adapter: audio.lm2:28703](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28703)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ab6233c324f8816d).

  <a id="reading-method-capi_ab6233c324f8816d"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\resamp2_rrrf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L28731)

  Get resampler filter delay (semi-length m)

  **Call shape [`resamp2_rrrf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L28731):**

  ```lm2
  audio.dsp\liquid_dsp\resamp2_rrrf_get_delay(input__q)
  ```

  **C implementation:** [resamp2.proto.c:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp2.proto.c&lang=en#line-224)

  Source: [liquid.h:4800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4800) · [LMX adapter: audio.lm2:28725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28725) · [liquid.h:4866](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4866) · [LMX adapter: audio.lm2:28725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28725)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_42ed6e4bb798cd6c).

  <a id="reading-method-capi_42ed6e4bb798cd6c"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\resamp2_rrrf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L22382)

  Get output scaling for resampler

  **Call shape [`resamp2_rrrf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L22382):**

  ```lm2
  audio.dsp\liquid_dsp\resamp2_rrrf_get_scale(input__q input__scale)
  ```

  **C implementation:** [resamp2.proto.c:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp2.proto.c&lang=en#line-238)

  Source: [liquid.h:4809](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4809) · [LMX adapter: audio.lm2:22374](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22374) · [liquid.h:4866](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4866) · [LMX adapter: audio.lm2:22374](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22374)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b5506b295954b91f).

  <a id="reading-method-capi_b5506b295954b91f"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\resamp2_rrrf_interp_execute`](../../docs/core_catalog/bindings/audio.lm2#L22352)

  Execute resampler as half-band interpolator on a single input sample

  **Call shape [`resamp2_rrrf_interp_execute`](../../docs/core_catalog/bindings/audio.lm2#L22352):**

  ```lm2
  audio.dsp\liquid_dsp\resamp2_rrrf_interp_execute(input__q input__x input__y)
  ```

  **C implementation:** [resamp2.proto.c:375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp2.proto.c&lang=en#line-375)

  Source: [liquid.h:4858](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4858) · [LMX adapter: audio.lm2:22342](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22342) · [liquid.h:4866](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4866) · [LMX adapter: audio.lm2:22342](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22342)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f8a8b0c5383a4824).

  <a id="reading-method-capi_f8a8b0c5383a4824"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\resamp2_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L28715)

  print resampler object's internals to stdout

  **Call shape [`resamp2_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L28715):**

  ```lm2
  audio.dsp\liquid_dsp\resamp2_rrrf_print(input__q)
  ```

  **C implementation:** [resamp2.proto.c:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp2.proto.c&lang=en#line-206)

  Source: [liquid.h:4794](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4794) · [LMX adapter: audio.lm2:28703](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28703) · [liquid.h:4866](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4866) · [LMX adapter: audio.lm2:28703](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28703)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a689c3edd5fca994).

  <a id="reading-method-capi_a689c3edd5fca994"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\resamp2_rrrf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L22431)

  Re-create half-band resampler with new properties

  **Call shape [`resamp2_rrrf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L22431):**

  ```lm2
  audio.dsp\liquid_dsp\resamp2_rrrf_recreate(input__q input__m input__f0 input__as)
  ```

  **C implementation:** [resamp2.proto.c:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp2.proto.c&lang=en#line-118)

  Source: [liquid.h:4778](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4778) · [LMX adapter: audio.lm2:22420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22420) · [liquid.h:4866](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4866) · [LMX adapter: audio.lm2:22420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22420)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f8913475d05c59cc).

  <a id="reading-method-capi_f8913475d05c59cc"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\resamp2_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L28721)

  Reset internal buffer

  **Call shape [`resamp2_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L28721):**

  ```lm2
  audio.dsp\liquid_dsp\resamp2_rrrf_reset(input__q)
  ```

  **C implementation:** [resamp2.proto.c:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp2.proto.c&lang=en#line-214)

  Source: [liquid.h:4797](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4797) · [LMX adapter: audio.lm2:28703](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28703) · [liquid.h:4866](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4866) · [LMX adapter: audio.lm2:28703](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28703)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0cdb89ebeb8323d9).

  <a id="reading-method-capi_0cdb89ebeb8323d9"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\resamp2_rrrf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L22337)

  Get output scaling for resampler

  **Call shape [`resamp2_rrrf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L22337):**

  ```lm2
  audio.dsp\liquid_dsp\resamp2_rrrf_set_scale(input__q input__scale)
  ```

  **C implementation:** [resamp2.proto.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp2.proto.c&lang=en#line-230)

  Source: [liquid.h:4803](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4803) · [LMX adapter: audio.lm2:22329](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22329) · [liquid.h:4866](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4866) · [LMX adapter: audio.lm2:22329](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22329)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a843513ceed63fbd).

  <a id="reading-method-capi_a843513ceed63fbd"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\resamp2_rrrf_synthesizer_execute`](../../docs/core_catalog/bindings/audio.lm2#L22415)

  Execute resampler as half-band synthesis filterbank on a pair of input samples. The low- and high-pass input samples are provided by \(x_0\) and \(x_1\), respectively. The sequential time-domain output samples are stored in \(y_0\) and \(y_1\).

  **Call shape [`resamp2_rrrf_synthesizer_execute`](../../docs/core_catalog/bindings/audio.lm2#L22415):**

  ```lm2
  audio.dsp\liquid_dsp\resamp2_rrrf_synthesizer_execute(input__q input__x input__y)
  ```

  **C implementation:** [resamp2.proto.c:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp2.proto.c&lang=en#line-321)

  Source: [liquid.h:4838](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4838) · [LMX adapter: audio.lm2:22387](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22387) · [liquid.h:4866](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4866) · [LMX adapter: audio.lm2:22387](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22387)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5185827f50c4ba21).

  <a id="reading-method-capi_5185827f50c4ba21"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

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

- [`audio.dsp\resamp_cccf_adjust_rate`](../../docs/core_catalog/bindings/audio.lm2#L22456)

  adjust rate of arbitrary resampler

  **Call shape [`resamp_cccf_adjust_rate`](../../docs/core_catalog/bindings/audio.lm2#L22456):**

  ```lm2
  audio.dsp\liquid_dsp\resamp_cccf_adjust_rate(input__q input__gamma)
  ```

  **C implementation:** [resamp.fixed.proto.c:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=en#line-221)

  Source: [liquid.h:5139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5139) · [LMX adapter: audio.lm2:22448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22448) · [liquid.h:5202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5202) · [LMX adapter: audio.lm2:22448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22448)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4c5fc36f63227700).

  <a id="reading-method-capi_4c5fc36f63227700"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\resamp_cccf_adjust_timing_phase`](../../docs/core_catalog/bindings/audio.lm2#L22444)

  Adjust resampling timing phase

  **Call shape [`resamp_cccf_adjust_timing_phase`](../../docs/core_catalog/bindings/audio.lm2#L22444):**

  ```lm2
  audio.dsp\liquid_dsp\resamp_cccf_adjust_timing_phase(input__q input__delta)
  ```

  **C implementation:** [resamp.fixed.proto.c:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=en#line-252)

  Source: [liquid.h:5151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5151) · [LMX adapter: audio.lm2:22436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22436) · [liquid.h:5202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5202) · [LMX adapter: audio.lm2:22436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22436)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5976ded1c9291fe2).

  <a id="reading-method-capi_5976ded1c9291fe2"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\resamp_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L28743)

  Copy object including all internal objects and state

  **Call shape [`resamp_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L28743):**

  ```lm2
  audio.dsp\liquid_dsp\resamp_cccf_copy(input__q)
  ```

  **C implementation:** [resamp.fixed.proto.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=en#line-139)

  Source: [liquid.h:5103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5103) · [LMX adapter: audio.lm2:28736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28736) · [liquid.h:5202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5202) · [LMX adapter: audio.lm2:28736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28736)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a88bac2c04b2b17a).

  <a id="reading-method-capi_a88bac2c04b2b17a"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\resamp_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L14152)

  Create arbitrary resampler object from filter prototype

  **Call shape [`resamp_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L14152):**

  ```lm2
  audio.dsp\liquid_dsp\resamp_cccf_create(input__rate input__m input__fc input__as input__npfb)
  ```

  **C implementation:** [resamp.fixed.proto.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=en#line-54)

  Source: [liquid.h:5079](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5079) · [LMX adapter: audio.lm2:14139](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14139) · [liquid.h:5202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5202) · [LMX adapter: audio.lm2:14139](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14139)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1e0b4d2d8a0788c6).

  <a id="reading-method-capi_1e0b4d2d8a0788c6"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\resamp_cccf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L8138)

  Create arbitrary resampler object with a specified input resampling rate and default parameters. This is a simplified method to provide a basic resampler with a baseline set of parameters, abstracting away some of the complexities with the filterbank design. The default parameters are m = 7 (filter semi-length), fc = min(0.49,_rate/2) (filter cutoff frequency), as = 60 dB (filter stop-band attenuation), and npfb = 64 (number of filters in the bank).

  **Call shape [`resamp_cccf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L8138):**

  ```lm2
  audio.dsp\liquid_dsp\resamp_cccf_create_default(input__rate)
  ```

  **C implementation:** [resamp.fixed.proto.c:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=en#line-122)

  Source: [liquid.h:5091](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5091) · [LMX adapter: audio.lm2:8129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8129) · [liquid.h:5202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5202) · [LMX adapter: audio.lm2:8129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8129)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9b5cba5a27075ff2).

  <a id="reading-method-capi_9b5cba5a27075ff2"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\resamp_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L28765)

  Destroy arbitrary resampler object, freeing all internal memory

  **Call shape [`resamp_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L28765):**

  ```lm2
  audio.dsp\liquid_dsp\resamp_cccf_destroy(input__q)
  ```

  **C implementation:** [resamp.fixed.proto.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=en#line-157)

  Source: [liquid.h:5106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5106) · [LMX adapter: audio.lm2:28758](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28758) · [liquid.h:5202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5202) · [LMX adapter: audio.lm2:28758](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28758)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_009ca1361c7cc9a2).

  <a id="reading-method-capi_009ca1361c7cc9a2"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\resamp_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L22511)

  Execute arbitrary resampler on a single input sample and store the resulting samples in the output array. The number of output samples depends upon the resampling rate but will be at most \( \lceil{ r \rceil} \) samples.

  **Call shape [`resamp_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L22511):**

  ```lm2
  audio.dsp\liquid_dsp\resamp_cccf_execute(input__q input__x input__y input__num_written)
  ```

  **C implementation:** [resamp.fixed.proto.c:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=en#line-287)

  Source: [liquid.h:5164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5164) · [LMX adapter: audio.lm2:22498](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22498) · [liquid.h:5202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5202) · [LMX adapter: audio.lm2:22498](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22498)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_582b3b81d0fee0ca).

  <a id="reading-method-capi_582b3b81d0fee0ca"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\resamp_cccf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L22545)

  Execute arbitrary resampler on a block of input samples and store the resulting samples in the output array. The number of output samples depends upon the resampling rate and the number of input samples but will be at most \( \lceil{ r n_x \rceil} \) samples.

  **Call shape [`resamp_cccf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L22545):**

  ```lm2
  audio.dsp\liquid_dsp\resamp_cccf_execute_block(input__q input__x input__nx input__y input__ny)
  ```

  **C implementation:** [resamp.fixed.proto.c:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=en#line-318)

  Source: [liquid.h:5177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5177) · [LMX adapter: audio.lm2:22529](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22529) · [liquid.h:5202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5202) · [LMX adapter: audio.lm2:22529](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22529)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_673bd2eb30a2c598).

  <a id="reading-method-capi_673bd2eb30a2c598"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\resamp_cccf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L28790)

  Get resampler delay (filter semi-length \(m\))

  **Call shape [`resamp_cccf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L28790):**

  ```lm2
  audio.dsp\liquid_dsp\resamp_cccf_get_delay(input__q)
  ```

  **C implementation:** [resamp.fixed.proto.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=en#line-187)

  Source: [liquid.h:5115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5115) · [LMX adapter: audio.lm2:28783](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28783) · [liquid.h:5202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5202) · [LMX adapter: audio.lm2:28783](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28783)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_de37b32a1fd8bda6).

  <a id="reading-method-capi_de37b32a1fd8bda6"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\resamp_cccf_get_num_output`](../../docs/core_catalog/bindings/audio.lm2#L22558)

  Get the number of output samples given current state and input buffer size.

  **Call shape [`resamp_cccf_get_num_output`](../../docs/core_catalog/bindings/audio.lm2#L22558):**

  ```lm2
  audio.dsp\liquid_dsp\resamp_cccf_get_num_output(input__q input__num_input)
  ```

  **C implementation:** [resamp.fixed.proto.c:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=en#line-266)

  Source: [liquid.h:5157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5157) · [LMX adapter: audio.lm2:22550](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22550) · [liquid.h:5202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5202) · [LMX adapter: audio.lm2:22550](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22550)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a0b33956dc1e9aff).

  <a id="reading-method-capi_a0b33956dc1e9aff"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\resamp_cccf_get_rate`](../../docs/core_catalog/bindings/audio.lm2#L28754)

  Get rate of arbitrary resampler

  **Call shape [`resamp_cccf_get_rate`](../../docs/core_catalog/bindings/audio.lm2#L28754):**

  ```lm2
  audio.dsp\liquid_dsp\resamp_cccf_get_rate(input__q)
  ```

  <a id="worked-capi_ae45ddcc29bdf093"></a>
  **LMX example · `resamp_cccf_get_rate`**

  Measure how far the result of `resamp_cccf_get_rate` lies from `reference`.

  ```lm2
  float:
      observed := audio.dsp\liquid_dsp\resamp_cccf_get_rate(_q)
      difference := observed - reference
  ```

  The sign gives the direction. For 2.5 and 2 the difference is 0.5.

  **C implementation:** [resamp.fixed.proto.c:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=en#line-215)

  Source: [liquid.h:5136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5136) · [LMX adapter: audio.lm2:28747](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28747) · [liquid.h:5202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5202) · [LMX adapter: audio.lm2:28747](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28747)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ae45ddcc29bdf093).

  <a id="reading-method-capi_ae45ddcc29bdf093"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\resamp_cccf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L22524)

  Get output scaling for resampler

  **Call shape [`resamp_cccf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L22524):**

  ```lm2
  audio.dsp\liquid_dsp\resamp_cccf_get_scale(input__q input__scale)
  ```

  Source: [liquid.h:5124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5124) · [LMX adapter: audio.lm2:22516](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22516) · [liquid.h:5202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5202) · [LMX adapter: audio.lm2:22516](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22516)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d91f8fe106895be7).

  <a id="reading-method-capi_d91f8fe106895be7"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\resamp_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L28772)

  Print resamp object internals to stdout

  **Call shape [`resamp_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L28772):**

  ```lm2
  audio.dsp\liquid_dsp\resamp_cccf_print(input__q)
  ```

  **C implementation:** [resamp.fixed.proto.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=en#line-169)

  Source: [liquid.h:5109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5109) · [LMX adapter: audio.lm2:28758](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28758) · [liquid.h:5202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5202) · [LMX adapter: audio.lm2:28758](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28758)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a3f1f1fe52e1a7f3).

  <a id="reading-method-capi_a3f1f1fe52e1a7f3"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\resamp_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L28779)

  Reset resamp object internals

  **Call shape [`resamp_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L28779):**

  ```lm2
  audio.dsp\liquid_dsp\resamp_cccf_reset(input__q)
  ```

  **C implementation:** [resamp.fixed.proto.c:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=en#line-177)

  Source: [liquid.h:5112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5112) · [LMX adapter: audio.lm2:28758](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28758) · [liquid.h:5202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5202) · [LMX adapter: audio.lm2:28758](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28758)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_069887abf984c516).

  <a id="reading-method-capi_069887abf984c516"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\resamp_cccf_set_rate`](../../docs/core_catalog/bindings/audio.lm2#L22468)

  Set rate of arbitrary resampler

  **Call shape [`resamp_cccf_set_rate`](../../docs/core_catalog/bindings/audio.lm2#L22468):**

  ```lm2
  audio.dsp\liquid_dsp\resamp_cccf_set_rate(input__q input__rate)
  ```

  **C implementation:** [resamp.fixed.proto.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=en#line-195)

  Source: [liquid.h:5130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5130) · [LMX adapter: audio.lm2:22460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22460) · [liquid.h:5202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5202) · [LMX adapter: audio.lm2:22460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22460)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4c5321d30fef0706).

  <a id="reading-method-capi_4c5321d30fef0706"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\resamp_cccf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L22493)

  Set output scaling for resampler

  **Call shape [`resamp_cccf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L22493):**

  ```lm2
  audio.dsp\liquid_dsp\resamp_cccf_set_scale(input__q input__scale)
  ```

  Source: [liquid.h:5118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5118) · [LMX adapter: audio.lm2:22485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22485) · [liquid.h:5202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5202) · [LMX adapter: audio.lm2:22485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22485)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0d6381a2b45ac2f5).

  <a id="reading-method-capi_0d6381a2b45ac2f5"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\resamp_cccf_set_timing_phase`](../../docs/core_catalog/bindings/audio.lm2#L22480)

  Set resampling timing phase

  **Call shape [`resamp_cccf_set_timing_phase`](../../docs/core_catalog/bindings/audio.lm2#L22480):**

  ```lm2
  audio.dsp\liquid_dsp\resamp_cccf_set_timing_phase(input__q input__tau)
  ```

  **C implementation:** [resamp.fixed.proto.c:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=en#line-235)

  Source: [liquid.h:5145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5145) · [LMX adapter: audio.lm2:22472](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22472) · [liquid.h:5202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5202) · [LMX adapter: audio.lm2:22472](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22472)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_937f67eb7381a399).

  <a id="reading-method-capi_937f67eb7381a399"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\resamp_crcf_adjust_rate`](../../docs/core_catalog/bindings/audio.lm2#L22583)

  adjust rate of arbitrary resampler

  **Call shape [`resamp_crcf_adjust_rate`](../../docs/core_catalog/bindings/audio.lm2#L22583):**

  ```lm2
  audio.dsp\liquid_dsp\resamp_crcf_adjust_rate(input__q input__gamma)
  ```

  **C implementation:** [resamp.fixed.proto.c:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=en#line-221)

  Source: [liquid.h:5139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5139) · [LMX adapter: audio.lm2:22575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22575) · [liquid.h:5197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5197) · [LMX adapter: audio.lm2:22575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22575)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_10cf3a05a8a29fe9).

  <a id="reading-method-capi_10cf3a05a8a29fe9"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\resamp_crcf_adjust_timing_phase`](../../docs/core_catalog/bindings/audio.lm2#L22571)

  Adjust resampling timing phase

  **Call shape [`resamp_crcf_adjust_timing_phase`](../../docs/core_catalog/bindings/audio.lm2#L22571):**

  ```lm2
  audio.dsp\liquid_dsp\resamp_crcf_adjust_timing_phase(input__q input__delta)
  ```

  **C implementation:** [resamp.fixed.proto.c:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=en#line-252)

  Source: [liquid.h:5151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5151) · [LMX adapter: audio.lm2:22563](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22563) · [liquid.h:5197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5197) · [LMX adapter: audio.lm2:22563](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22563)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_cd9aff2d1424a582).

  <a id="reading-method-capi_cd9aff2d1424a582"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\resamp_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L28802)

  Copy object including all internal objects and state

  **Call shape [`resamp_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L28802):**

  ```lm2
  audio.dsp\liquid_dsp\resamp_crcf_copy(input__q)
  ```

  **C implementation:** [resamp.fixed.proto.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=en#line-139)

  Source: [liquid.h:5103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5103) · [LMX adapter: audio.lm2:28795](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28795) · [liquid.h:5197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5197) · [LMX adapter: audio.lm2:28795](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28795)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a3be3ac248f79a50).

  <a id="reading-method-capi_a3be3ac248f79a50"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\resamp_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L14169)

  Create arbitrary resampler object from filter prototype

  **Call shape [`resamp_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L14169):**

  ```lm2
  audio.dsp\liquid_dsp\resamp_crcf_create(input__rate input__m input__fc input__as input__npfb)
  ```

  **C implementation:** [resamp.fixed.proto.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=en#line-54)

  Source: [liquid.h:5079](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5079) · [LMX adapter: audio.lm2:14156](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14156) · [liquid.h:5197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5197) · [LMX adapter: audio.lm2:14156](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14156)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5f2f17dc819108ce).

  <a id="reading-method-capi_5f2f17dc819108ce"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\resamp_crcf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L8151)

  Create arbitrary resampler object with a specified input resampling rate and default parameters. This is a simplified method to provide a basic resampler with a baseline set of parameters, abstracting away some of the complexities with the filterbank design. The default parameters are m = 7 (filter semi-length), fc = min(0.49,_rate/2) (filter cutoff frequency), as = 60 dB (filter stop-band attenuation), and npfb = 64 (number of filters in the bank).

  **Call shape [`resamp_crcf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L8151):**

  ```lm2
  audio.dsp\liquid_dsp\resamp_crcf_create_default(input__rate)
  ```

  **C implementation:** [resamp.fixed.proto.c:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=en#line-122)

  Source: [liquid.h:5091](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5091) · [LMX adapter: audio.lm2:8142](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8142) · [liquid.h:5197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5197) · [LMX adapter: audio.lm2:8142](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8142)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_67480e6a7e73e5e9).

  <a id="reading-method-capi_67480e6a7e73e5e9"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\resamp_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L28824)

  Destroy arbitrary resampler object, freeing all internal memory

  **Call shape [`resamp_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L28824):**

  ```lm2
  audio.dsp\liquid_dsp\resamp_crcf_destroy(input__q)
  ```

  **C implementation:** [resamp.fixed.proto.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=en#line-157)

  Source: [liquid.h:5106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5106) · [LMX adapter: audio.lm2:28817](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28817) · [liquid.h:5197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5197) · [LMX adapter: audio.lm2:28817](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28817)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3d4d0826147c3597).

  <a id="reading-method-capi_3d4d0826147c3597"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\resamp_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L22637)

  Execute arbitrary resampler on a single input sample and store the resulting samples in the output array. The number of output samples depends upon the resampling rate but will be at most \( \lceil{ r \rceil} \) samples.

  **Call shape [`resamp_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L22637):**

  ```lm2
  audio.dsp\liquid_dsp\resamp_crcf_execute(input__q input__x input__y input__num_written)
  ```

  **C implementation:** [resamp.fixed.proto.c:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=en#line-287)

  Source: [liquid.h:5164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5164) · [LMX adapter: audio.lm2:22624](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22624) · [liquid.h:5197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5197) · [LMX adapter: audio.lm2:22624](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22624)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0c22abdace9f5a67).

  <a id="reading-method-capi_0c22abdace9f5a67"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\resamp_crcf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L22671)

  Execute arbitrary resampler on a block of input samples and store the resulting samples in the output array. The number of output samples depends upon the resampling rate and the number of input samples but will be at most \( \lceil{ r n_x \rceil} \) samples.

  **Call shape [`resamp_crcf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L22671):**

  ```lm2
  audio.dsp\liquid_dsp\resamp_crcf_execute_block(input__q input__x input__nx input__y input__ny)
  ```

  **C implementation:** [resamp.fixed.proto.c:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=en#line-318)

  Source: [liquid.h:5177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5177) · [LMX adapter: audio.lm2:22655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22655) · [liquid.h:5197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5197) · [LMX adapter: audio.lm2:22655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22655)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0bb0343e563f0e9e).

  <a id="reading-method-capi_0bb0343e563f0e9e"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\resamp_crcf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L28849)

  Get resampler delay (filter semi-length \(m\))

  **Call shape [`resamp_crcf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L28849):**

  ```lm2
  audio.dsp\liquid_dsp\resamp_crcf_get_delay(input__q)
  ```

  **C implementation:** [resamp.fixed.proto.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=en#line-187)

  Source: [liquid.h:5115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5115) · [LMX adapter: audio.lm2:28842](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28842) · [liquid.h:5197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5197) · [LMX adapter: audio.lm2:28842](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28842)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c6f624ac8bd76dc5).

  <a id="reading-method-capi_c6f624ac8bd76dc5"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\resamp_crcf_get_num_output`](../../docs/core_catalog/bindings/audio.lm2#L22684)

  Get the number of output samples given current state and input buffer size.

  **Call shape [`resamp_crcf_get_num_output`](../../docs/core_catalog/bindings/audio.lm2#L22684):**

  ```lm2
  audio.dsp\liquid_dsp\resamp_crcf_get_num_output(input__q input__num_input)
  ```

  **C implementation:** [resamp.fixed.proto.c:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=en#line-266)

  Source: [liquid.h:5157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5157) · [LMX adapter: audio.lm2:22676](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22676) · [liquid.h:5197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5197) · [LMX adapter: audio.lm2:22676](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22676)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e404025ac65f63df).

  <a id="reading-method-capi_e404025ac65f63df"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\resamp_crcf_get_rate`](../../docs/core_catalog/bindings/audio.lm2#L28813)

  Get rate of arbitrary resampler

  **Call shape [`resamp_crcf_get_rate`](../../docs/core_catalog/bindings/audio.lm2#L28813):**

  ```lm2
  audio.dsp\liquid_dsp\resamp_crcf_get_rate(input__q)
  ```

  **C implementation:** [resamp.fixed.proto.c:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=en#line-215)

  Source: [liquid.h:5136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5136) · [LMX adapter: audio.lm2:28806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28806) · [liquid.h:5197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5197) · [LMX adapter: audio.lm2:28806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28806)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9273b8216ed0bf85).

  <a id="reading-method-capi_9273b8216ed0bf85"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\resamp_crcf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L22650)

  Get output scaling for resampler

  **Call shape [`resamp_crcf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L22650):**

  ```lm2
  audio.dsp\liquid_dsp\resamp_crcf_get_scale(input__q input__scale)
  ```

  Source: [liquid.h:5124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5124) · [LMX adapter: audio.lm2:22642](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22642) · [liquid.h:5197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5197) · [LMX adapter: audio.lm2:22642](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22642)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_56529b48446f92e8).

  <a id="reading-method-capi_56529b48446f92e8"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\resamp_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L28831)

  Print resamp object internals to stdout

  **Call shape [`resamp_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L28831):**

  ```lm2
  audio.dsp\liquid_dsp\resamp_crcf_print(input__q)
  ```

  **C implementation:** [resamp.fixed.proto.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=en#line-169)

  Source: [liquid.h:5109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5109) · [LMX adapter: audio.lm2:28817](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28817) · [liquid.h:5197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5197) · [LMX adapter: audio.lm2:28817](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28817)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9be639d15d9aa312).

  <a id="reading-method-capi_9be639d15d9aa312"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\resamp_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L28838)

  Reset resamp object internals

  **Call shape [`resamp_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L28838):**

  ```lm2
  audio.dsp\liquid_dsp\resamp_crcf_reset(input__q)
  ```

  **C implementation:** [resamp.fixed.proto.c:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=en#line-177)

  Source: [liquid.h:5112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5112) · [LMX adapter: audio.lm2:28817](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28817) · [liquid.h:5197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5197) · [LMX adapter: audio.lm2:28817](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28817)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9e6a33a61b23d8df).

  <a id="reading-method-capi_9e6a33a61b23d8df"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\resamp_crcf_set_rate`](../../docs/core_catalog/bindings/audio.lm2#L22595)

  Set rate of arbitrary resampler

  **Call shape [`resamp_crcf_set_rate`](../../docs/core_catalog/bindings/audio.lm2#L22595):**

  ```lm2
  audio.dsp\liquid_dsp\resamp_crcf_set_rate(input__q input__rate)
  ```

  **C implementation:** [resamp.fixed.proto.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=en#line-195)

  Source: [liquid.h:5130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5130) · [LMX adapter: audio.lm2:22587](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22587) · [liquid.h:5197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5197) · [LMX adapter: audio.lm2:22587](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22587)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_fc5793545dbf8719).

  <a id="reading-method-capi_fc5793545dbf8719"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\resamp_crcf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L22607)

  Set output scaling for resampler

  **Call shape [`resamp_crcf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L22607):**

  ```lm2
  audio.dsp\liquid_dsp\resamp_crcf_set_scale(input__q input__scale)
  ```

  Source: [liquid.h:5118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5118) · [LMX adapter: audio.lm2:22599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22599) · [liquid.h:5197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5197) · [LMX adapter: audio.lm2:22599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22599)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6d84e3a845a89c85).

  <a id="reading-method-capi_6d84e3a845a89c85"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\resamp_crcf_set_timing_phase`](../../docs/core_catalog/bindings/audio.lm2#L22619)

  Set resampling timing phase

  **Call shape [`resamp_crcf_set_timing_phase`](../../docs/core_catalog/bindings/audio.lm2#L22619):**

  ```lm2
  audio.dsp\liquid_dsp\resamp_crcf_set_timing_phase(input__q input__tau)
  ```

  **C implementation:** [resamp.fixed.proto.c:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=en#line-235)

  Source: [liquid.h:5145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5145) · [LMX adapter: audio.lm2:22611](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22611) · [liquid.h:5197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5197) · [LMX adapter: audio.lm2:22611](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22611)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f7cfe1e2b69f98dc).

  <a id="reading-method-capi_f7cfe1e2b69f98dc"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\resamp_rrrf_adjust_rate`](../../docs/core_catalog/bindings/audio.lm2#L22709)

  adjust rate of arbitrary resampler

  **Call shape [`resamp_rrrf_adjust_rate`](../../docs/core_catalog/bindings/audio.lm2#L22709):**

  ```lm2
  audio.dsp\liquid_dsp\resamp_rrrf_adjust_rate(input__q input__gamma)
  ```

  **C implementation:** [resamp.fixed.proto.c:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=en#line-221)

  Source: [liquid.h:5139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5139) · [LMX adapter: audio.lm2:22701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22701) · [liquid.h:5192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5192) · [LMX adapter: audio.lm2:22701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22701)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9d7da12e14e9e22f).

  <a id="reading-method-capi_9d7da12e14e9e22f"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\resamp_rrrf_adjust_timing_phase`](../../docs/core_catalog/bindings/audio.lm2#L22697)

  Adjust resampling timing phase

  **Call shape [`resamp_rrrf_adjust_timing_phase`](../../docs/core_catalog/bindings/audio.lm2#L22697):**

  ```lm2
  audio.dsp\liquid_dsp\resamp_rrrf_adjust_timing_phase(input__q input__delta)
  ```

  **C implementation:** [resamp.fixed.proto.c:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=en#line-252)

  Source: [liquid.h:5151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5151) · [LMX adapter: audio.lm2:22689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22689) · [liquid.h:5192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5192) · [LMX adapter: audio.lm2:22689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22689)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_7175414c678754db).

  <a id="reading-method-capi_7175414c678754db"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\resamp_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L28861)

  Copy object including all internal objects and state

  **Call shape [`resamp_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L28861):**

  ```lm2
  audio.dsp\liquid_dsp\resamp_rrrf_copy(input__q)
  ```

  **C implementation:** [resamp.fixed.proto.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=en#line-139)

  Source: [liquid.h:5103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5103) · [LMX adapter: audio.lm2:28854](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28854) · [liquid.h:5192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5192) · [LMX adapter: audio.lm2:28854](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28854)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_be6a2aed445b72a8).

  <a id="reading-method-capi_be6a2aed445b72a8"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\resamp_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L14186)

  Create arbitrary resampler object from filter prototype

  **Call shape [`resamp_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L14186):**

  ```lm2
  audio.dsp\liquid_dsp\resamp_rrrf_create(input__rate input__m input__fc input__as input__npfb)
  ```

  **C implementation:** [resamp.fixed.proto.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=en#line-54)

  Source: [liquid.h:5079](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5079) · [LMX adapter: audio.lm2:14173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14173) · [liquid.h:5192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5192) · [LMX adapter: audio.lm2:14173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14173)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_20b62bcbd36668ac).

  <a id="reading-method-capi_20b62bcbd36668ac"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\resamp_rrrf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L8164)

  Create arbitrary resampler object with a specified input resampling rate and default parameters. This is a simplified method to provide a basic resampler with a baseline set of parameters, abstracting away some of the complexities with the filterbank design. The default parameters are m = 7 (filter semi-length), fc = min(0.49,_rate/2) (filter cutoff frequency), as = 60 dB (filter stop-band attenuation), and npfb = 64 (number of filters in the bank).

  **Call shape [`resamp_rrrf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L8164):**

  ```lm2
  audio.dsp\liquid_dsp\resamp_rrrf_create_default(input__rate)
  ```

  **C implementation:** [resamp.fixed.proto.c:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=en#line-122)

  Source: [liquid.h:5091](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5091) · [LMX adapter: audio.lm2:8155](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8155) · [liquid.h:5192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5192) · [LMX adapter: audio.lm2:8155](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8155)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d49a402293178ff7).

  <a id="reading-method-capi_d49a402293178ff7"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\resamp_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L28883)

  Destroy arbitrary resampler object, freeing all internal memory

  **Call shape [`resamp_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L28883):**

  ```lm2
  audio.dsp\liquid_dsp\resamp_rrrf_destroy(input__q)
  ```

  **C implementation:** [resamp.fixed.proto.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=en#line-157)

  Source: [liquid.h:5106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5106) · [LMX adapter: audio.lm2:28876](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28876) · [liquid.h:5192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5192) · [LMX adapter: audio.lm2:28876](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28876)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6337e23185cdf1ea).

  <a id="reading-method-capi_6337e23185cdf1ea"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\resamp_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L22763)

  Execute arbitrary resampler on a single input sample and store the resulting samples in the output array. The number of output samples depends upon the resampling rate but will be at most \( \lceil{ r \rceil} \) samples.

  **Call shape [`resamp_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L22763):**

  ```lm2
  audio.dsp\liquid_dsp\resamp_rrrf_execute(input__q input__x input__y input__num_written)
  ```

  **C implementation:** [resamp.fixed.proto.c:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=en#line-287)

  Source: [liquid.h:5164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5164) · [LMX adapter: audio.lm2:22750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22750) · [liquid.h:5192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5192) · [LMX adapter: audio.lm2:22750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22750)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f3022c6cef289d72).

  <a id="reading-method-capi_f3022c6cef289d72"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\resamp_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L22797)

  Execute arbitrary resampler on a block of input samples and store the resulting samples in the output array. The number of output samples depends upon the resampling rate and the number of input samples but will be at most \( \lceil{ r n_x \rceil} \) samples.

  **Call shape [`resamp_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L22797):**

  ```lm2
  audio.dsp\liquid_dsp\resamp_rrrf_execute_block(input__q input__x input__nx input__y input__ny)
  ```

  **C implementation:** [resamp.fixed.proto.c:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=en#line-318)

  Source: [liquid.h:5177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5177) · [LMX adapter: audio.lm2:22781](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22781) · [liquid.h:5192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5192) · [LMX adapter: audio.lm2:22781](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22781)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a35bc2f4937db49c).

  <a id="reading-method-capi_a35bc2f4937db49c"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\resamp_rrrf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L28908)

  Get resampler delay (filter semi-length \(m\))

  **Call shape [`resamp_rrrf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L28908):**

  ```lm2
  audio.dsp\liquid_dsp\resamp_rrrf_get_delay(input__q)
  ```

  **C implementation:** [resamp.fixed.proto.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=en#line-187)

  Source: [liquid.h:5115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5115) · [LMX adapter: audio.lm2:28901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28901) · [liquid.h:5192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5192) · [LMX adapter: audio.lm2:28901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28901)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_fa6d63b4c32369a8).

  <a id="reading-method-capi_fa6d63b4c32369a8"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\resamp_rrrf_get_num_output`](../../docs/core_catalog/bindings/audio.lm2#L22810)

  Get the number of output samples given current state and input buffer size.

  **Call shape [`resamp_rrrf_get_num_output`](../../docs/core_catalog/bindings/audio.lm2#L22810):**

  ```lm2
  audio.dsp\liquid_dsp\resamp_rrrf_get_num_output(input__q input__num_input)
  ```

  **C implementation:** [resamp.fixed.proto.c:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=en#line-266)

  Source: [liquid.h:5157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5157) · [LMX adapter: audio.lm2:22802](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22802) · [liquid.h:5192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5192) · [LMX adapter: audio.lm2:22802](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22802)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5a0081615ff43819).

  <a id="reading-method-capi_5a0081615ff43819"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\resamp_rrrf_get_rate`](../../docs/core_catalog/bindings/audio.lm2#L28872)

  Get rate of arbitrary resampler

  **Call shape [`resamp_rrrf_get_rate`](../../docs/core_catalog/bindings/audio.lm2#L28872):**

  ```lm2
  audio.dsp\liquid_dsp\resamp_rrrf_get_rate(input__q)
  ```

  **C implementation:** [resamp.fixed.proto.c:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=en#line-215)

  Source: [liquid.h:5136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5136) · [LMX adapter: audio.lm2:28865](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28865) · [liquid.h:5192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5192) · [LMX adapter: audio.lm2:28865](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28865)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_df32dbadb8c99c1f).

  <a id="reading-method-capi_df32dbadb8c99c1f"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\resamp_rrrf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L22776)

  Get output scaling for resampler

  **Call shape [`resamp_rrrf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L22776):**

  ```lm2
  audio.dsp\liquid_dsp\resamp_rrrf_get_scale(input__q input__scale)
  ```

  Source: [liquid.h:5124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5124) · [LMX adapter: audio.lm2:22768](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22768) · [liquid.h:5192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5192) · [LMX adapter: audio.lm2:22768](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22768)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f4078595de5d3916).

  <a id="reading-method-capi_f4078595de5d3916"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\resamp_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L28890)

  Print resamp object internals to stdout

  **Call shape [`resamp_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L28890):**

  ```lm2
  audio.dsp\liquid_dsp\resamp_rrrf_print(input__q)
  ```

  **C implementation:** [resamp.fixed.proto.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=en#line-169)

  Source: [liquid.h:5109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5109) · [LMX adapter: audio.lm2:28876](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28876) · [liquid.h:5192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5192) · [LMX adapter: audio.lm2:28876](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28876)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_57dd1946a51f8d35).

  <a id="reading-method-capi_57dd1946a51f8d35"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\resamp_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L28897)

  Reset resamp object internals

  **Call shape [`resamp_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L28897):**

  ```lm2
  audio.dsp\liquid_dsp\resamp_rrrf_reset(input__q)
  ```

  **C implementation:** [resamp.fixed.proto.c:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=en#line-177)

  Source: [liquid.h:5112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5112) · [LMX adapter: audio.lm2:28876](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28876) · [liquid.h:5192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5192) · [LMX adapter: audio.lm2:28876](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28876)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d57ddb1b95085aa8).

  <a id="reading-method-capi_d57ddb1b95085aa8"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\resamp_rrrf_set_rate`](../../docs/core_catalog/bindings/audio.lm2#L22721)

  Set rate of arbitrary resampler

  **Call shape [`resamp_rrrf_set_rate`](../../docs/core_catalog/bindings/audio.lm2#L22721):**

  ```lm2
  audio.dsp\liquid_dsp\resamp_rrrf_set_rate(input__q input__rate)
  ```

  **C implementation:** [resamp.fixed.proto.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=en#line-195)

  Source: [liquid.h:5130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5130) · [LMX adapter: audio.lm2:22713](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22713) · [liquid.h:5192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5192) · [LMX adapter: audio.lm2:22713](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22713)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4b4212de6300ac2d).

  <a id="reading-method-capi_4b4212de6300ac2d"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\resamp_rrrf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L22733)

  Set output scaling for resampler

  **Call shape [`resamp_rrrf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L22733):**

  ```lm2
  audio.dsp\liquid_dsp\resamp_rrrf_set_scale(input__q input__scale)
  ```

  Source: [liquid.h:5118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5118) · [LMX adapter: audio.lm2:22725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22725) · [liquid.h:5192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5192) · [LMX adapter: audio.lm2:22725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22725)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4b9cc68419a514f8).

  <a id="reading-method-capi_4b9cc68419a514f8"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\resamp_rrrf_set_timing_phase`](../../docs/core_catalog/bindings/audio.lm2#L22745)

  Set resampling timing phase

  **Call shape [`resamp_rrrf_set_timing_phase`](../../docs/core_catalog/bindings/audio.lm2#L22745):**

  ```lm2
  audio.dsp\liquid_dsp\resamp_rrrf_set_timing_phase(input__q input__tau)
  ```

  **C implementation:** [resamp.fixed.proto.c:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp.fixed.proto.c&lang=en#line-235)

  Source: [liquid.h:5145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5145) · [LMX adapter: audio.lm2:22737](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22737) · [liquid.h:5192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5192) · [LMX adapter: audio.lm2:22737](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22737)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c279993f615c7f0c).

  <a id="reading-method-capi_c279993f615c7f0c"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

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

- [`audio.dsp\rresamp_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L28920)

  Copy object including all internal objects and state

  **Call shape [`rresamp_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L28920):**

  ```lm2
  audio.dsp\liquid_dsp\rresamp_cccf_copy(input__q)
  ```

  **C implementation:** [rresamp.proto.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-190)

  Source: [liquid.h:4961](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4961) · [LMX adapter: audio.lm2:28913](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28913) · [liquid.h:5061](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5061) · [LMX adapter: audio.lm2:28913](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28913)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1b0ef4915d4a719b).

  <a id="reading-method-capi_1b0ef4915d4a719b"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\rresamp_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L26364)

  Create rational-rate resampler object from external coefficients to resample at an exact rate \(P/Q\) = interp/decim. Note that to preserve the input filter coefficients, the greatest common divisor (gcd) is not removed internally from interp and decim when this method is called.

  **Call shape [`rresamp_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L26364):**

  ```lm2
  audio.dsp\liquid_dsp\rresamp_cccf_create(input__interp input__decim input__m input__h)
  ```

  **C implementation:** [rresamp.proto.c:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-50)

  Source: [liquid.h:4894](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4894) · [LMX adapter: audio.lm2:26352](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26352) · [liquid.h:5061](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5061) · [LMX adapter: audio.lm2:26352](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26352)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_99db3d72da60c3f6).

  <a id="reading-method-capi_99db3d72da60c3f6"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\rresamp_cccf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L30624)

  Create rational resampler object with a specified resampling rate of exactly interp/decim with default parameters. This is a simplified method to provide a basic resampler with a baseline set of parameters abstracting away some of the complexities with the filterbank design. The default parameters are m = 12 (filter semi-length), bw = 0.5 (filter bandwidth), and as = 60 dB (filter stop-band attenuation)

  **Call shape [`rresamp_cccf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L30624):**

  ```lm2
  audio.dsp\liquid_dsp\rresamp_cccf_create_default(input__interp input__decim)
  ```

  **C implementation:** [rresamp.proto.c:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-177)

  Source: [liquid.h:4947](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4947) · [LMX adapter: audio.lm2:30614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30614) · [liquid.h:5061](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5061) · [LMX adapter: audio.lm2:30614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30614)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f3ba1caee7659e07).

  <a id="reading-method-capi_f3ba1caee7659e07"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\rresamp_cccf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L26266)

  Create rational-rate resampler object from filter prototype to resample at an exact rate \(P/Q\) = interp/decim. Note that because the filter coefficients are computed internally here, the greatest common divisor (gcd) from _interp and _decim is internally removed to improve speed. the resampler is configured as an interpolator a value of 0.5 (critically filtered) or less is recommended. When the resampler is configured as a decimator, the critical bandwidth is 0.5*_interp/_decim. When _bw < 0, the object will use the appropriate critical bandwidth (interpolation or decimation), 0 < _bw <= 0.5

  **Call shape [`rresamp_cccf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L26266):**

  ```lm2
  audio.dsp\liquid_dsp\rresamp_cccf_create_kaiser(input__interp input__decim input__m input__bw input__as)
  ```

  **C implementation:** [rresamp.proto.c:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-86)

  Source: [liquid.h:4908](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4908) · [LMX adapter: audio.lm2:26253](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26253) · [liquid.h:5061](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5061) · [LMX adapter: audio.lm2:26253](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26253)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_fa325486585037f6).

  <a id="reading-method-capi_fa325486585037f6"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\rresamp_cccf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L16138)

  Create rational-rate resampler object from filter prototype to resample at an exact rate \(P/Q\) = interp/decim. Note that because the filter coefficients are computed internally here, the greatest common divisor (gcd) from _interp and _decim is internally removed to improve speed.

  **Call shape [`rresamp_cccf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L16138):**

  ```lm2
  audio.dsp\liquid_dsp\rresamp_cccf_create_prototype(input__type input__interp input__decim input__m input__beta)
  ```

  **C implementation:** [rresamp.proto.c:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-135)

  Source: [liquid.h:4931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4931) · [LMX adapter: audio.lm2:16124](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16124) · [liquid.h:5061](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5061) · [LMX adapter: audio.lm2:16124](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16124)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_90b4a7599fe071bf).

  <a id="reading-method-capi_90b4a7599fe071bf"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\rresamp_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L28942)

  Destroy resampler object, freeing all internal memory

  **Call shape [`rresamp_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L28942):**

  ```lm2
  audio.dsp\liquid_dsp\rresamp_cccf_destroy(input__q)
  ```

  **C implementation:** [rresamp.proto.c:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-206)

  Source: [liquid.h:4964](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4964) · [LMX adapter: audio.lm2:28935](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28935) · [liquid.h:5061](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5061) · [LMX adapter: audio.lm2:28935](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28935)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_49d501fe74413008).

  <a id="reading-method-capi_49d501fe74413008"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\rresamp_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L22866)

  Execute rational-rate resampler on a block of input samples and store the resulting samples in the output array. Note that the size of the input and output buffers correspond to the values of the interpolation and decimation rates (\(P\) and \(Q\), respectively) passed when the object was created, even if they share a common divisor. Internally the rational resampler reduces \(P\) and \(Q\) by their greatest common denominator to reduce processing; however sometimes it is convenient to create the object based on expected output/input block sizes.

  **Call shape [`rresamp_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L22866):**

  ```lm2
  audio.dsp\liquid_dsp\rresamp_cccf_execute(input__q input__x input__y)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Execute rational-rate resampler on a block of input samples and store the resulting samples in the output array. Note that the size of the input and output buffers correspond to the values of the interpolation and decimation rates (\(P\) and \(Q\), respectively) passed when the object was created, even if they share a common divisor. Internally the rational resampler reduces \(P\) and \(Q\) by their greatest common denominator to reduce processing; however sometimes it is convenient to create the object based on expected output/input block sizes.

  This expectation is preserved. So if an object is created with an interpolation rate \(P=80\) and a decimation rate \(Q=72\), the object will internally set \(P=10\) and \(Q=9\) (with a g.c.d of 8); however when "execute" is called the resampler will still expect an input buffer of 72 and an output buffer of 80.

  </details>

  **C implementation:** [rresamp.proto.c:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-307)

  Source: [liquid.h:5019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5019) · [LMX adapter: audio.lm2:22854](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22854) · [liquid.h:5061](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5061) · [LMX adapter: audio.lm2:22854](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22854)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b2dcd80890ea562b).

  <a id="reading-method-capi_b2dcd80890ea562b"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\rresamp_cccf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L22883)

  Execute on a block of samples

  **Call shape [`rresamp_cccf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L22883):**

  ```lm2
  audio.dsp\liquid_dsp\rresamp_cccf_execute_block(input__q input__x input__n input__y)
  ```

  **C implementation:** [rresamp.proto.c:329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-329)

  Source: [liquid.h:5041](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5041) · [LMX adapter: audio.lm2:22871](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22871) · [liquid.h:5061](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5061) · [LMX adapter: audio.lm2:22871](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22871)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d8a537a3bed55453).

  <a id="reading-method-capi_d8a537a3bed55453"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\rresamp_cccf_get_P`](../../docs/core_catalog/bindings/audio.lm2#L28967)

  Get original interpolation factor when object was created, before removing greatest common divisor

  **Call shape [`rresamp_cccf_get_P`](../../docs/core_catalog/bindings/audio.lm2#L28967):**

  ```lm2
  audio.dsp\liquid_dsp\rresamp_cccf_get_P(input__q)
  ```

  **C implementation:** [rresamp.proto.c:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-268)

  Source: [liquid.h:4988](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4988) · [LMX adapter: audio.lm2:28960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28960) · [liquid.h:5061](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5061) · [LMX adapter: audio.lm2:28960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28960)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e5df59ead0d9acdd).

  <a id="reading-method-capi_e5df59ead0d9acdd"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\rresamp_cccf_get_Q`](../../docs/core_catalog/bindings/audio.lm2#L28974)

  Get original decimation factor \(Q\) when object was created before removing greatest common divisor

  **Call shape [`rresamp_cccf_get_Q`](../../docs/core_catalog/bindings/audio.lm2#L28974):**

  ```lm2
  audio.dsp\liquid_dsp\rresamp_cccf_get_Q(input__q)
  ```

  **C implementation:** [rresamp.proto.c:280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-280)

  Source: [liquid.h:4996](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4996) · [LMX adapter: audio.lm2:28960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28960) · [liquid.h:5061](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5061) · [LMX adapter: audio.lm2:28960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28960)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d8553f2a50de95ae).

  <a id="reading-method-capi_d8553f2a50de95ae"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\rresamp_cccf_get_block_len`](../../docs/core_catalog/bindings/audio.lm2#L28982)

  Get block length (e.g. greatest common divisor) between original interpolation rate \(P\) and decimation rate \(Q\) values

  **Call shape [`rresamp_cccf_get_block_len`](../../docs/core_catalog/bindings/audio.lm2#L28982):**

  ```lm2
  audio.dsp\liquid_dsp\rresamp_cccf_get_block_len(input__q)
  ```

  **C implementation:** [rresamp.proto.c:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-256)

  Source: [liquid.h:5004](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5004) · [LMX adapter: audio.lm2:28960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28960) · [liquid.h:5061](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5061) · [LMX adapter: audio.lm2:28960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28960)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_424dcf73dadb035d).

  <a id="reading-method-capi_424dcf73dadb035d"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\rresamp_cccf_get_decim`](../../docs/core_catalog/bindings/audio.lm2#L28989)

  Get internal decimation factor of resampler, \(Q\), after removing greatest common divisor

  **Call shape [`rresamp_cccf_get_decim`](../../docs/core_catalog/bindings/audio.lm2#L28989):**

  ```lm2
  audio.dsp\liquid_dsp\rresamp_cccf_get_decim(input__q)
  ```

  **C implementation:** [rresamp.proto.c:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-286)

  Source: [liquid.h:5000](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5000) · [LMX adapter: audio.lm2:28960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28960) · [liquid.h:5061](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5061) · [LMX adapter: audio.lm2:28960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28960)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3dc45252da98728f).

  <a id="reading-method-capi_3dc45252da98728f"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\rresamp_cccf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L28996)

  Get resampler delay (filter semi-length \(m\))

  **Call shape [`rresamp_cccf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L28996):**

  ```lm2
  audio.dsp\liquid_dsp\rresamp_cccf_get_delay(input__q)
  ```

  **C implementation:** [rresamp.proto.c:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-250)

  Source: [liquid.h:4985](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4985) · [LMX adapter: audio.lm2:28960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28960) · [liquid.h:5061](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5061) · [LMX adapter: audio.lm2:28960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28960)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2fd5b344ef20bd08).

  <a id="reading-method-capi_2fd5b344ef20bd08"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\rresamp_cccf_get_interp`](../../docs/core_catalog/bindings/audio.lm2#L29003)

  Get internal interpolation factor of resampler, \(P\), after removing greatest common divisor

  **Call shape [`rresamp_cccf_get_interp`](../../docs/core_catalog/bindings/audio.lm2#L29003):**

  ```lm2
  audio.dsp\liquid_dsp\rresamp_cccf_get_interp(input__q)
  ```

  **C implementation:** [rresamp.proto.c:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-274)

  Source: [liquid.h:4992](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4992) · [LMX adapter: audio.lm2:28960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28960) · [liquid.h:5061](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5061) · [LMX adapter: audio.lm2:28960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28960)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_03871d04a9be81ed).

  <a id="reading-method-capi_03871d04a9be81ed"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\rresamp_cccf_get_rate`](../../docs/core_catalog/bindings/audio.lm2#L28931)

  Get rate of resampler, \(r = P/Q\) = interp/decim

  **Call shape [`rresamp_cccf_get_rate`](../../docs/core_catalog/bindings/audio.lm2#L28931):**

  ```lm2
  audio.dsp\liquid_dsp\rresamp_cccf_get_rate(input__q)
  ```

  <a id="worked-capi_e444deeb6fa5f4a7"></a>
  **LMX example · `rresamp_cccf_get_rate`**

  Measure how far the result of `rresamp_cccf_get_rate` lies from `reference`.

  ```lm2
  float:
      observed := audio.dsp\liquid_dsp\rresamp_cccf_get_rate(_q)
      difference := observed - reference
  ```

  The sign gives the direction. For 2.5 and 2 the difference is 0.5.

  **C implementation:** [rresamp.proto.c:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-262)

  Source: [liquid.h:5008](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5008) · [LMX adapter: audio.lm2:28924](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28924) · [liquid.h:5061](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5061) · [LMX adapter: audio.lm2:28924](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28924)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e444deeb6fa5f4a7).

  <a id="reading-method-capi_e444deeb6fa5f4a7"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\rresamp_cccf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L22849)

  Get output scaling for filter

  **Call shape [`rresamp_cccf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L22849):**

  ```lm2
  audio.dsp\liquid_dsp\rresamp_cccf_get_scale(input__q input__scale)
  ```

  **C implementation:** [rresamp.proto.c:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-243)

  Source: [liquid.h:4979](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4979) · [LMX adapter: audio.lm2:22841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22841) · [liquid.h:5061](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5061) · [LMX adapter: audio.lm2:22841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22841)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4f95f210b79c8ead).

  <a id="reading-method-capi_4f95f210b79c8ead"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\rresamp_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L28949)

  Print resampler object internals to stdout

  **Call shape [`rresamp_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L28949):**

  ```lm2
  audio.dsp\liquid_dsp\rresamp_cccf_print(input__q)
  ```

  **C implementation:** [rresamp.proto.c:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-217)

  Source: [liquid.h:4967](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4967) · [LMX adapter: audio.lm2:28935](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28935) · [liquid.h:5061](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5061) · [LMX adapter: audio.lm2:28935](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28935)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c5bd053029834794).

  <a id="reading-method-capi_c5bd053029834794"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\rresamp_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L28956)

  Reset resampler object internals

  **Call shape [`rresamp_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L28956):**

  ```lm2
  audio.dsp\liquid_dsp\rresamp_cccf_reset(input__q)
  ```

  **C implementation:** [rresamp.proto.c:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-225)

  Source: [liquid.h:4970](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4970) · [LMX adapter: audio.lm2:28935](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28935) · [liquid.h:5061](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5061) · [LMX adapter: audio.lm2:28935](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28935)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6daac952aa266035).

  <a id="reading-method-capi_6daac952aa266035"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\rresamp_cccf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L22823)

  Set output scaling for filter, default: \( 2 w \sqrt{P/Q} \)

  **Call shape [`rresamp_cccf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L22823):**

  ```lm2
  audio.dsp\liquid_dsp\rresamp_cccf_set_scale(input__q input__scale)
  ```

  **C implementation:** [rresamp.proto.c:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-234)

  Source: [liquid.h:4973](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4973) · [LMX adapter: audio.lm2:22815](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22815) · [liquid.h:5061](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5061) · [LMX adapter: audio.lm2:22815](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22815)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_16cbfa80912b7b95).

  <a id="reading-method-capi_16cbfa80912b7b95"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\rresamp_cccf_write`](../../docs/core_catalog/bindings/audio.lm2#L22837)

  Write \(Q\) input samples (after removing greatest common divisor) into buffer, but do not compute output. This effectively updates the internal state of the resampler.

  **Call shape [`rresamp_cccf_write`](../../docs/core_catalog/bindings/audio.lm2#L22837):**

  ```lm2
  audio.dsp\liquid_dsp\rresamp_cccf_write(input__q input__buf)
  ```

  **C implementation:** [rresamp.proto.c:296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-296)

  Source: [liquid.h:5011](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5011) · [LMX adapter: audio.lm2:22828](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22828) · [liquid.h:5061](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5061) · [LMX adapter: audio.lm2:22828](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22828)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6f30ee2583c99193).

  <a id="reading-method-capi_6f30ee2583c99193"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\rresamp_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L29015)

  Copy object including all internal objects and state

  **Call shape [`rresamp_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L29015):**

  ```lm2
  audio.dsp\liquid_dsp\rresamp_crcf_copy(input__q)
  ```

  **C implementation:** [rresamp.proto.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-190)

  Source: [liquid.h:4961](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4961) · [LMX adapter: audio.lm2:29008](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29008) · [liquid.h:5056](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5056) · [LMX adapter: audio.lm2:29008](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29008)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2cd8520efdec585e).

  <a id="reading-method-capi_2cd8520efdec585e"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\rresamp_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L26331)

  Create rational-rate resampler object from external coefficients to resample at an exact rate \(P/Q\) = interp/decim. Note that to preserve the input filter coefficients, the greatest common divisor (gcd) is not removed internally from interp and decim when this method is called.

  **Call shape [`rresamp_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L26331):**

  ```lm2
  audio.dsp\liquid_dsp\rresamp_crcf_create(input__interp input__decim input__m input__h)
  ```

  **C implementation:** [rresamp.proto.c:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-50)

  Source: [liquid.h:4894](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4894) · [LMX adapter: audio.lm2:26319](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26319) · [liquid.h:5056](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5056) · [LMX adapter: audio.lm2:26319](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26319)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2b40abe2fb118dc3).

  <a id="reading-method-capi_2b40abe2fb118dc3"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\rresamp_crcf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L30638)

  Create rational resampler object with a specified resampling rate of exactly interp/decim with default parameters. This is a simplified method to provide a basic resampler with a baseline set of parameters abstracting away some of the complexities with the filterbank design. The default parameters are m = 12 (filter semi-length), bw = 0.5 (filter bandwidth), and as = 60 dB (filter stop-band attenuation)

  **Call shape [`rresamp_crcf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L30638):**

  ```lm2
  audio.dsp\liquid_dsp\rresamp_crcf_create_default(input__interp input__decim)
  ```

  **C implementation:** [rresamp.proto.c:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-177)

  Source: [liquid.h:4947](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4947) · [LMX adapter: audio.lm2:30628](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30628) · [liquid.h:5056](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5056) · [LMX adapter: audio.lm2:30628](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30628)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1ddfa74e1248befc).

  <a id="reading-method-capi_1ddfa74e1248befc"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\rresamp_crcf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L26283)

  Create rational-rate resampler object from filter prototype to resample at an exact rate \(P/Q\) = interp/decim. Note that because the filter coefficients are computed internally here, the greatest common divisor (gcd) from _interp and _decim is internally removed to improve speed. the resampler is configured as an interpolator a value of 0.5 (critically filtered) or less is recommended. When the resampler is configured as a decimator, the critical bandwidth is 0.5*_interp/_decim. When _bw < 0, the object will use the appropriate critical bandwidth (interpolation or decimation), 0 < _bw <= 0.5

  **Call shape [`rresamp_crcf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L26283):**

  ```lm2
  audio.dsp\liquid_dsp\rresamp_crcf_create_kaiser(input__interp input__decim input__m input__bw input__as)
  ```

  **C implementation:** [rresamp.proto.c:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-86)

  Source: [liquid.h:4908](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4908) · [LMX adapter: audio.lm2:26270](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26270) · [liquid.h:5056](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5056) · [LMX adapter: audio.lm2:26270](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26270)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2844b6f54dab6965).

  <a id="reading-method-capi_2844b6f54dab6965"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\rresamp_crcf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L16156)

  Create rational-rate resampler object from filter prototype to resample at an exact rate \(P/Q\) = interp/decim. Note that because the filter coefficients are computed internally here, the greatest common divisor (gcd) from _interp and _decim is internally removed to improve speed.

  **Call shape [`rresamp_crcf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L16156):**

  ```lm2
  audio.dsp\liquid_dsp\rresamp_crcf_create_prototype(input__type input__interp input__decim input__m input__beta)
  ```

  **C implementation:** [rresamp.proto.c:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-135)

  Source: [liquid.h:4931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4931) · [LMX adapter: audio.lm2:16142](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16142) · [liquid.h:5056](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5056) · [LMX adapter: audio.lm2:16142](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16142)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5631912ddda7f604).

  <a id="reading-method-capi_5631912ddda7f604"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\rresamp_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L29037)

  Destroy resampler object, freeing all internal memory

  **Call shape [`rresamp_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L29037):**

  ```lm2
  audio.dsp\liquid_dsp\rresamp_crcf_destroy(input__q)
  ```

  **C implementation:** [rresamp.proto.c:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-206)

  Source: [liquid.h:4964](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4964) · [LMX adapter: audio.lm2:29030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29030) · [liquid.h:5056](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5056) · [LMX adapter: audio.lm2:29030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29030)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_45e784357f67f5ae).

  <a id="reading-method-capi_45e784357f67f5ae"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\rresamp_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L22940)

  Execute rational-rate resampler on a block of input samples and store the resulting samples in the output array. Note that the size of the input and output buffers correspond to the values of the interpolation and decimation rates (\(P\) and \(Q\), respectively) passed when the object was created, even if they share a common divisor. Internally the rational resampler reduces \(P\) and \(Q\) by their greatest common denominator to reduce processing; however sometimes it is convenient to create the object based on expected output/input block sizes.

  **Call shape [`rresamp_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L22940):**

  ```lm2
  audio.dsp\liquid_dsp\rresamp_crcf_execute(input__q input__x input__y)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Execute rational-rate resampler on a block of input samples and store the resulting samples in the output array. Note that the size of the input and output buffers correspond to the values of the interpolation and decimation rates (\(P\) and \(Q\), respectively) passed when the object was created, even if they share a common divisor. Internally the rational resampler reduces \(P\) and \(Q\) by their greatest common denominator to reduce processing; however sometimes it is convenient to create the object based on expected output/input block sizes.

  This expectation is preserved. So if an object is created with an interpolation rate \(P=80\) and a decimation rate \(Q=72\), the object will internally set \(P=10\) and \(Q=9\) (with a g.c.d of 8); however when "execute" is called the resampler will still expect an input buffer of 72 and an output buffer of 80.

  </details>

  **C implementation:** [rresamp.proto.c:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-307)

  Source: [liquid.h:5019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5019) · [LMX adapter: audio.lm2:22928](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22928) · [liquid.h:5056](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5056) · [LMX adapter: audio.lm2:22928](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22928)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ec2662f8f121addc).

  <a id="reading-method-capi_ec2662f8f121addc"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\rresamp_crcf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L22957)

  Execute on a block of samples

  **Call shape [`rresamp_crcf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L22957):**

  ```lm2
  audio.dsp\liquid_dsp\rresamp_crcf_execute_block(input__q input__x input__n input__y)
  ```

  **C implementation:** [rresamp.proto.c:329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-329)

  Source: [liquid.h:5041](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5041) · [LMX adapter: audio.lm2:22945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22945) · [liquid.h:5056](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5056) · [LMX adapter: audio.lm2:22945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22945)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b49dca1afcefb3fd).

  <a id="reading-method-capi_b49dca1afcefb3fd"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\rresamp_crcf_get_P`](../../docs/core_catalog/bindings/audio.lm2#L29062)

  Get original interpolation factor when object was created, before removing greatest common divisor

  **Call shape [`rresamp_crcf_get_P`](../../docs/core_catalog/bindings/audio.lm2#L29062):**

  ```lm2
  audio.dsp\liquid_dsp\rresamp_crcf_get_P(input__q)
  ```

  **C implementation:** [rresamp.proto.c:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-268)

  Source: [liquid.h:4988](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4988) · [LMX adapter: audio.lm2:29055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29055) · [liquid.h:5056](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5056) · [LMX adapter: audio.lm2:29055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29055)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9c7d48f559558089).

  <a id="reading-method-capi_9c7d48f559558089"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\rresamp_crcf_get_Q`](../../docs/core_catalog/bindings/audio.lm2#L29069)

  Get original decimation factor \(Q\) when object was created before removing greatest common divisor

  **Call shape [`rresamp_crcf_get_Q`](../../docs/core_catalog/bindings/audio.lm2#L29069):**

  ```lm2
  audio.dsp\liquid_dsp\rresamp_crcf_get_Q(input__q)
  ```

  **C implementation:** [rresamp.proto.c:280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-280)

  Source: [liquid.h:4996](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4996) · [LMX adapter: audio.lm2:29055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29055) · [liquid.h:5056](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5056) · [LMX adapter: audio.lm2:29055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29055)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1a3d051f08f9dfa3).

  <a id="reading-method-capi_1a3d051f08f9dfa3"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\rresamp_crcf_get_block_len`](../../docs/core_catalog/bindings/audio.lm2#L29077)

  Get block length (e.g. greatest common divisor) between original interpolation rate \(P\) and decimation rate \(Q\) values

  **Call shape [`rresamp_crcf_get_block_len`](../../docs/core_catalog/bindings/audio.lm2#L29077):**

  ```lm2
  audio.dsp\liquid_dsp\rresamp_crcf_get_block_len(input__q)
  ```

  **C implementation:** [rresamp.proto.c:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-256)

  Source: [liquid.h:5004](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5004) · [LMX adapter: audio.lm2:29055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29055) · [liquid.h:5056](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5056) · [LMX adapter: audio.lm2:29055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29055)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0ba3eee49c07751d).

  <a id="reading-method-capi_0ba3eee49c07751d"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\rresamp_crcf_get_decim`](../../docs/core_catalog/bindings/audio.lm2#L29084)

  Get internal decimation factor of resampler, \(Q\), after removing greatest common divisor

  **Call shape [`rresamp_crcf_get_decim`](../../docs/core_catalog/bindings/audio.lm2#L29084):**

  ```lm2
  audio.dsp\liquid_dsp\rresamp_crcf_get_decim(input__q)
  ```

  **C implementation:** [rresamp.proto.c:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-286)

  Source: [liquid.h:5000](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5000) · [LMX adapter: audio.lm2:29055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29055) · [liquid.h:5056](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5056) · [LMX adapter: audio.lm2:29055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29055)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c8b860460062a3c5).

  <a id="reading-method-capi_c8b860460062a3c5"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\rresamp_crcf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L29091)

  Get resampler delay (filter semi-length \(m\))

  **Call shape [`rresamp_crcf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L29091):**

  ```lm2
  audio.dsp\liquid_dsp\rresamp_crcf_get_delay(input__q)
  ```

  **C implementation:** [rresamp.proto.c:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-250)

  Source: [liquid.h:4985](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4985) · [LMX adapter: audio.lm2:29055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29055) · [liquid.h:5056](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5056) · [LMX adapter: audio.lm2:29055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29055)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_fbdd41ab50e2ee6e).

  <a id="reading-method-capi_fbdd41ab50e2ee6e"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\rresamp_crcf_get_interp`](../../docs/core_catalog/bindings/audio.lm2#L29098)

  Get internal interpolation factor of resampler, \(P\), after removing greatest common divisor

  **Call shape [`rresamp_crcf_get_interp`](../../docs/core_catalog/bindings/audio.lm2#L29098):**

  ```lm2
  audio.dsp\liquid_dsp\rresamp_crcf_get_interp(input__q)
  ```

  **C implementation:** [rresamp.proto.c:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-274)

  Source: [liquid.h:4992](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4992) · [LMX adapter: audio.lm2:29055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29055) · [liquid.h:5056](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5056) · [LMX adapter: audio.lm2:29055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29055)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b1558c41981983e9).

  <a id="reading-method-capi_b1558c41981983e9"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\rresamp_crcf_get_rate`](../../docs/core_catalog/bindings/audio.lm2#L29026)

  Get rate of resampler, \(r = P/Q\) = interp/decim

  **Call shape [`rresamp_crcf_get_rate`](../../docs/core_catalog/bindings/audio.lm2#L29026):**

  ```lm2
  audio.dsp\liquid_dsp\rresamp_crcf_get_rate(input__q)
  ```

  **C implementation:** [rresamp.proto.c:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-262)

  Source: [liquid.h:5008](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5008) · [LMX adapter: audio.lm2:29019](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29019) · [liquid.h:5056](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5056) · [LMX adapter: audio.lm2:29019](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29019)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2718894cb2e7d58e).

  <a id="reading-method-capi_2718894cb2e7d58e"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\rresamp_crcf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L22909)

  Get output scaling for filter

  **Call shape [`rresamp_crcf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L22909):**

  ```lm2
  audio.dsp\liquid_dsp\rresamp_crcf_get_scale(input__q input__scale)
  ```

  **C implementation:** [rresamp.proto.c:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-243)

  Source: [liquid.h:4979](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4979) · [LMX adapter: audio.lm2:22901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22901) · [liquid.h:5056](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5056) · [LMX adapter: audio.lm2:22901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22901)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_42495804164d3e5c).

  <a id="reading-method-capi_42495804164d3e5c"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\rresamp_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L29044)

  Print resampler object internals to stdout

  **Call shape [`rresamp_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L29044):**

  ```lm2
  audio.dsp\liquid_dsp\rresamp_crcf_print(input__q)
  ```

  **C implementation:** [rresamp.proto.c:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-217)

  Source: [liquid.h:4967](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4967) · [LMX adapter: audio.lm2:29030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29030) · [liquid.h:5056](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5056) · [LMX adapter: audio.lm2:29030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29030)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6114fe9a65f4c3d0).

  <a id="reading-method-capi_6114fe9a65f4c3d0"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\rresamp_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L29051)

  Reset resampler object internals

  **Call shape [`rresamp_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L29051):**

  ```lm2
  audio.dsp\liquid_dsp\rresamp_crcf_reset(input__q)
  ```

  **C implementation:** [rresamp.proto.c:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-225)

  Source: [liquid.h:4970](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4970) · [LMX adapter: audio.lm2:29030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29030) · [liquid.h:5056](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5056) · [LMX adapter: audio.lm2:29030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29030)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b4db84657fc13b6b).

  <a id="reading-method-capi_b4db84657fc13b6b"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\rresamp_crcf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L22896)

  Set output scaling for filter, default: \( 2 w \sqrt{P/Q} \)

  **Call shape [`rresamp_crcf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L22896):**

  ```lm2
  audio.dsp\liquid_dsp\rresamp_crcf_set_scale(input__q input__scale)
  ```

  **C implementation:** [rresamp.proto.c:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-234)

  Source: [liquid.h:4973](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4973) · [LMX adapter: audio.lm2:22888](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22888) · [liquid.h:5056](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5056) · [LMX adapter: audio.lm2:22888](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22888)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_15b8a0bdc6287d9a).

  <a id="reading-method-capi_15b8a0bdc6287d9a"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\rresamp_crcf_write`](../../docs/core_catalog/bindings/audio.lm2#L22923)

  Write \(Q\) input samples (after removing greatest common divisor) into buffer, but do not compute output. This effectively updates the internal state of the resampler.

  **Call shape [`rresamp_crcf_write`](../../docs/core_catalog/bindings/audio.lm2#L22923):**

  ```lm2
  audio.dsp\liquid_dsp\rresamp_crcf_write(input__q input__buf)
  ```

  **C implementation:** [rresamp.proto.c:296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-296)

  Source: [liquid.h:5011](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5011) · [LMX adapter: audio.lm2:22914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22914) · [liquid.h:5056](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5056) · [LMX adapter: audio.lm2:22914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22914)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_fbee1878a83cc17c).

  <a id="reading-method-capi_fbee1878a83cc17c"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\rresamp_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L29110)

  Copy object including all internal objects and state

  **Call shape [`rresamp_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L29110):**

  ```lm2
  audio.dsp\liquid_dsp\rresamp_rrrf_copy(input__q)
  ```

  **C implementation:** [rresamp.proto.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-190)

  Source: [liquid.h:4961](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4961) · [LMX adapter: audio.lm2:29103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29103) · [liquid.h:5051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5051) · [LMX adapter: audio.lm2:29103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29103)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9d444744228ba1b9).

  <a id="reading-method-capi_9d444744228ba1b9"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\rresamp_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L26347)

  Create rational-rate resampler object from external coefficients to resample at an exact rate \(P/Q\) = interp/decim. Note that to preserve the input filter coefficients, the greatest common divisor (gcd) is not removed internally from interp and decim when this method is called.

  **Call shape [`rresamp_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L26347):**

  ```lm2
  audio.dsp\liquid_dsp\rresamp_rrrf_create(input__interp input__decim input__m input__h)
  ```

  **C implementation:** [rresamp.proto.c:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-50)

  Source: [liquid.h:4894](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4894) · [LMX adapter: audio.lm2:26335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26335) · [liquid.h:5051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5051) · [LMX adapter: audio.lm2:26335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26335)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_75ff3a875062fbad).

  <a id="reading-method-capi_75ff3a875062fbad"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\rresamp_rrrf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L30652)

  Create rational resampler object with a specified resampling rate of exactly interp/decim with default parameters. This is a simplified method to provide a basic resampler with a baseline set of parameters abstracting away some of the complexities with the filterbank design. The default parameters are m = 12 (filter semi-length), bw = 0.5 (filter bandwidth), and as = 60 dB (filter stop-band attenuation)

  **Call shape [`rresamp_rrrf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L30652):**

  ```lm2
  audio.dsp\liquid_dsp\rresamp_rrrf_create_default(input__interp input__decim)
  ```

  **C implementation:** [rresamp.proto.c:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-177)

  Source: [liquid.h:4947](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4947) · [LMX adapter: audio.lm2:30642](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30642) · [liquid.h:5051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5051) · [LMX adapter: audio.lm2:30642](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30642)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_401e1e0a21367f33).

  <a id="reading-method-capi_401e1e0a21367f33"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\rresamp_rrrf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L26300)

  Create rational-rate resampler object from filter prototype to resample at an exact rate \(P/Q\) = interp/decim. Note that because the filter coefficients are computed internally here, the greatest common divisor (gcd) from _interp and _decim is internally removed to improve speed. the resampler is configured as an interpolator a value of 0.5 (critically filtered) or less is recommended. When the resampler is configured as a decimator, the critical bandwidth is 0.5*_interp/_decim. When _bw < 0, the object will use the appropriate critical bandwidth (interpolation or decimation), 0 < _bw <= 0.5

  **Call shape [`rresamp_rrrf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L26300):**

  ```lm2
  audio.dsp\liquid_dsp\rresamp_rrrf_create_kaiser(input__interp input__decim input__m input__bw input__as)
  ```

  **C implementation:** [rresamp.proto.c:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-86)

  Source: [liquid.h:4908](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4908) · [LMX adapter: audio.lm2:26287](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26287) · [liquid.h:5051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5051) · [LMX adapter: audio.lm2:26287](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26287)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_79b6647595da3117).

  <a id="reading-method-capi_79b6647595da3117"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\rresamp_rrrf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L16174)

  Create rational-rate resampler object from filter prototype to resample at an exact rate \(P/Q\) = interp/decim. Note that because the filter coefficients are computed internally here, the greatest common divisor (gcd) from _interp and _decim is internally removed to improve speed.

  **Call shape [`rresamp_rrrf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L16174):**

  ```lm2
  audio.dsp\liquid_dsp\rresamp_rrrf_create_prototype(input__type input__interp input__decim input__m input__beta)
  ```

  **C implementation:** [rresamp.proto.c:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-135)

  Source: [liquid.h:4931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4931) · [LMX adapter: audio.lm2:16160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16160) · [liquid.h:5051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5051) · [LMX adapter: audio.lm2:16160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16160)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_dbb04469f8536402).

  <a id="reading-method-capi_dbb04469f8536402"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\rresamp_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L29132)

  Destroy resampler object, freeing all internal memory

  **Call shape [`rresamp_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L29132):**

  ```lm2
  audio.dsp\liquid_dsp\rresamp_rrrf_destroy(input__q)
  ```

  **C implementation:** [rresamp.proto.c:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-206)

  Source: [liquid.h:4964](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4964) · [LMX adapter: audio.lm2:29125](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29125) · [liquid.h:5051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5051) · [LMX adapter: audio.lm2:29125](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29125)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a49cea896d8bcbe2).

  <a id="reading-method-capi_a49cea896d8bcbe2"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\rresamp_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L23013)

  Execute rational-rate resampler on a block of input samples and store the resulting samples in the output array. Note that the size of the input and output buffers correspond to the values of the interpolation and decimation rates (\(P\) and \(Q\), respectively) passed when the object was created, even if they share a common divisor. Internally the rational resampler reduces \(P\) and \(Q\) by their greatest common denominator to reduce processing; however sometimes it is convenient to create the object based on expected output/input block sizes.

  **Call shape [`rresamp_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L23013):**

  ```lm2
  audio.dsp\liquid_dsp\rresamp_rrrf_execute(input__q input__x input__y)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Execute rational-rate resampler on a block of input samples and store the resulting samples in the output array. Note that the size of the input and output buffers correspond to the values of the interpolation and decimation rates (\(P\) and \(Q\), respectively) passed when the object was created, even if they share a common divisor. Internally the rational resampler reduces \(P\) and \(Q\) by their greatest common denominator to reduce processing; however sometimes it is convenient to create the object based on expected output/input block sizes.

  This expectation is preserved. So if an object is created with an interpolation rate \(P=80\) and a decimation rate \(Q=72\), the object will internally set \(P=10\) and \(Q=9\) (with a g.c.d of 8); however when "execute" is called the resampler will still expect an input buffer of 72 and an output buffer of 80.

  </details>

  **C implementation:** [rresamp.proto.c:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-307)

  Source: [liquid.h:5019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5019) · [LMX adapter: audio.lm2:23001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23001) · [liquid.h:5051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5051) · [LMX adapter: audio.lm2:23001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23001)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a02e06ef19e1e40c).

  <a id="reading-method-capi_a02e06ef19e1e40c"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\rresamp_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L23030)

  Execute on a block of samples

  **Call shape [`rresamp_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L23030):**

  ```lm2
  audio.dsp\liquid_dsp\rresamp_rrrf_execute_block(input__q input__x input__n input__y)
  ```

  **C implementation:** [rresamp.proto.c:329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-329)

  Source: [liquid.h:5041](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5041) · [LMX adapter: audio.lm2:23018](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23018) · [liquid.h:5051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5051) · [LMX adapter: audio.lm2:23018](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23018)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_edc61766b50f3425).

  <a id="reading-method-capi_edc61766b50f3425"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\rresamp_rrrf_get_P`](../../docs/core_catalog/bindings/audio.lm2#L29157)

  Get original interpolation factor when object was created, before removing greatest common divisor

  **Call shape [`rresamp_rrrf_get_P`](../../docs/core_catalog/bindings/audio.lm2#L29157):**

  ```lm2
  audio.dsp\liquid_dsp\rresamp_rrrf_get_P(input__q)
  ```

  **C implementation:** [rresamp.proto.c:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-268)

  Source: [liquid.h:4988](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4988) · [LMX adapter: audio.lm2:29150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29150) · [liquid.h:5051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5051) · [LMX adapter: audio.lm2:29150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29150)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_11edf9e53330ec5b).

  <a id="reading-method-capi_11edf9e53330ec5b"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\rresamp_rrrf_get_Q`](../../docs/core_catalog/bindings/audio.lm2#L29164)

  Get original decimation factor \(Q\) when object was created before removing greatest common divisor

  **Call shape [`rresamp_rrrf_get_Q`](../../docs/core_catalog/bindings/audio.lm2#L29164):**

  ```lm2
  audio.dsp\liquid_dsp\rresamp_rrrf_get_Q(input__q)
  ```

  **C implementation:** [rresamp.proto.c:280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-280)

  Source: [liquid.h:4996](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4996) · [LMX adapter: audio.lm2:29150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29150) · [liquid.h:5051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5051) · [LMX adapter: audio.lm2:29150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29150)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_20131e3c7c5d886e).

  <a id="reading-method-capi_20131e3c7c5d886e"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\rresamp_rrrf_get_block_len`](../../docs/core_catalog/bindings/audio.lm2#L29172)

  Get block length (e.g. greatest common divisor) between original interpolation rate \(P\) and decimation rate \(Q\) values

  **Call shape [`rresamp_rrrf_get_block_len`](../../docs/core_catalog/bindings/audio.lm2#L29172):**

  ```lm2
  audio.dsp\liquid_dsp\rresamp_rrrf_get_block_len(input__q)
  ```

  **C implementation:** [rresamp.proto.c:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-256)

  Source: [liquid.h:5004](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5004) · [LMX adapter: audio.lm2:29150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29150) · [liquid.h:5051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5051) · [LMX adapter: audio.lm2:29150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29150)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_548979685d7e0b97).

  <a id="reading-method-capi_548979685d7e0b97"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\rresamp_rrrf_get_decim`](../../docs/core_catalog/bindings/audio.lm2#L29179)

  Get internal decimation factor of resampler, \(Q\), after removing greatest common divisor

  **Call shape [`rresamp_rrrf_get_decim`](../../docs/core_catalog/bindings/audio.lm2#L29179):**

  ```lm2
  audio.dsp\liquid_dsp\rresamp_rrrf_get_decim(input__q)
  ```

  **C implementation:** [rresamp.proto.c:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-286)

  Source: [liquid.h:5000](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5000) · [LMX adapter: audio.lm2:29150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29150) · [liquid.h:5051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5051) · [LMX adapter: audio.lm2:29150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29150)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b824d4fea8696001).

  <a id="reading-method-capi_b824d4fea8696001"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\rresamp_rrrf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L29186)

  Get resampler delay (filter semi-length \(m\))

  **Call shape [`rresamp_rrrf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L29186):**

  ```lm2
  audio.dsp\liquid_dsp\rresamp_rrrf_get_delay(input__q)
  ```

  **C implementation:** [rresamp.proto.c:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-250)

  Source: [liquid.h:4985](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4985) · [LMX adapter: audio.lm2:29150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29150) · [liquid.h:5051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5051) · [LMX adapter: audio.lm2:29150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29150)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f607334ffabee4fb).

  <a id="reading-method-capi_f607334ffabee4fb"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\rresamp_rrrf_get_interp`](../../docs/core_catalog/bindings/audio.lm2#L29193)

  Get internal interpolation factor of resampler, \(P\), after removing greatest common divisor

  **Call shape [`rresamp_rrrf_get_interp`](../../docs/core_catalog/bindings/audio.lm2#L29193):**

  ```lm2
  audio.dsp\liquid_dsp\rresamp_rrrf_get_interp(input__q)
  ```

  **C implementation:** [rresamp.proto.c:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-274)

  Source: [liquid.h:4992](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4992) · [LMX adapter: audio.lm2:29150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29150) · [liquid.h:5051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5051) · [LMX adapter: audio.lm2:29150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29150)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b8c69fb469849d50).

  <a id="reading-method-capi_b8c69fb469849d50"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\rresamp_rrrf_get_rate`](../../docs/core_catalog/bindings/audio.lm2#L29121)

  Get rate of resampler, \(r = P/Q\) = interp/decim

  **Call shape [`rresamp_rrrf_get_rate`](../../docs/core_catalog/bindings/audio.lm2#L29121):**

  ```lm2
  audio.dsp\liquid_dsp\rresamp_rrrf_get_rate(input__q)
  ```

  **C implementation:** [rresamp.proto.c:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-262)

  Source: [liquid.h:5008](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5008) · [LMX adapter: audio.lm2:29114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29114) · [liquid.h:5051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5051) · [LMX adapter: audio.lm2:29114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29114)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4e27a3d8baed6580).

  <a id="reading-method-capi_4e27a3d8baed6580"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\rresamp_rrrf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L22996)

  Get output scaling for filter

  **Call shape [`rresamp_rrrf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L22996):**

  ```lm2
  audio.dsp\liquid_dsp\rresamp_rrrf_get_scale(input__q input__scale)
  ```

  **C implementation:** [rresamp.proto.c:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-243)

  Source: [liquid.h:4979](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4979) · [LMX adapter: audio.lm2:22988](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22988) · [liquid.h:5051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5051) · [LMX adapter: audio.lm2:22988](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22988)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6a8348fd4285e178).

  <a id="reading-method-capi_6a8348fd4285e178"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\rresamp_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L29139)

  Print resampler object internals to stdout

  **Call shape [`rresamp_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L29139):**

  ```lm2
  audio.dsp\liquid_dsp\rresamp_rrrf_print(input__q)
  ```

  **C implementation:** [rresamp.proto.c:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-217)

  Source: [liquid.h:4967](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4967) · [LMX adapter: audio.lm2:29125](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29125) · [liquid.h:5051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5051) · [LMX adapter: audio.lm2:29125](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29125)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3759a0c677a84b01).

  <a id="reading-method-capi_3759a0c677a84b01"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\rresamp_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L29146)

  Reset resampler object internals

  **Call shape [`rresamp_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L29146):**

  ```lm2
  audio.dsp\liquid_dsp\rresamp_rrrf_reset(input__q)
  ```

  **C implementation:** [rresamp.proto.c:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-225)

  Source: [liquid.h:4970](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4970) · [LMX adapter: audio.lm2:29125](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29125) · [liquid.h:5051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5051) · [LMX adapter: audio.lm2:29125](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29125)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_98a01bd46cb04fab).

  <a id="reading-method-capi_98a01bd46cb04fab"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\rresamp_rrrf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L22970)

  Set output scaling for filter, default: \( 2 w \sqrt{P/Q} \)

  **Call shape [`rresamp_rrrf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L22970):**

  ```lm2
  audio.dsp\liquid_dsp\rresamp_rrrf_set_scale(input__q input__scale)
  ```

  **C implementation:** [rresamp.proto.c:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-234)

  Source: [liquid.h:4973](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4973) · [LMX adapter: audio.lm2:22962](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22962) · [liquid.h:5051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5051) · [LMX adapter: audio.lm2:22962](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22962)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_fe2111aa7f9566d8).

  <a id="reading-method-capi_fe2111aa7f9566d8"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\rresamp_rrrf_write`](../../docs/core_catalog/bindings/audio.lm2#L22984)

  Write \(Q\) input samples (after removing greatest common divisor) into buffer, but do not compute output. This effectively updates the internal state of the resampler.

  **Call shape [`rresamp_rrrf_write`](../../docs/core_catalog/bindings/audio.lm2#L22984):**

  ```lm2
  audio.dsp\liquid_dsp\rresamp_rrrf_write(input__q input__buf)
  ```

  **C implementation:** [rresamp.proto.c:296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frresamp.proto.c&lang=en#line-296)

  Source: [liquid.h:5011](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5011) · [LMX adapter: audio.lm2:22975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22975) · [liquid.h:5051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5051) · [LMX adapter: audio.lm2:22975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22975)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_862bfba08ea95a0c).

  <a id="reading-method-capi_862bfba08ea95a0c"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

[All operator groups](../operators.en.md) · [Signal processing](audio-dsp.en.md)
