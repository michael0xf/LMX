# Filters — 1

Filters — the liquid-dsp library.

[All operator groups](../operators.en.md) · [Signal processing](audio-dsp.en.md)

An **adapter** is an LMX method that passes arguments to an external library function. Tables use that function's parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `audio.dsp`.

An FIR filter stores coefficients and input history. Prototype design prepares the coefficients; processing applies them to the stream. A filter bank contains phases or channels selected by the corresponding operation.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| liquid-dsp | [Help](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lm2) · [Example](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#example) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L4719) | Streaming filters, modulation, resampling and signal-processing primitives. |

<a id="purpose-filters"></a>
## Filters

Design filters and process sample sequences.


<a id="family-dsp-design"></a>
### Filter coefficients and prototypes

| Arguments | Meaning and use |
| --- | --- |
| `_h`, `_h_len`, `_n` | FIR coefficients and the designed filter’s length/order as specified by the function. |
| `_num_bands`, `_bands` | Frequency-band count and pairs of normalized band boundaries. |
| `_z`, `_p`, `_k`, `_za`, `_pa`, `_ka` | Zeros, poles and gain; arrays hold the input or constructed filter representation. |
| `_b`, `_a` | Transfer-function numerator and denominator coefficients. |
| `_fc`, `_as` | Frequency/bandwidth are normalized to sample rate; attenuation `_as`/`_As` and passband ripple `_ap` are in dB. |
| `_ep`, `_es` | Analog-prototype ripple/attenuation parameters. |

- [`audio.dsp\bessel_azpkf`](../../docs/core_catalog/bindings/audio.lm2#L25409)

  **Call shape [`bessel_azpkf`](../../docs/core_catalog/bindings/audio.lm2#L25409):**

  ```lm2
  audio.dsp\liquid_dsp\bessel_azpkf(input__n input__z input__p input__k)
  ```

  **C implementation:** [bessel.c:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fbessel.c&lang=en#line-66)

  Source: [liquid.h:3025](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3025) · [LMX adapter: audio.lm2:25399](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25399) · [bessel.c:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fbessel.c&lang=en#line-66)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e8591dda73442f93).

  <a id="reading-method-capi_e8591dda73442f93"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\bilinear_nd`](../../docs/core_catalog/bindings/audio.lm2#L21434)

  compute bilinear z-transform using polynomial expansion in numerator and denominator

  **Call shape [`bilinear_nd`](../../docs/core_catalog/bindings/audio.lm2#L21434):**

  ```lm2
  audio.dsp\liquid_dsp\bilinear_nd(input__b input__b_order input__a input__a_order input__m input__bd input__ad)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  b[0] + b[1]*s + ... + b[nb]*s^(nb-1)
  H(s) =   ------------------------------------
  a[0] + a[1]*s + ... + a[na]*s^(na-1)

  computes H(z) = H( s -> _m*(z-1)/(z+1) ) and expands as

  bd[0] + bd[1]*z^-1 + ... + bd[nb]*z^-n
  H(z) =   --------------------------------------
  ad[0] + ad[1]*z^-1 + ... + ad[nb]*z^-m

  </details>

  **C implementation:** [iirdes.c:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirdes.c&lang=en#line-294)

  Source: [liquid.h:3054](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3054) · [LMX adapter: audio.lm2:21417](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21417) · [liquid.h:3074](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3074) · [LMX adapter: audio.lm2:21417](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21417)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a1259b14442b0858).

  <a id="reading-method-capi_a1259b14442b0858"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\bilinear_zpkf`](../../docs/core_catalog/bindings/audio.lm2#L21459)

  convert analog z/p/k form to discrete z/p/k form (bilinear z-transform)

  **Call shape [`bilinear_zpkf`](../../docs/core_catalog/bindings/audio.lm2#L21459):**

  ```lm2
  audio.dsp\liquid_dsp\bilinear_zpkf(input__za input__nza input__pa input__npa input__ka input__m input__zd input__pd input__kd)
  ```

  **C implementation:** [iirdes.c:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirdes.c&lang=en#line-228)

  Source: [liquid.h:3035](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3035) · [LMX adapter: audio.lm2:21439](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21439) · [liquid.h:3044](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3044) · [LMX adapter: audio.lm2:21439](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21439)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_554dcec41d329119).

  <a id="reading-method-capi_554dcec41d329119"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\butter_azpkf`](../../docs/core_catalog/bindings/audio.lm2#L25423)

  compute analog zeros, poles, gain for specific filter types

  **Call shape [`butter_azpkf`](../../docs/core_catalog/bindings/audio.lm2#L25423):**

  ```lm2
  audio.dsp\liquid_dsp\butter_azpkf(input__n input__za input__pa input__ka)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Compute analog zeros, poles, gain of low-pass Butterworth
  filter, grouping complex conjugates together. If filter
  order is odd, the single real pole (-1) is at the end of
  the array.  There are no zeros for the analog Butterworth
  filter.  The gain is unity.

  </details>

  **C implementation:** [butter.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fbutter.c&lang=en#line-44)

  Source: [butter.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fbutter.c&lang=en#line-35) · [liquid.h:3004](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3004) · [LMX adapter: audio.lm2:25413](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25413)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4f9f84af1e6789c1).

  <a id="reading-method-capi_4f9f84af1e6789c1"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\cheby1_azpkf`](../../docs/core_catalog/bindings/audio.lm2#L24740)

  Compute analog zeros, poles, gain of low-pass Chebyshev Type I filter, grouping complex conjugates together. If the filter order is odd, the single real pole is at the end of the array. There are no zeros for the analog Chebyshev Type I filter. _za : output analog zeros [length: 0] _pa : output analog poles [length: _n] _ka : output analog gain

  **Call shape [`cheby1_azpkf`](../../docs/core_catalog/bindings/audio.lm2#L24740):**

  ```lm2
  audio.dsp\liquid_dsp\cheby1_azpkf(input__n input__ep input__z input__p input__k)
  ```

  **C implementation:** [cheby1.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fcheby1.c&lang=en#line-46)

  Source: [cheby1.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fcheby1.c&lang=en#line-36) · [liquid.h:3009](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3009) · [LMX adapter: audio.lm2:24725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24725)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a10b9b53f1706679).

  <a id="reading-method-capi_a10b9b53f1706679"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\cheby2_azpkf`](../../docs/core_catalog/bindings/audio.lm2#L24758)

  Compute analog zeros, poles, gain of low-pass Chebyshev Type II filter, grouping complex conjugates together. If the filter order is odd, the single real pole is at the end of the array. _ep : epsilon, related to stop-band ripple _za : output analog zeros [length: 2*floor(_n/2)] _pa : output analog poles [length: _n] _ka : output analog gain

  **Call shape [`cheby2_azpkf`](../../docs/core_catalog/bindings/audio.lm2#L24758):**

  ```lm2
  audio.dsp\liquid_dsp\cheby2_azpkf(input__n input__es input__z input__p input__k)
  ```

  **C implementation:** [cheby2.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fcheby2.c&lang=en#line-45)

  Source: [cheby2.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fcheby2.c&lang=en#line-36) · [liquid.h:3014](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3014) · [LMX adapter: audio.lm2:24744](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24744)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6a944c468b94ea0a).

  <a id="reading-method-capi_6a944c468b94ea0a"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\ellip_azpkf`](../../docs/core_catalog/bindings/audio.lm2#L24654)

  **Call shape [`ellip_azpkf`](../../docs/core_catalog/bindings/audio.lm2#L24654):**

  ```lm2
  audio.dsp\liquid_dsp\ellip_azpkf(input__n input__ep input__es input__z input__p input__k)
  ```

  **C implementation:** [ellip.c:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fellip.c&lang=en#line-272)

  Source: [liquid.h:3019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3019) · [LMX adapter: audio.lm2:24642](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24642)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_78c9e821953c357d).

  <a id="reading-method-capi_78c9e821953c357d"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\estimate_req_filter_As`](../../docs/core_catalog/bindings/audio.lm2#L14122)

  estimate filter stop-band attenuation given

  **Call shape [`estimate_req_filter_As`](../../docs/core_catalog/bindings/audio.lm2#L14122):**

  ```lm2
  audio.dsp\liquid_dsp\estimate_req_filter_As(input__df input__n)
  ```

  **C implementation:** [firdes.c:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdes.c&lang=en#line-104)

  Source: [firdes.c:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdes.c&lang=en#line-101) · [liquid.h:2633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2633) · [LMX adapter: audio.lm2:14114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14114)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_304773b099bbff06).

  <a id="reading-method-capi_304773b099bbff06"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\estimate_req_filter_df`](../../docs/core_catalog/bindings/audio.lm2#L14110)

  estimate filter transition bandwidth given

  **Call shape [`estimate_req_filter_df`](../../docs/core_catalog/bindings/audio.lm2#L14110):**

  ```lm2
  audio.dsp\liquid_dsp\estimate_req_filter_df(input__as input__n)
  ```

  **C implementation:** [firdes.c:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdes.c&lang=en#line-144)

  Source: [firdes.c:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdes.c&lang=en#line-141) · [liquid.h:2639](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2639) · [LMX adapter: audio.lm2:14102](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14102)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3817db546ee56c8a).

  <a id="reading-method-capi_3817db546ee56c8a"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\estimate_req_filter_len`](../../docs/core_catalog/bindings/audio.lm2#L8025)

  estimate required filter length given

  **Call shape [`estimate_req_filter_len`](../../docs/core_catalog/bindings/audio.lm2#L8025):**

  ```lm2
  audio.dsp\liquid_dsp\estimate_req_filter_len(input__df input__as)
  ```

  <a id="worked-capi_eb9be579328cbcb8"></a>
  **LMX example · `estimate_req_filter_len`**

  Set a transition width of 0.1 and 60 dB of attenuation.

  ```lm2
  float:
      transition := 0.1, attenuation := 60.0
  taps :uint audio.dsp\liquid_dsp\estimate_req_filter_len(transition attenuation)
  ```

  The estimated number of filter coefficients is stored in `taps`.

  <details>
  <summary>Details from the library documentation</summary>

  estimate required filter length given transition bandwidth and
  stop-band attenuation

  </details>

  **C implementation:** [firdes.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdes.c&lang=en#line-76)

  Source: [firdes.c:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdes.c&lang=en#line-72) · [liquid.h:2627](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2627) · [LMX adapter: audio.lm2:8018](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8018)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_eb9be579328cbcb8).

  <a id="reading-method-capi_eb9be579328cbcb8"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\fir_group_delay`](../../docs/core_catalog/bindings/audio.lm2#L19429)

  Compute group delay for an FIR filter

  **Call shape [`fir_group_delay`](../../docs/core_catalog/bindings/audio.lm2#L19429):**

  ```lm2
  audio.dsp\liquid_dsp\fir_group_delay(input__h input__n input__fc)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Compute group delay for a FIR filter

  </details>

  **C implementation:** [group_delay.c:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fgroup_delay.c&lang=en#line-34)

  Source: [group_delay.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fgroup_delay.c&lang=en#line-30) · [liquid.h:2858](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2858) · [LMX adapter: audio.lm2:19419](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19419)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1b43c664e25119e7).

  <a id="reading-method-capi_1b43c664e25119e7"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firdespm_copy`](../../docs/core_catalog/bindings/audio.lm2#L7124)

  Copy object including all internal objects and state

  **Call shape [`firdespm_copy`](../../docs/core_catalog/bindings/audio.lm2#L7124):**

  ```lm2
  audio.dsp\liquid_dsp\firdespm_copy(input__q)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  copy object

  </details>

  **C implementation:** [firdespm.c:413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdespm.c&lang=en#line-413)

  Source: [firdespm.c:412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdespm.c&lang=en#line-412) · [liquid.h:2741](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2741) · [LMX adapter: audio.lm2:7118](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7118)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_bb4dbade6409eccb).

  <a id="reading-method-capi_bb4dbade6409eccb"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firdespm_create`](../../docs/core_catalog/bindings/audio.lm2#L26135)

  create firdespm object

  **Call shape [`firdespm_create`](../../docs/core_catalog/bindings/audio.lm2#L26135):**

  ```lm2
  audio.dsp\liquid_dsp\firdespm_create(input__h_len input__num_bands input__bands input__des input__weights input__wtype input__btype)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  create firdespm object

  </details>

  **C implementation:** [firdespm.c:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdespm.c&lang=en#line-221)

  Source: [firdespm.c:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdespm.c&lang=en#line-213) · [liquid.h:2711](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2711) · [LMX adapter: audio.lm2:26120](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26120)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_96c41cbdcc9f0b4d).

  <a id="reading-method-capi_96c41cbdcc9f0b4d"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firdespm_create_callback`](../../docs/core_catalog/bindings/audio.lm2#L26115)

  create firdespm object with user-defined callback

  **Call shape [`firdespm_create_callback`](../../docs/core_catalog/bindings/audio.lm2#L26115):**

  ```lm2
  audio.dsp\liquid_dsp\firdespm_create_callback(input__h_len input__num_bands input__bands input__btype input__callback input__userdata)
  ```

  **C implementation:** [firdespm.c:329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdespm.c&lang=en#line-329)

  Source: [firdespm.c:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdespm.c&lang=en#line-322) · [liquid.h:2727](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2727) · [LMX adapter: audio.lm2:26100](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26100)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a3d0a2380c94daf5).

  <a id="reading-method-capi_a3d0a2380c94daf5"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firdespm_destroy`](../../docs/core_catalog/bindings/audio.lm2#L7134)

  destroy firdespm object

  **Call shape [`firdespm_destroy`](../../docs/core_catalog/bindings/audio.lm2#L7134):**

  ```lm2
  audio.dsp\liquid_dsp\firdespm_destroy(input__q)
  ```

  **C implementation:** [firdespm.c:445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdespm.c&lang=en#line-445)

  Source: [firdespm.c:444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdespm.c&lang=en#line-444) · [liquid.h:2744](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2744) · [LMX adapter: audio.lm2:7128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7128)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_71229ecd289604ad).

  <a id="reading-method-capi_71229ecd289604ad"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firdespm_execute`](../../docs/core_catalog/bindings/audio.lm2#L12515)

  execute filter design, storing result in _h

  **Call shape [`firdespm_execute`](../../docs/core_catalog/bindings/audio.lm2#L12515):**

  ```lm2
  audio.dsp\liquid_dsp\firdespm_execute(input__q input__h)
  ```

  **C implementation:** [firdespm.c:501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdespm.c&lang=en#line-501)

  Source: [firdespm.c:500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdespm.c&lang=en#line-500) · [liquid.h:2750](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2750) · [LMX adapter: audio.lm2:12507](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12507)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_692dc3774c859e47).

  <a id="reading-method-capi_692dc3774c859e47"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firdespm_lowpass`](../../docs/core_catalog/bindings/audio.lm2#L24595)

  run filter design for basic low-pass filter

  **Call shape [`firdespm_lowpass`](../../docs/core_catalog/bindings/audio.lm2#L24595):**

  ```lm2
  audio.dsp\liquid_dsp\firdespm_lowpass(input__n input__fc input__as input__mu input__h)
  ```

  **C implementation:** [firdespm.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdespm.c&lang=en#line-168)

  Source: [firdespm.c:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdespm.c&lang=en#line-162) · [liquid.h:2686](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2686) · [LMX adapter: audio.lm2:24583](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24583)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_7e1cc6403337e06f).

  <a id="reading-method-capi_7e1cc6403337e06f"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firdespm_print`](../../docs/core_catalog/bindings/audio.lm2#L7140)

  print firdespm object internals

  **Call shape [`firdespm_print`](../../docs/core_catalog/bindings/audio.lm2#L7140):**

  ```lm2
  audio.dsp\liquid_dsp\firdespm_print(input__q)
  ```

  **C implementation:** [firdespm.c:475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdespm.c&lang=en#line-475)

  Source: [firdespm.c:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdespm.c&lang=en#line-474) · [liquid.h:2747](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2747) · [LMX adapter: audio.lm2:7128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7128)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4d7c8b9860de0d24).

  <a id="reading-method-capi_4d7c8b9860de0d24"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firdespm_run`](../../docs/core_catalog/bindings/audio.lm2#L26157)

  run filter design (full life cycle of object)

  **Call shape [`firdespm_run`](../../docs/core_catalog/bindings/audio.lm2#L26157):**

  ```lm2
  audio.dsp\liquid_dsp\firdespm_run(input__h_len input__num_bands input__bands input__des input__weights input__wtype input__btype input__h)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  run filter design (full life cycle of object)

  </details>

  **C implementation:** [firdespm.c:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdespm.c&lang=en#line-142)

  Source: [firdespm.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdespm.c&lang=en#line-133) · [liquid.h:2668](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2668) · [LMX adapter: audio.lm2:26140](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26140)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5bda7d239b80cf19).

  <a id="reading-method-capi_5bda7d239b80cf19"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\iir_group_delay`](../../docs/core_catalog/bindings/audio.lm2#L19713)

  Compute group delay for an IIR filter

  **Call shape [`iir_group_delay`](../../docs/core_catalog/bindings/audio.lm2#L19713):**

  ```lm2
  audio.dsp\liquid_dsp\iir_group_delay(input__b input__nb input__a input__na input__fc)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Compute group delay for an IIR filter

  </details>

  **C implementation:** [group_delay.c:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fgroup_delay.c&lang=en#line-64)

  Source: [group_delay.c:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fgroup_delay.c&lang=en#line-58) · [liquid.h:2866](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2866) · [LMX adapter: audio.lm2:19699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19699)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_13ef2e1524925e2c).

  <a id="reading-method-capi_13ef2e1524925e2c"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

<a id="family-dsp-firdecim"></a>
### FIR decimation

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_x`, `_y`, `_n` | One output sample requires M input samples. In `execute_block`, `_n` counts outputs: input `_n×M`, output `_n`. |
| `_h`, `_h_len` | Filter coefficients and their count. |
| `_M` | Integer sample-rate change factor. |
| `_type`, `_m`, `_beta`, `_dt` | Prototype type; for pulse-shaping filters, `_k` is samples per symbol, `_m` delay in symbols, `_beta` roll-off, and `_dt`/`_mu` a fractional-sample offset. |
| `_fc`, `_as` | Frequency/bandwidth are normalized to sample rate; attenuation `_as`/`_As` and passband ripple `_ap` are in dB. |
| `_scale` | Output-sample scale: a value for `set_scale`, a result location for `get_scale`. |

- [`audio.dsp\firdecim_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L6995)

  Copy object including all internal objects and state

  **Call shape [`firdecim_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L6995):**

  ```lm2
  audio.dsp\liquid_dsp\firdecim_cccf_copy(input__q)
  ```

  **C implementation:** [firdecim.proto.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdecim.proto.c&lang=en#line-152)

  Source: [liquid.h:4577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4577) · [LMX adapter: audio.lm2:6989](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6989) · [liquid.h:4641](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4641) · [LMX adapter: audio.lm2:6989](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6989)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_97192eb7da135086).

  <a id="reading-method-capi_97192eb7da135086"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firdecim_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L25438)

  Create decimator from external coefficients

  **Call shape [`firdecim_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L25438):**

  ```lm2
  audio.dsp\liquid_dsp\firdecim_cccf_create(input__M input__h input__h_len)
  ```

  **C implementation:** [firdecim.proto.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdecim.proto.c&lang=en#line-44)

  Source: [liquid.h:4548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4548) · [LMX adapter: audio.lm2:25428](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25428) · [liquid.h:4641](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4641) · [LMX adapter: audio.lm2:25428](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25428)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e9940a60898b3349).

  <a id="reading-method-capi_e9940a60898b3349"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firdecim_cccf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L25578)

  Create decimator from filter prototype prototype (Kaiser-Bessel windowed-sinc function)

  **Call shape [`firdecim_cccf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L25578):**

  ```lm2
  audio.dsp\liquid_dsp\firdecim_cccf_create_kaiser(input__M input__m input__as)
  ```

  **C implementation:** [firdecim.proto.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdecim.proto.c&lang=en#line-85)

  Source: [liquid.h:4556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4556) · [LMX adapter: audio.lm2:25569](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25569) · [liquid.h:4641](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4641) · [LMX adapter: audio.lm2:25569](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25569)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9967a2d7665512dd).

  <a id="reading-method-capi_9967a2d7665512dd"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firdecim_cccf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L15801)

  Create decimator object from filter prototype

  **Call shape [`firdecim_cccf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L15801):**

  ```lm2
  audio.dsp\liquid_dsp\firdecim_cccf_create_prototype(input__type input__M input__m input__beta input__dt)
  ```

  **C implementation:** [firdecim.proto.c:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdecim.proto.c&lang=en#line-119)

  Source: [liquid.h:4565](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4565) · [LMX adapter: audio.lm2:15789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15789) · [liquid.h:4641](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4641) · [LMX adapter: audio.lm2:15789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15789)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_7dec186c7f75cbe4).

  <a id="reading-method-capi_7dec186c7f75cbe4"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firdecim_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L7005)

  Destroy decimator object, freeing all internal memory

  **Call shape [`firdecim_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L7005):**

  ```lm2
  audio.dsp\liquid_dsp\firdecim_cccf_destroy(input__q)
  ```

  **C implementation:** [firdecim.proto.c:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdecim.proto.c&lang=en#line-173)

  Source: [liquid.h:4580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4580) · [LMX adapter: audio.lm2:6999](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6999) · [liquid.h:4641](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4641) · [LMX adapter: audio.lm2:6999](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6999)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b47ec788c0e4afe6).

  <a id="reading-method-capi_b47ec788c0e4afe6"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firdecim_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L12339)

  Execute decimator on _M input samples

  **Call shape [`firdecim_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L12339):**

  ```lm2
  audio.dsp\liquid_dsp\firdecim_cccf_execute(input__q input__x input__y)
  ```

  **C implementation:** [firdecim.proto.c:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdecim.proto.c&lang=en#line-251)

  Source: [liquid.h:4613](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4613) · [LMX adapter: audio.lm2:12330](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12330) · [liquid.h:4641](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4641) · [LMX adapter: audio.lm2:12330](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12330)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f3f911a9ef66fc55).

  <a id="reading-method-capi_f3f911a9ef66fc55"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firdecim_cccf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L12356)

  Execute decimator on block of _n*_M input samples

  **Call shape [`firdecim_cccf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L12356):**

  ```lm2
  audio.dsp\liquid_dsp\firdecim_cccf_execute_block(input__q input__x input__n input__y)
  ```

  **C implementation:** [firdecim.proto.c:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdecim.proto.c&lang=en#line-279)

  Source: [liquid.h:4621](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4621) · [LMX adapter: audio.lm2:12344](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12344) · [liquid.h:4641](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4641) · [LMX adapter: audio.lm2:12344](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12344)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f860f3cddd4a5c0d).

  <a id="reading-method-capi_f860f3cddd4a5c0d"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firdecim_cccf_freqresp`](../../docs/core_catalog/bindings/audio.lm2#L12299)

  Compute complex frequency response \(H\) of decimator on prototype filter coefficients at a specific frequency \(f_c\)

  **Call shape [`firdecim_cccf_freqresp`](../../docs/core_catalog/bindings/audio.lm2#L12299):**

  ```lm2
  audio.dsp\liquid_dsp\firdecim_cccf_freqresp(input__q input__fc input__H)
  ```

  **C implementation:** [firdecim.proto.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdecim.proto.c&lang=en#line-230)

  Source: [liquid.h:4604](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4604) · [LMX adapter: audio.lm2:12288](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12288) · [liquid.h:4641](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4641) · [LMX adapter: audio.lm2:12288](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12288)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9ecdc271cdf86742).

  <a id="reading-method-capi_9ecdc271cdf86742"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firdecim_cccf_get_decim_rate`](../../docs/core_catalog/bindings/audio.lm2#L7027)

  Get decimation rate as an integer value

  **Call shape [`firdecim_cccf_get_decim_rate`](../../docs/core_catalog/bindings/audio.lm2#L7027):**

  ```lm2
  audio.dsp\liquid_dsp\firdecim_cccf_get_decim_rate(input__q)
  ```

  <a id="worked-capi_43a1f9bca8c567ee"></a>
  **LMX example · `firdecim_cccf_get_decim_rate`**

  Compare the result of `firdecim_cccf_get_decim_rate` with a threshold of 16, including the boundary.

  ```lm2
  measured :uint audio.dsp\liquid_dsp\firdecim_cccf_get_decim_rate(_q)
  atLeast16 :int (measured >= 16)
  ```

  The test is false for 15 and true for 16. The measured value remains available.

  **C implementation:** [firdecim.proto.c:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdecim.proto.c&lang=en#line-200)

  Source: [liquid.h:4589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4589) · [LMX adapter: audio.lm2:7021](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7021) · [liquid.h:4641](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4641) · [LMX adapter: audio.lm2:7021](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7021)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_43a1f9bca8c567ee).

  <a id="reading-method-capi_43a1f9bca8c567ee"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firdecim_cccf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L12325)

  Get output scaling for decimator

  **Call shape [`firdecim_cccf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L12325):**

  ```lm2
  audio.dsp\liquid_dsp\firdecim_cccf_get_scale(input__q input__scale)
  ```

  **C implementation:** [firdecim.proto.c:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdecim.proto.c&lang=en#line-218)

  Source: [liquid.h:4598](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4598) · [LMX adapter: audio.lm2:12317](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12317) · [liquid.h:4641](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4641) · [LMX adapter: audio.lm2:12317](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12317)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_90d699eb4a2cfbc8).

  <a id="reading-method-capi_90d699eb4a2cfbc8"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firdecim_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L7011)

  Print decimator object properties to stdout

  **Call shape [`firdecim_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L7011):**

  ```lm2
  audio.dsp\liquid_dsp\firdecim_cccf_print(input__q)
  ```

  **C implementation:** [firdecim.proto.c:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdecim.proto.c&lang=en#line-183)

  Source: [liquid.h:4583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4583) · [LMX adapter: audio.lm2:6999](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6999) · [liquid.h:4641](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4641) · [LMX adapter: audio.lm2:6999](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6999)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4ca4a5e038cc8085).

  <a id="reading-method-capi_4ca4a5e038cc8085"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firdecim_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L7017)

  Reset decimator object internal state

  **Call shape [`firdecim_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L7017):**

  ```lm2
  audio.dsp\liquid_dsp\firdecim_cccf_reset(input__q)
  ```

  **C implementation:** [firdecim.proto.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdecim.proto.c&lang=en#line-194)

  Source: [liquid.h:4586](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4586) · [LMX adapter: audio.lm2:6999](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6999) · [liquid.h:4641](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4641) · [LMX adapter: audio.lm2:6999](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6999)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4461b9b06b8173b5).

  <a id="reading-method-capi_4461b9b06b8173b5"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firdecim_cccf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L12312)

  Set output scaling for decimator

  **Call shape [`firdecim_cccf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L12312):**

  ```lm2
  audio.dsp\liquid_dsp\firdecim_cccf_set_scale(input__q input__scale)
  ```

  **C implementation:** [firdecim.proto.c:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdecim.proto.c&lang=en#line-208)

  Source: [liquid.h:4592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4592) · [LMX adapter: audio.lm2:12304](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12304) · [liquid.h:4641](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4641) · [LMX adapter: audio.lm2:12304](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12304)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3d5afbe28d01f304).

  <a id="reading-method-capi_3d5afbe28d01f304"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firdecim_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L7038)

  Copy object including all internal objects and state

  **Call shape [`firdecim_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L7038):**

  ```lm2
  audio.dsp\liquid_dsp\firdecim_crcf_copy(input__q)
  ```

  **C implementation:** [firdecim.proto.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdecim.proto.c&lang=en#line-152)

  Source: [liquid.h:4577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4577) · [LMX adapter: audio.lm2:7032](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7032) · [liquid.h:4636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4636) · [LMX adapter: audio.lm2:7032](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7032)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e846c940f557f308).

  <a id="reading-method-capi_e846c940f557f308"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firdecim_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L25143)

  Create decimator from external coefficients

  **Call shape [`firdecim_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L25143):**

  ```lm2
  audio.dsp\liquid_dsp\firdecim_crcf_create(input__M input__h input__h_len)
  ```

  **C implementation:** [firdecim.proto.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdecim.proto.c&lang=en#line-44)

  Source: [liquid.h:4548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4548) · [LMX adapter: audio.lm2:25133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25133) · [liquid.h:4636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4636) · [LMX adapter: audio.lm2:25133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25133)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4177991bc4a8fdff).

  <a id="reading-method-capi_4177991bc4a8fdff"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firdecim_crcf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L25591)

  Create decimator from filter prototype prototype (Kaiser-Bessel windowed-sinc function)

  **Call shape [`firdecim_crcf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L25591):**

  ```lm2
  audio.dsp\liquid_dsp\firdecim_crcf_create_kaiser(input__M input__m input__as)
  ```

  **C implementation:** [firdecim.proto.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdecim.proto.c&lang=en#line-85)

  Source: [liquid.h:4556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4556) · [LMX adapter: audio.lm2:25582](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25582) · [liquid.h:4636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4636) · [LMX adapter: audio.lm2:25582](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25582)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ce2be486104e0cd8).

  <a id="reading-method-capi_ce2be486104e0cd8"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firdecim_crcf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L15817)

  Create decimator object from filter prototype

  **Call shape [`firdecim_crcf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L15817):**

  ```lm2
  audio.dsp\liquid_dsp\firdecim_crcf_create_prototype(input__type input__M input__m input__beta input__dt)
  ```

  **C implementation:** [firdecim.proto.c:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdecim.proto.c&lang=en#line-119)

  Source: [liquid.h:4565](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4565) · [LMX adapter: audio.lm2:15805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15805) · [liquid.h:4636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4636) · [LMX adapter: audio.lm2:15805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15805)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3e24172ee38357cb).

  <a id="reading-method-capi_3e24172ee38357cb"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firdecim_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L7048)

  Destroy decimator object, freeing all internal memory

  **Call shape [`firdecim_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L7048):**

  ```lm2
  audio.dsp\liquid_dsp\firdecim_crcf_destroy(input__q)
  ```

  **C implementation:** [firdecim.proto.c:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdecim.proto.c&lang=en#line-173)

  Source: [liquid.h:4580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4580) · [LMX adapter: audio.lm2:7042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7042) · [liquid.h:4636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4636) · [LMX adapter: audio.lm2:7042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7042)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_efd82ef042988b72).

  <a id="reading-method-capi_efd82ef042988b72"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firdecim_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L12412)

  Execute decimator on _M input samples

  **Call shape [`firdecim_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L12412):**

  ```lm2
  audio.dsp\liquid_dsp\firdecim_crcf_execute(input__q input__x input__y)
  ```

  **C implementation:** [firdecim.proto.c:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdecim.proto.c&lang=en#line-251)

  Source: [liquid.h:4613](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4613) · [LMX adapter: audio.lm2:12403](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12403) · [liquid.h:4636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4636) · [LMX adapter: audio.lm2:12403](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12403)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_8214ec16e602449d).

  <a id="reading-method-capi_8214ec16e602449d"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firdecim_crcf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L12429)

  Execute decimator on block of _n*_M input samples

  **Call shape [`firdecim_crcf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L12429):**

  ```lm2
  audio.dsp\liquid_dsp\firdecim_crcf_execute_block(input__q input__x input__n input__y)
  ```

  **C implementation:** [firdecim.proto.c:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdecim.proto.c&lang=en#line-279)

  Source: [liquid.h:4621](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4621) · [LMX adapter: audio.lm2:12417](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12417) · [liquid.h:4636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4636) · [LMX adapter: audio.lm2:12417](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12417)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_14bb40872ad0141e).

  <a id="reading-method-capi_14bb40872ad0141e"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firdecim_crcf_freqresp`](../../docs/core_catalog/bindings/audio.lm2#L12385)

  Compute complex frequency response \(H\) of decimator on prototype filter coefficients at a specific frequency \(f_c\)

  **Call shape [`firdecim_crcf_freqresp`](../../docs/core_catalog/bindings/audio.lm2#L12385):**

  ```lm2
  audio.dsp\liquid_dsp\firdecim_crcf_freqresp(input__q input__fc input__H)
  ```

  **C implementation:** [firdecim.proto.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdecim.proto.c&lang=en#line-230)

  Source: [liquid.h:4604](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4604) · [LMX adapter: audio.lm2:12374](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12374) · [liquid.h:4636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4636) · [LMX adapter: audio.lm2:12374](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12374)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9286f98adf6f5ab1).

  <a id="reading-method-capi_9286f98adf6f5ab1"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firdecim_crcf_get_decim_rate`](../../docs/core_catalog/bindings/audio.lm2#L7070)

  Get decimation rate as an integer value

  **Call shape [`firdecim_crcf_get_decim_rate`](../../docs/core_catalog/bindings/audio.lm2#L7070):**

  ```lm2
  audio.dsp\liquid_dsp\firdecim_crcf_get_decim_rate(input__q)
  ```

  **C implementation:** [firdecim.proto.c:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdecim.proto.c&lang=en#line-200)

  Source: [liquid.h:4589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4589) · [LMX adapter: audio.lm2:7064](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7064) · [liquid.h:4636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4636) · [LMX adapter: audio.lm2:7064](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7064)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_37d42b1b06fd4018).

  <a id="reading-method-capi_37d42b1b06fd4018"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firdecim_crcf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L12398)

  Get output scaling for decimator

  **Call shape [`firdecim_crcf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L12398):**

  ```lm2
  audio.dsp\liquid_dsp\firdecim_crcf_get_scale(input__q input__scale)
  ```

  **C implementation:** [firdecim.proto.c:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdecim.proto.c&lang=en#line-218)

  Source: [liquid.h:4598](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4598) · [LMX adapter: audio.lm2:12390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12390) · [liquid.h:4636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4636) · [LMX adapter: audio.lm2:12390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12390)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2d671f2fbae486f5).

  <a id="reading-method-capi_2d671f2fbae486f5"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firdecim_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L7054)

  Print decimator object properties to stdout

  **Call shape [`firdecim_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L7054):**

  ```lm2
  audio.dsp\liquid_dsp\firdecim_crcf_print(input__q)
  ```

  **C implementation:** [firdecim.proto.c:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdecim.proto.c&lang=en#line-183)

  Source: [liquid.h:4583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4583) · [LMX adapter: audio.lm2:7042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7042) · [liquid.h:4636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4636) · [LMX adapter: audio.lm2:7042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7042)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_10474ddbf702bace).

  <a id="reading-method-capi_10474ddbf702bace"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firdecim_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L7060)

  Reset decimator object internal state

  **Call shape [`firdecim_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L7060):**

  ```lm2
  audio.dsp\liquid_dsp\firdecim_crcf_reset(input__q)
  ```

  **C implementation:** [firdecim.proto.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdecim.proto.c&lang=en#line-194)

  Source: [liquid.h:4586](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4586) · [LMX adapter: audio.lm2:7042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7042) · [liquid.h:4636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4636) · [LMX adapter: audio.lm2:7042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7042)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_713568c67c7ea037).

  <a id="reading-method-capi_713568c67c7ea037"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firdecim_crcf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L12369)

  Set output scaling for decimator

  **Call shape [`firdecim_crcf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L12369):**

  ```lm2
  audio.dsp\liquid_dsp\firdecim_crcf_set_scale(input__q input__scale)
  ```

  **C implementation:** [firdecim.proto.c:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdecim.proto.c&lang=en#line-208)

  Source: [liquid.h:4592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4592) · [LMX adapter: audio.lm2:12361](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12361) · [liquid.h:4636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4636) · [LMX adapter: audio.lm2:12361](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12361)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a18a25c3b8748102).

  <a id="reading-method-capi_a18a25c3b8748102"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firdecim_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L7081)

  Copy object including all internal objects and state

  **Call shape [`firdecim_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L7081):**

  ```lm2
  audio.dsp\liquid_dsp\firdecim_rrrf_copy(input__q)
  ```

  **C implementation:** [firdecim.proto.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdecim.proto.c&lang=en#line-152)

  Source: [liquid.h:4577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4577) · [LMX adapter: audio.lm2:7075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7075) · [liquid.h:4631](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4631) · [LMX adapter: audio.lm2:7075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7075)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_297dfe1aafb08a68).

  <a id="reading-method-capi_297dfe1aafb08a68"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firdecim_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L25157)

  Create decimator from external coefficients

  **Call shape [`firdecim_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L25157):**

  ```lm2
  audio.dsp\liquid_dsp\firdecim_rrrf_create(input__M input__h input__h_len)
  ```

  **C implementation:** [firdecim.proto.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdecim.proto.c&lang=en#line-44)

  Source: [liquid.h:4548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4548) · [LMX adapter: audio.lm2:25147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25147) · [liquid.h:4631](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4631) · [LMX adapter: audio.lm2:25147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25147)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a0b1d25d5b93c918).

  <a id="reading-method-capi_a0b1d25d5b93c918"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firdecim_rrrf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L25604)

  Create decimator from filter prototype prototype (Kaiser-Bessel windowed-sinc function)

  **Call shape [`firdecim_rrrf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L25604):**

  ```lm2
  audio.dsp\liquid_dsp\firdecim_rrrf_create_kaiser(input__M input__m input__as)
  ```

  **C implementation:** [firdecim.proto.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdecim.proto.c&lang=en#line-85)

  Source: [liquid.h:4556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4556) · [LMX adapter: audio.lm2:25595](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25595) · [liquid.h:4631](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4631) · [LMX adapter: audio.lm2:25595](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25595)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2b75c04380456813).

  <a id="reading-method-capi_2b75c04380456813"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firdecim_rrrf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L15833)

  Create decimator object from filter prototype

  **Call shape [`firdecim_rrrf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L15833):**

  ```lm2
  audio.dsp\liquid_dsp\firdecim_rrrf_create_prototype(input__type input__M input__m input__beta input__dt)
  ```

  **C implementation:** [firdecim.proto.c:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdecim.proto.c&lang=en#line-119)

  Source: [liquid.h:4565](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4565) · [LMX adapter: audio.lm2:15821](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15821) · [liquid.h:4631](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4631) · [LMX adapter: audio.lm2:15821](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15821)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2772fb9056953d82).

  <a id="reading-method-capi_2772fb9056953d82"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firdecim_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L7091)

  Destroy decimator object, freeing all internal memory

  **Call shape [`firdecim_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L7091):**

  ```lm2
  audio.dsp\liquid_dsp\firdecim_rrrf_destroy(input__q)
  ```

  **C implementation:** [firdecim.proto.c:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdecim.proto.c&lang=en#line-173)

  Source: [liquid.h:4580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4580) · [LMX adapter: audio.lm2:7085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7085) · [liquid.h:4631](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4631) · [LMX adapter: audio.lm2:7085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7085)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_34bc7991a1537c45).

  <a id="reading-method-capi_34bc7991a1537c45"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firdecim_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L12485)

  Execute decimator on _M input samples

  **Call shape [`firdecim_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L12485):**

  ```lm2
  audio.dsp\liquid_dsp\firdecim_rrrf_execute(input__q input__x input__y)
  ```

  **C implementation:** [firdecim.proto.c:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdecim.proto.c&lang=en#line-251)

  Source: [liquid.h:4613](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4613) · [LMX adapter: audio.lm2:12476](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12476) · [liquid.h:4631](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4631) · [LMX adapter: audio.lm2:12476](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12476)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f2f31dbcaece6ff6).

  <a id="reading-method-capi_f2f31dbcaece6ff6"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firdecim_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L12502)

  Execute decimator on block of _n*_M input samples

  **Call shape [`firdecim_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L12502):**

  ```lm2
  audio.dsp\liquid_dsp\firdecim_rrrf_execute_block(input__q input__x input__n input__y)
  ```

  **C implementation:** [firdecim.proto.c:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdecim.proto.c&lang=en#line-279)

  Source: [liquid.h:4621](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4621) · [LMX adapter: audio.lm2:12490](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12490) · [liquid.h:4631](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4631) · [LMX adapter: audio.lm2:12490](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12490)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ef92ff90a27310c8).

  <a id="reading-method-capi_ef92ff90a27310c8"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firdecim_rrrf_freqresp`](../../docs/core_catalog/bindings/audio.lm2#L12458)

  Compute complex frequency response \(H\) of decimator on prototype filter coefficients at a specific frequency \(f_c\)

  **Call shape [`firdecim_rrrf_freqresp`](../../docs/core_catalog/bindings/audio.lm2#L12458):**

  ```lm2
  audio.dsp\liquid_dsp\firdecim_rrrf_freqresp(input__q input__fc input__H)
  ```

  **C implementation:** [firdecim.proto.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdecim.proto.c&lang=en#line-230)

  Source: [liquid.h:4604](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4604) · [LMX adapter: audio.lm2:12447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12447) · [liquid.h:4631](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4631) · [LMX adapter: audio.lm2:12447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12447)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_76e066e51c2d43d1).

  <a id="reading-method-capi_76e066e51c2d43d1"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firdecim_rrrf_get_decim_rate`](../../docs/core_catalog/bindings/audio.lm2#L7113)

  Get decimation rate as an integer value

  **Call shape [`firdecim_rrrf_get_decim_rate`](../../docs/core_catalog/bindings/audio.lm2#L7113):**

  ```lm2
  audio.dsp\liquid_dsp\firdecim_rrrf_get_decim_rate(input__q)
  ```

  **C implementation:** [firdecim.proto.c:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdecim.proto.c&lang=en#line-200)

  Source: [liquid.h:4589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4589) · [LMX adapter: audio.lm2:7107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7107) · [liquid.h:4631](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4631) · [LMX adapter: audio.lm2:7107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7107)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d25f849dc60c77fd).

  <a id="reading-method-capi_d25f849dc60c77fd"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firdecim_rrrf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L12471)

  Get output scaling for decimator

  **Call shape [`firdecim_rrrf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L12471):**

  ```lm2
  audio.dsp\liquid_dsp\firdecim_rrrf_get_scale(input__q input__scale)
  ```

  **C implementation:** [firdecim.proto.c:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdecim.proto.c&lang=en#line-218)

  Source: [liquid.h:4598](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4598) · [LMX adapter: audio.lm2:12463](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12463) · [liquid.h:4631](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4631) · [LMX adapter: audio.lm2:12463](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12463)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0af6cd4de998e774).

  <a id="reading-method-capi_0af6cd4de998e774"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firdecim_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L7097)

  Print decimator object properties to stdout

  **Call shape [`firdecim_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L7097):**

  ```lm2
  audio.dsp\liquid_dsp\firdecim_rrrf_print(input__q)
  ```

  **C implementation:** [firdecim.proto.c:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdecim.proto.c&lang=en#line-183)

  Source: [liquid.h:4583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4583) · [LMX adapter: audio.lm2:7085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7085) · [liquid.h:4631](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4631) · [LMX adapter: audio.lm2:7085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7085)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_74e0a2222639851c).

  <a id="reading-method-capi_74e0a2222639851c"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firdecim_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L7103)

  Reset decimator object internal state

  **Call shape [`firdecim_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L7103):**

  ```lm2
  audio.dsp\liquid_dsp\firdecim_rrrf_reset(input__q)
  ```

  **C implementation:** [firdecim.proto.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdecim.proto.c&lang=en#line-194)

  Source: [liquid.h:4586](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4586) · [LMX adapter: audio.lm2:7085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7085) · [liquid.h:4631](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4631) · [LMX adapter: audio.lm2:7085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7085)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_22f24c5d27cda00c).

  <a id="reading-method-capi_22f24c5d27cda00c"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firdecim_rrrf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L12442)

  Set output scaling for decimator

  **Call shape [`firdecim_rrrf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L12442):**

  ```lm2
  audio.dsp\liquid_dsp\firdecim_rrrf_set_scale(input__q input__scale)
  ```

  **C implementation:** [firdecim.proto.c:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdecim.proto.c&lang=en#line-208)

  Source: [liquid.h:4592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4592) · [LMX adapter: audio.lm2:12434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12434) · [liquid.h:4631](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4631) · [LMX adapter: audio.lm2:12434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12434)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0a7a824cbe05b0b2).

  <a id="reading-method-capi_0a7a824cbe05b0b2"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

<a id="family-dsp-firfarrow"></a>
### Farrow filters

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_x`, `_y`, `_n` | Input `_x` and output `_y` samples; block forms process `_n` elements. |
| `_h`, `_h_len` | Filter coefficients and their count. |
| `_p` | Farrow fractional-delay polynomial order. |
| `_fc`, `_as` | Frequency/bandwidth are normalized to sample rate; attenuation `_as`/`_As` and passband ripple `_ap` are in dB. |
| `_mu` | Fractional delay in samples. |
| `_H` | Destination for the complex frequency response. |

- [`audio.dsp\firfarrow_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L25790)

  Create firfarrow object

  **Call shape [`firfarrow_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L25790):**

  ```lm2
  audio.dsp\liquid_dsp\firfarrow_crcf_create(input__h_len input__p input__fc input__as)
  ```

  **C implementation:** [firfarrow.proto.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfarrow.proto.c&lang=en#line-71)

  Source: [liquid.h:5577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5577) · [LMX adapter: audio.lm2:25780](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25780) · [liquid.h:5654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5654) · [LMX adapter: audio.lm2:25780](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25780)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_40fd05c9b107e1bc).

  <a id="reading-method-capi_40fd05c9b107e1bc"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firfarrow_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L7151)

  Destroy firfarrow object, freeing all internal memory

  **Call shape [`firfarrow_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L7151):**

  ```lm2
  audio.dsp\liquid_dsp\firfarrow_crcf_destroy(input__q)
  ```

  **C implementation:** [firfarrow.proto.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfarrow.proto.c&lang=en#line-121)

  Source: [liquid.h:5587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5587) · [LMX adapter: audio.lm2:7145](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7145) · [liquid.h:5654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5654) · [LMX adapter: audio.lm2:7145](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7145)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1a185fcc85b41d74).

  <a id="reading-method-capi_1a185fcc85b41d74"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firfarrow_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L12594)

  Execute firfarrow internal dot product

  **Call shape [`firfarrow_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L12594):**

  ```lm2
  audio.dsp\liquid_dsp\firfarrow_crcf_execute(input__q input__y)
  ```

  **C implementation:** [firfarrow.proto.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfarrow.proto.c&lang=en#line-223)

  Source: [liquid.h:5608](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5608) · [LMX adapter: audio.lm2:12586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12586) · [liquid.h:5654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5654) · [LMX adapter: audio.lm2:12586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12586)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9118b9742d0c4075).

  <a id="reading-method-capi_9118b9742d0c4075"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firfarrow_crcf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L12612)

  Execute firfarrow filter on block of samples. In-place operation is permitted (the input and output arrays may share the same pointer)

  **Call shape [`firfarrow_crcf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L12612):**

  ```lm2
  audio.dsp\liquid_dsp\firfarrow_crcf_execute_block(input__q input__x input__n input__y)
  ```

  **C implementation:** [firfarrow.proto.c:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfarrow.proto.c&lang=en#line-246)

  Source: [liquid.h:5614](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5614) · [LMX adapter: audio.lm2:12599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12599) · [liquid.h:5654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5654) · [LMX adapter: audio.lm2:12599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12599)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c493b32c0fa29cca).

  <a id="reading-method-capi_c493b32c0fa29cca"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firfarrow_crcf_freqresponse`](../../docs/core_catalog/bindings/audio.lm2#L12555)

  Compute complex frequency response

  **Call shape [`firfarrow_crcf_freqresponse`](../../docs/core_catalog/bindings/audio.lm2#L12555):**

  ```lm2
  audio.dsp\liquid_dsp\firfarrow_crcf_freqresponse(input__q input__fc input__H)
  ```

  **C implementation:** [firfarrow.proto.c:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfarrow.proto.c&lang=en#line-283)

  Source: [liquid.h:5635](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5635) · [LMX adapter: audio.lm2:12545](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12545) · [liquid.h:5654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5654) · [LMX adapter: audio.lm2:12545](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12545)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_20aa101e86a97045).

  <a id="reading-method-capi_20aa101e86a97045"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firfarrow_crcf_get_coefficients`](../../docs/core_catalog/bindings/audio.lm2#L12581)

  Get coefficients of firfarrow object

  **Call shape [`firfarrow_crcf_get_coefficients`](../../docs/core_catalog/bindings/audio.lm2#L12581):**

  ```lm2
  audio.dsp\liquid_dsp\firfarrow_crcf_get_coefficients(input__q input__h)
  ```

  **C implementation:** [firfarrow.proto.c:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfarrow.proto.c&lang=en#line-272)

  Source: [liquid.h:5629](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5629) · [LMX adapter: audio.lm2:12573](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12573) · [liquid.h:5654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5654) · [LMX adapter: audio.lm2:12573](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12573)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5f99ef030804472b).

  <a id="reading-method-capi_5f99ef030804472b"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firfarrow_crcf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L7173)

  Get length of firfarrow object (number of filter taps)

  **Call shape [`firfarrow_crcf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L7173):**

  ```lm2
  audio.dsp\liquid_dsp\firfarrow_crcf_get_length(input__q)
  ```

  <a id="worked-capi_06e7e7ad7b47f866"></a>
  **LMX example · `firfarrow_crcf_get_length`**

  Compare the result of `firfarrow_crcf_get_length` with a threshold of 16, including the boundary.

  ```lm2
  measured :uint audio.dsp\liquid_dsp\firfarrow_crcf_get_length(_q)
  atLeast16 :int (measured >= 16)
  ```

  The test is false for 15 and true for 16. The measured value remains available.

  **C implementation:** [firfarrow.proto.c:264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfarrow.proto.c&lang=en#line-264)

  Source: [liquid.h:5626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5626) · [LMX adapter: audio.lm2:7167](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7167) · [liquid.h:5654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5654) · [LMX adapter: audio.lm2:7167](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7167)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_06e7e7ad7b47f866).

  <a id="reading-method-capi_06e7e7ad7b47f866"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firfarrow_crcf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L12528)

  Compute group delay [samples]

  **Call shape [`firfarrow_crcf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L12528):**

  ```lm2
  audio.dsp\liquid_dsp\firfarrow_crcf_groupdelay(input__q input__fc)
  ```

  **C implementation:** [firfarrow.proto.c:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfarrow.proto.c&lang=en#line-301)

  Source: [liquid.h:5643](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5643) · [LMX adapter: audio.lm2:12520](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12520) · [liquid.h:5654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5654) · [LMX adapter: audio.lm2:12520](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12520)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_881142def6c406c1).

  <a id="reading-method-capi_881142def6c406c1"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firfarrow_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L7157)

  Print firfarrow object's internal properties

  **Call shape [`firfarrow_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L7157):**

  ```lm2
  audio.dsp\liquid_dsp\firfarrow_crcf_print(input__q)
  ```

  **C implementation:** [firfarrow.proto.c:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfarrow.proto.c&lang=en#line-137)

  Source: [liquid.h:5590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5590) · [LMX adapter: audio.lm2:7145](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7145) · [liquid.h:5654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5654) · [LMX adapter: audio.lm2:7145](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7145)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1fe7fd42e3c0cb74).

  <a id="reading-method-capi_1fe7fd42e3c0cb74"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firfarrow_crcf_push`](../../docs/core_catalog/bindings/audio.lm2#L12568)

  Push sample into firfarrow object

  **Call shape [`firfarrow_crcf_push`](../../docs/core_catalog/bindings/audio.lm2#L12568):**

  ```lm2
  audio.dsp\liquid_dsp\firfarrow_crcf_push(input__q input__x)
  ```

  **C implementation:** [firfarrow.proto.c:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfarrow.proto.c&lang=en#line-180)

  Source: [liquid.h:5596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5596) · [LMX adapter: audio.lm2:12560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12560) · [liquid.h:5654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5654) · [LMX adapter: audio.lm2:12560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12560)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0d7c1e3d4dafb262).

  <a id="reading-method-capi_0d7c1e3d4dafb262"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firfarrow_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L7163)

  Reset firfarrow object's internal state

  **Call shape [`firfarrow_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L7163):**

  ```lm2
  audio.dsp\liquid_dsp\firfarrow_crcf_reset(input__q)
  ```

  **C implementation:** [firfarrow.proto.c:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfarrow.proto.c&lang=en#line-164)

  Source: [liquid.h:5593](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5593) · [LMX adapter: audio.lm2:7145](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7145) · [liquid.h:5654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5654) · [LMX adapter: audio.lm2:7145](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7145)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_161da36bc7d024c1).

  <a id="reading-method-capi_161da36bc7d024c1"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firfarrow_crcf_set_delay`](../../docs/core_catalog/bindings/audio.lm2#L12540)

  Set fractional delay of firfarrow object

  **Call shape [`firfarrow_crcf_set_delay`](../../docs/core_catalog/bindings/audio.lm2#L12540):**

  ```lm2
  audio.dsp\liquid_dsp\firfarrow_crcf_set_delay(input__q input__mu)
  ```

  **C implementation:** [firfarrow.proto.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfarrow.proto.c&lang=en#line-196)

  Source: [liquid.h:5602](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5602) · [LMX adapter: audio.lm2:12532](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12532) · [liquid.h:5654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5654) · [LMX adapter: audio.lm2:12532](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12532)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ce3c39662a3f58b1).

  <a id="reading-method-capi_ce3c39662a3f58b1"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firfarrow_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L25804)

  Create firfarrow object

  **Call shape [`firfarrow_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L25804):**

  ```lm2
  audio.dsp\liquid_dsp\firfarrow_rrrf_create(input__h_len input__p input__fc input__as)
  ```

  **C implementation:** [firfarrow.proto.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfarrow.proto.c&lang=en#line-71)

  Source: [liquid.h:5577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5577) · [LMX adapter: audio.lm2:25794](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25794) · [liquid.h:5649](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5649) · [LMX adapter: audio.lm2:25794](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25794)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d454e46b51fe69b4).

  <a id="reading-method-capi_d454e46b51fe69b4"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firfarrow_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L7184)

  Destroy firfarrow object, freeing all internal memory

  **Call shape [`firfarrow_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L7184):**

  ```lm2
  audio.dsp\liquid_dsp\firfarrow_rrrf_destroy(input__q)
  ```

  **C implementation:** [firfarrow.proto.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfarrow.proto.c&lang=en#line-121)

  Source: [liquid.h:5587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5587) · [LMX adapter: audio.lm2:7178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7178) · [liquid.h:5649](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5649) · [LMX adapter: audio.lm2:7178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7178)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b16b2a69117f608d).

  <a id="reading-method-capi_b16b2a69117f608d"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firfarrow_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L12689)

  Execute firfarrow internal dot product

  **Call shape [`firfarrow_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L12689):**

  ```lm2
  audio.dsp\liquid_dsp\firfarrow_rrrf_execute(input__q input__y)
  ```

  **C implementation:** [firfarrow.proto.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfarrow.proto.c&lang=en#line-223)

  Source: [liquid.h:5608](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5608) · [LMX adapter: audio.lm2:12681](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12681) · [liquid.h:5649](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5649) · [LMX adapter: audio.lm2:12681](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12681)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e0363c6e1c6adf66).

  <a id="reading-method-capi_e0363c6e1c6adf66"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firfarrow_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L12707)

  Execute firfarrow filter on block of samples. In-place operation is permitted (the input and output arrays may share the same pointer)

  **Call shape [`firfarrow_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L12707):**

  ```lm2
  audio.dsp\liquid_dsp\firfarrow_rrrf_execute_block(input__q input__x input__n input__y)
  ```

  **C implementation:** [firfarrow.proto.c:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfarrow.proto.c&lang=en#line-246)

  Source: [liquid.h:5614](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5614) · [LMX adapter: audio.lm2:12694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12694) · [liquid.h:5649](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5649) · [LMX adapter: audio.lm2:12694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12694)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_70d130e2bf0ac8b2).

  <a id="reading-method-capi_70d130e2bf0ac8b2"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firfarrow_rrrf_freqresponse`](../../docs/core_catalog/bindings/audio.lm2#L12664)

  Compute complex frequency response

  **Call shape [`firfarrow_rrrf_freqresponse`](../../docs/core_catalog/bindings/audio.lm2#L12664):**

  ```lm2
  audio.dsp\liquid_dsp\firfarrow_rrrf_freqresponse(input__q input__fc input__H)
  ```

  **C implementation:** [firfarrow.proto.c:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfarrow.proto.c&lang=en#line-283)

  Source: [liquid.h:5635](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5635) · [LMX adapter: audio.lm2:12654](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12654) · [liquid.h:5649](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5649) · [LMX adapter: audio.lm2:12654](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12654)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9ce0ff782b64bd20).

  <a id="reading-method-capi_9ce0ff782b64bd20"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firfarrow_rrrf_get_coefficients`](../../docs/core_catalog/bindings/audio.lm2#L12677)

  Get coefficients of firfarrow object

  **Call shape [`firfarrow_rrrf_get_coefficients`](../../docs/core_catalog/bindings/audio.lm2#L12677):**

  ```lm2
  audio.dsp\liquid_dsp\firfarrow_rrrf_get_coefficients(input__q input__h)
  ```

  **C implementation:** [firfarrow.proto.c:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfarrow.proto.c&lang=en#line-272)

  Source: [liquid.h:5629](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5629) · [LMX adapter: audio.lm2:12669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12669) · [liquid.h:5649](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5649) · [LMX adapter: audio.lm2:12669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12669)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4a1447c01743b919).

  <a id="reading-method-capi_4a1447c01743b919"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firfarrow_rrrf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L7206)

  Get length of firfarrow object (number of filter taps)

  **Call shape [`firfarrow_rrrf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L7206):**

  ```lm2
  audio.dsp\liquid_dsp\firfarrow_rrrf_get_length(input__q)
  ```

  **C implementation:** [firfarrow.proto.c:264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfarrow.proto.c&lang=en#line-264)

  Source: [liquid.h:5626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5626) · [LMX adapter: audio.lm2:7200](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7200) · [liquid.h:5649](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5649) · [LMX adapter: audio.lm2:7200](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7200)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_18f23f881e55c1b2).

  <a id="reading-method-capi_18f23f881e55c1b2"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firfarrow_rrrf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L12625)

  Compute group delay [samples]

  **Call shape [`firfarrow_rrrf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L12625):**

  ```lm2
  audio.dsp\liquid_dsp\firfarrow_rrrf_groupdelay(input__q input__fc)
  ```

  **C implementation:** [firfarrow.proto.c:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfarrow.proto.c&lang=en#line-301)

  Source: [liquid.h:5643](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5643) · [LMX adapter: audio.lm2:12617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12617) · [liquid.h:5649](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5649) · [LMX adapter: audio.lm2:12617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12617)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3d465a0d42a69c55).

  <a id="reading-method-capi_3d465a0d42a69c55"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firfarrow_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L7190)

  Print firfarrow object's internal properties

  **Call shape [`firfarrow_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L7190):**

  ```lm2
  audio.dsp\liquid_dsp\firfarrow_rrrf_print(input__q)
  ```

  **C implementation:** [firfarrow.proto.c:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfarrow.proto.c&lang=en#line-137)

  Source: [liquid.h:5590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5590) · [LMX adapter: audio.lm2:7178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7178) · [liquid.h:5649](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5649) · [LMX adapter: audio.lm2:7178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7178)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_268069eef4074e88).

  <a id="reading-method-capi_268069eef4074e88"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firfarrow_rrrf_push`](../../docs/core_catalog/bindings/audio.lm2#L12649)

  Push sample into firfarrow object

  **Call shape [`firfarrow_rrrf_push`](../../docs/core_catalog/bindings/audio.lm2#L12649):**

  ```lm2
  audio.dsp\liquid_dsp\firfarrow_rrrf_push(input__q input__x)
  ```

  **C implementation:** [firfarrow.proto.c:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfarrow.proto.c&lang=en#line-180)

  Source: [liquid.h:5596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5596) · [LMX adapter: audio.lm2:12641](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12641) · [liquid.h:5649](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5649) · [LMX adapter: audio.lm2:12641](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12641)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5947fe4cb83ee011).

  <a id="reading-method-capi_5947fe4cb83ee011"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firfarrow_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L7196)

  Reset firfarrow object's internal state

  **Call shape [`firfarrow_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L7196):**

  ```lm2
  audio.dsp\liquid_dsp\firfarrow_rrrf_reset(input__q)
  ```

  **C implementation:** [firfarrow.proto.c:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfarrow.proto.c&lang=en#line-164)

  Source: [liquid.h:5593](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5593) · [LMX adapter: audio.lm2:7178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7178) · [liquid.h:5649](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5649) · [LMX adapter: audio.lm2:7178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7178)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a093c02b8ad92baa).

  <a id="reading-method-capi_a093c02b8ad92baa"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firfarrow_rrrf_set_delay`](../../docs/core_catalog/bindings/audio.lm2#L12637)

  Set fractional delay of firfarrow object

  **Call shape [`firfarrow_rrrf_set_delay`](../../docs/core_catalog/bindings/audio.lm2#L12637):**

  ```lm2
  audio.dsp\liquid_dsp\firfarrow_rrrf_set_delay(input__q input__mu)
  ```

  **C implementation:** [firfarrow.proto.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfarrow.proto.c&lang=en#line-196)

  Source: [liquid.h:5602](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5602) · [LMX adapter: audio.lm2:12629](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12629) · [liquid.h:5649](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5649) · [LMX adapter: audio.lm2:12629](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12629)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5442d1544b335984).

  <a id="reading-method-capi_5442d1544b335984"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

<a id="family-dsp-firfilt"></a>
### FIR filters

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_x`, `_y`, `_n` | In `execute_block`, `_n` input and output samples; in constructors, `_n` specifies coefficient count. |
| `_h`, `_h_len` | Filter coefficients and their count. |
| `_type`, `_k`, `_m`, `_beta`, `_mu` | Prototype type; for pulse-shaping filters, `_k` is samples per symbol, `_m` delay in symbols, `_beta` roll-off, and `_dt`/`_mu` a fractional-sample offset. |
| `_fc`, `_f0`, `_as` | Frequency/bandwidth are normalized to sample rate; attenuation `_as`/`_As` and passband ripple `_ap` are in dB. |
| `_scale` | Output-sample scale: a value for `set_scale`, a result location for `get_scale`. |
| `_H` | Destination for the complex frequency response at the specified frequency. |

- [`audio.dsp\firfilt_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L7218)

  Copy object including all internal objects and state

  **Call shape [`firfilt_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L7218):**

  ```lm2
  audio.dsp\liquid_dsp\firfilt_cccf_copy(input__q)
  ```

  **C implementation:** [firfilt.proto.c:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=en#line-284)

  Source: [liquid.h:3373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3373) · [LMX adapter: audio.lm2:7211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7211) · [liquid.h:3473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3473) · [LMX adapter: audio.lm2:7211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7211)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2da418915838fa54).

  <a id="reading-method-capi_2da418915838fa54"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firfilt_cccf_copy_coefficients`](../../docs/core_catalog/bindings/audio.lm2#L12788)

  Copy internal coefficients to external buffer

  **Call shape [`firfilt_cccf_copy_coefficients`](../../docs/core_catalog/bindings/audio.lm2#L12788):**

  ```lm2
  audio.dsp\liquid_dsp\firfilt_cccf_copy_coefficients(input__q input__h)
  ```

  **C implementation:** [firfilt.proto.c:478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=en#line-478)

  Source: [liquid.h:3443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3443) · [LMX adapter: audio.lm2:12780](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12780) · [liquid.h:3473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3473) · [LMX adapter: audio.lm2:12780](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12780)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_fd85be77cc1dd605).

  <a id="reading-method-capi_fd85be77cc1dd605"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firfilt_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L21012)

  Create a finite impulse response filter (firfilt) object by directly specifying the filter coefficients in an array

  **Call shape [`firfilt_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L21012):**

  ```lm2
  audio.dsp\liquid_dsp\firfilt_cccf_create(input__h input__n)
  ```

  **C implementation:** [firfilt.proto.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=en#line-56)

  Source: [liquid.h:3305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3305) · [LMX adapter: audio.lm2:21003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21003) · [liquid.h:3473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3473) · [LMX adapter: audio.lm2:21003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21003)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ff181bf5d8488428).

  <a id="reading-method-capi_ff181bf5d8488428"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firfilt_cccf_create_dc_blocker`](../../docs/core_catalog/bindings/audio.lm2#L24277)

  Create DC blocking filter from prototype

  **Call shape [`firfilt_cccf_create_dc_blocker`](../../docs/core_catalog/bindings/audio.lm2#L24277):**

  ```lm2
  audio.dsp\liquid_dsp\firfilt_cccf_create_dc_blocker(input__m input__as)
  ```

  **C implementation:** [firfilt.proto.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=en#line-195)

  Source: [liquid.h:3349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3349) · [LMX adapter: audio.lm2:24269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24269) · [liquid.h:3473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3473) · [LMX adapter: audio.lm2:24269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24269)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_65361c256fd84a8a).

  <a id="reading-method-capi_65361c256fd84a8a"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firfilt_cccf_create_firdespm`](../../docs/core_catalog/bindings/audio.lm2#L24389)

  Create object from Parks-McClellan algorithm prototype

  **Call shape [`firfilt_cccf_create_firdespm`](../../docs/core_catalog/bindings/audio.lm2#L24389):**

  ```lm2
  audio.dsp\liquid_dsp\firfilt_cccf_create_firdespm(input__h_len input__fc input__as)
  ```

  **C implementation:** [firfilt.proto.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=en#line-152)

  Source: [liquid.h:3336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3336) · [LMX adapter: audio.lm2:24380](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24380) · [liquid.h:3473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3473) · [LMX adapter: audio.lm2:24380](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24380)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a11fefe94eeec204).

  <a id="reading-method-capi_a11fefe94eeec204"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firfilt_cccf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L24536)

  Create object using Kaiser-Bessel windowed sinc method

  **Call shape [`firfilt_cccf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L24536):**

  ```lm2
  audio.dsp\liquid_dsp\firfilt_cccf_create_kaiser(input__n input__fc input__as input__mu)
  ```

  **C implementation:** [firfilt.proto.c:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=en#line-99)

  Source: [liquid.h:3312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3312) · [LMX adapter: audio.lm2:24526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24526) · [liquid.h:3473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3473) · [LMX adapter: audio.lm2:24526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24526)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_bf7fe847cef79710).

  <a id="reading-method-capi_bf7fe847cef79710"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firfilt_cccf_create_notch`](../../docs/core_catalog/bindings/audio.lm2#L24428)

  Create notch filter from prototype

  **Call shape [`firfilt_cccf_create_notch`](../../docs/core_catalog/bindings/audio.lm2#L24428):**

  ```lm2
  audio.dsp\liquid_dsp\firfilt_cccf_create_notch(input__m input__as input__f0)
  ```

  **C implementation:** [firfilt.proto.c:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=en#line-215)

  Source: [liquid.h:3355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3355) · [LMX adapter: audio.lm2:24419](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24419) · [liquid.h:3473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3473) · [LMX adapter: audio.lm2:24419](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24419)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f0eebb01da1c9dd5).

  <a id="reading-method-capi_f0eebb01da1c9dd5"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firfilt_cccf_create_rect`](../../docs/core_catalog/bindings/audio.lm2#L30900)

  Create rectangular filter prototype; that is \( \vec{h} = \{ 1, 1, 1, \ldots 1 \} \)

  **Call shape [`firfilt_cccf_create_rect`](../../docs/core_catalog/bindings/audio.lm2#L30900):**

  ```lm2
  audio.dsp\liquid_dsp\firfilt_cccf_create_rect(input__n)
  ```

  **C implementation:** [firfilt.proto.c:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=en#line-173)

  Source: [liquid.h:3344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3344) · [LMX adapter: audio.lm2:30894](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30894) · [liquid.h:3473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3473) · [LMX adapter: audio.lm2:30894](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30894)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b4d95f29ee17cbbb).

  <a id="reading-method-capi_b4d95f29ee17cbbb"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firfilt_cccf_create_rnyquist`](../../docs/core_catalog/bindings/audio.lm2#L15934)

  Create object from square-root Nyquist prototype. The filter length will be \(2 k m + 1 \) samples long with a delay of \( k m + 1 \) samples.

  **Call shape [`firfilt_cccf_create_rnyquist`](../../docs/core_catalog/bindings/audio.lm2#L15934):**

  ```lm2
  audio.dsp\liquid_dsp\firfilt_cccf_create_rnyquist(input__type input__k input__m input__beta input__mu)
  ```

  **C implementation:** [firfilt.proto.c:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=en#line-126)

  Source: [liquid.h:3322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3322) · [LMX adapter: audio.lm2:15921](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15921) · [liquid.h:3473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3473) · [LMX adapter: audio.lm2:15921](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15921)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_24e55ad0d0a433cb).

  <a id="reading-method-capi_24e55ad0d0a433cb"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firfilt_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L7229)

  Destroy filter object and free all internal memory

  **Call shape [`firfilt_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L7229):**

  ```lm2
  audio.dsp\liquid_dsp\firfilt_cccf_destroy(input__q)
  ```

  **C implementation:** [firfilt.proto.c:311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=en#line-311)

  Source: [liquid.h:3376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3376) · [LMX adapter: audio.lm2:7222](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7222) · [liquid.h:3473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3473) · [LMX adapter: audio.lm2:7222](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7222)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0c234e4b53887a73).

  <a id="reading-method-capi_0c234e4b53887a73"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firfilt_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L12812)

  Execute vector dot product on the filter's internal buffer and coefficients

  **Call shape [`firfilt_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L12812):**

  ```lm2
  audio.dsp\liquid_dsp\firfilt_cccf_execute(input__q input__y)
  ```

  **C implementation:** [firfilt.proto.c:415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=en#line-415)

  Source: [liquid.h:3411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3411) · [LMX adapter: audio.lm2:12804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12804) · [liquid.h:3473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3473) · [LMX adapter: audio.lm2:12804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12804)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c1f6dc8bae898c91).

  <a id="reading-method-capi_c1f6dc8bae898c91"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firfilt_cccf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L12860)

  Execute the filter on a block of input samples; in-place operation is permitted (_x and _y may point to the same place in memory)

  **Call shape [`firfilt_cccf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L12860):**

  ```lm2
  audio.dsp\liquid_dsp\firfilt_cccf_execute_block(input__q input__x input__n input__y)
  ```

  **C implementation:** [firfilt.proto.c:449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=en#line-449)

  Source: [liquid.h:3426](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3426) · [LMX adapter: audio.lm2:12847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12847) · [liquid.h:3473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3473) · [LMX adapter: audio.lm2:12847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12847)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e840c319d8316739).

  <a id="reading-method-capi_e840c319d8316739"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firfilt_cccf_execute_one`](../../docs/core_catalog/bindings/audio.lm2#L12775)

  Execute filter on one sample, equivalent to push() and execute()

  **Call shape [`firfilt_cccf_execute_one`](../../docs/core_catalog/bindings/audio.lm2#L12775):**

  ```lm2
  audio.dsp\liquid_dsp\firfilt_cccf_execute_one(input__q input__x input__y)
  ```

  **C implementation:** [firfilt.proto.c:435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=en#line-435)

  Source: [liquid.h:3418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3418) · [LMX adapter: audio.lm2:12765](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12765) · [liquid.h:3473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3473) · [LMX adapter: audio.lm2:12765](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12765)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0391e2c12e86940e).

  <a id="reading-method-capi_0391e2c12e86940e"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firfilt_cccf_freqresponse`](../../docs/core_catalog/bindings/audio.lm2#L12735)

  Compute complex frequency response of filter object

  **Call shape [`firfilt_cccf_freqresponse`](../../docs/core_catalog/bindings/audio.lm2#L12735):**

  ```lm2
  audio.dsp\liquid_dsp\firfilt_cccf_freqresponse(input__q input__fc input__H)
  ```

  **C implementation:** [firfilt.proto.c:490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=en#line-490)

  Source: [liquid.h:3449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3449) · [LMX adapter: audio.lm2:12725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12725) · [liquid.h:3473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3473) · [LMX adapter: audio.lm2:12725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12725)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2e60f59b6fc89bf8).

  <a id="reading-method-capi_2e60f59b6fc89bf8"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firfilt_cccf_get_coefficients`](../../docs/core_catalog/bindings/audio.lm2#L7254)

  Get pointer to coefficients array

  **Call shape [`firfilt_cccf_get_coefficients`](../../docs/core_catalog/bindings/audio.lm2#L7254):**

  ```lm2
  audio.dsp\liquid_dsp\firfilt_cccf_get_coefficients(input__q)
  ```

  **C implementation:** [firfilt.proto.c:472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=en#line-472)

  Source: [liquid.h:3440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3440) · [LMX adapter: audio.lm2:7247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7247) · [liquid.h:3473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3473) · [LMX adapter: audio.lm2:7247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7247)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4ab598981a6fb9d9).

  <a id="reading-method-capi_4ab598981a6fb9d9"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firfilt_cccf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L7265)

  Get length of filter object (number of internal coefficients)

  **Call shape [`firfilt_cccf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L7265):**

  ```lm2
  audio.dsp\liquid_dsp\firfilt_cccf_get_length(input__q)
  ```

  <a id="worked-capi_406a3d31a2fed39b"></a>
  **LMX example · `firfilt_cccf_get_length`**

  Compare the result of `firfilt_cccf_get_length` with a threshold of 16, including the boundary.

  ```lm2
  measured :uint audio.dsp\liquid_dsp\firfilt_cccf_get_length(_q)
  atLeast16 :int (measured >= 16)
  ```

  The test is false for 15 and true for 16. The measured value remains available.

  **C implementation:** [firfilt.proto.c:466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=en#line-466)

  Source: [liquid.h:3437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3437) · [LMX adapter: audio.lm2:7258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7258) · [liquid.h:3473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3473) · [LMX adapter: audio.lm2:7258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7258)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_406a3d31a2fed39b).

  <a id="reading-method-capi_406a3d31a2fed39b"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firfilt_cccf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L12800)

  Get output scaling for filter

  **Call shape [`firfilt_cccf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L12800):**

  ```lm2
  audio.dsp\liquid_dsp\firfilt_cccf_get_scale(input__q input__scale)
  ```

  **C implementation:** [firfilt.proto.c:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=en#line-357)

  Source: [liquid.h:3391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3391) · [LMX adapter: audio.lm2:12792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12792) · [liquid.h:3473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3473) · [LMX adapter: audio.lm2:12792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12792)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1061ad668a4548e4).

  <a id="reading-method-capi_1061ad668a4548e4"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firfilt_cccf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L12720)

  Compute and return group delay of filter object

  **Call shape [`firfilt_cccf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L12720):**

  ```lm2
  audio.dsp\liquid_dsp\firfilt_cccf_groupdelay(input__q input__fc)
  ```

  **C implementation:** [firfilt.proto.c:510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=en#line-510)

  Source: [liquid.h:3457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3457) · [LMX adapter: audio.lm2:12712](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12712) · [liquid.h:3473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3473) · [LMX adapter: audio.lm2:12712](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12712)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_518bc69e261d81ba).

  <a id="reading-method-capi_518bc69e261d81ba"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firfilt_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L7236)

  Print filter object information to stdout

  **Call shape [`firfilt_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L7236):**

  ```lm2
  audio.dsp\liquid_dsp\firfilt_cccf_print(input__q)
  ```

  **C implementation:** [firfilt.proto.c:339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=en#line-339)

  Source: [liquid.h:3382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3382) · [LMX adapter: audio.lm2:7222](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7222) · [liquid.h:3473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3473) · [LMX adapter: audio.lm2:7222](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7222)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e1e2df25b9fd499f).

  <a id="reading-method-capi_e1e2df25b9fd499f"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firfilt_cccf_push`](../../docs/core_catalog/bindings/audio.lm2#L12760)

  Push sample into filter object's internal buffer

  **Call shape [`firfilt_cccf_push`](../../docs/core_catalog/bindings/audio.lm2#L12760):**

  ```lm2
  audio.dsp\liquid_dsp\firfilt_cccf_push(input__q input__x)
  ```

  **C implementation:** [firfilt.proto.c:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=en#line-367)

  Source: [liquid.h:3397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3397) · [LMX adapter: audio.lm2:12752](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12752) · [liquid.h:3473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3473) · [LMX adapter: audio.lm2:12752](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12752)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_75bf5fffd2fbd93e).

  <a id="reading-method-capi_75bf5fffd2fbd93e"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firfilt_cccf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L12828)

  Re-create filter object of potentially a different length with different coefficients. If the length of the filter does not change, not memory reallocation is invoked.

  **Call shape [`firfilt_cccf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L12828):**

  ```lm2
  audio.dsp\liquid_dsp\firfilt_cccf_recreate(input__q input__h input__n)
  ```

  **C implementation:** [firfilt.proto.c:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=en#line-248)

  Source: [liquid.h:3363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3363) · [LMX adapter: audio.lm2:12817](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12817) · [liquid.h:3473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3473) · [LMX adapter: audio.lm2:12817](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12817)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_92090f3d92762943).

  <a id="reading-method-capi_92090f3d92762943"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firfilt_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L7243)

  Reset filter object's internal buffer

  **Call shape [`firfilt_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L7243):**

  ```lm2
  audio.dsp\liquid_dsp\firfilt_cccf_reset(input__q)
  ```

  **C implementation:** [firfilt.proto.c:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=en#line-325)

  Source: [liquid.h:3379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3379) · [LMX adapter: audio.lm2:7222](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7222) · [liquid.h:3473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3473) · [LMX adapter: audio.lm2:7222](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7222)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_646ae38a063ad8e3).

  <a id="reading-method-capi_646ae38a063ad8e3"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firfilt_cccf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L12748)

  Set output scaling for filter

  **Call shape [`firfilt_cccf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L12748):**

  ```lm2
  audio.dsp\liquid_dsp\firfilt_cccf_set_scale(input__q input__scale)
  ```

  **C implementation:** [firfilt.proto.c:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=en#line-349)

  Source: [liquid.h:3385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3385) · [LMX adapter: audio.lm2:12740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12740) · [liquid.h:3473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3473) · [LMX adapter: audio.lm2:12740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12740)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_30f5d9294278c7b2).

  <a id="reading-method-capi_30f5d9294278c7b2"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firfilt_cccf_write`](../../docs/core_catalog/bindings/audio.lm2#L12842)

  Write block of samples into filter object's internal buffer

  **Call shape [`firfilt_cccf_write`](../../docs/core_catalog/bindings/audio.lm2#L12842):**

  ```lm2
  audio.dsp\liquid_dsp\firfilt_cccf_write(input__q input__x input__n)
  ```

  **C implementation:** [firfilt.proto.c:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=en#line-393)

  Source: [liquid.h:3403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3403) · [LMX adapter: audio.lm2:12832](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12832) · [liquid.h:3473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3473) · [LMX adapter: audio.lm2:12832](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12832)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_21894b6b14f8b9f6).

  <a id="reading-method-capi_21894b6b14f8b9f6"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firfilt_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L7277)

  Copy object including all internal objects and state

  **Call shape [`firfilt_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L7277):**

  ```lm2
  audio.dsp\liquid_dsp\firfilt_crcf_copy(input__q)
  ```

  **C implementation:** [firfilt.proto.c:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=en#line-284)

  Source: [liquid.h:3373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3373) · [LMX adapter: audio.lm2:7270](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7270) · [liquid.h:3468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3468) · [LMX adapter: audio.lm2:7270](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7270)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f003102556828db6).

  <a id="reading-method-capi_f003102556828db6"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firfilt_crcf_copy_coefficients`](../../docs/core_catalog/bindings/audio.lm2#L12941)

  Copy internal coefficients to external buffer

  **Call shape [`firfilt_crcf_copy_coefficients`](../../docs/core_catalog/bindings/audio.lm2#L12941):**

  ```lm2
  audio.dsp\liquid_dsp\firfilt_crcf_copy_coefficients(input__q input__h)
  ```

  **C implementation:** [firfilt.proto.c:478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=en#line-478)

  Source: [liquid.h:3443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3443) · [LMX adapter: audio.lm2:12933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12933) · [liquid.h:3468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3468) · [LMX adapter: audio.lm2:12933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12933)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9952daa5ec852319).

  <a id="reading-method-capi_9952daa5ec852319"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firfilt_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L19309)

  Create a finite impulse response filter (firfilt) object by directly specifying the filter coefficients in an array

  **Call shape [`firfilt_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L19309):**

  ```lm2
  audio.dsp\liquid_dsp\firfilt_crcf_create(input__h input__n)
  ```

  **C implementation:** [firfilt.proto.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=en#line-56)

  Source: [liquid.h:3305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3305) · [LMX adapter: audio.lm2:19300](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19300) · [liquid.h:3468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3468) · [LMX adapter: audio.lm2:19300](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19300)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e25883dda930b068).

  <a id="reading-method-capi_e25883dda930b068"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firfilt_crcf_create_dc_blocker`](../../docs/core_catalog/bindings/audio.lm2#L24289)

  Create DC blocking filter from prototype

  **Call shape [`firfilt_crcf_create_dc_blocker`](../../docs/core_catalog/bindings/audio.lm2#L24289):**

  ```lm2
  audio.dsp\liquid_dsp\firfilt_crcf_create_dc_blocker(input__m input__as)
  ```

  **C implementation:** [firfilt.proto.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=en#line-195)

  Source: [liquid.h:3349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3349) · [LMX adapter: audio.lm2:24281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24281) · [liquid.h:3468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3468) · [LMX adapter: audio.lm2:24281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24281)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_8bae86e3160a5c3d).

  <a id="reading-method-capi_8bae86e3160a5c3d"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firfilt_crcf_create_firdespm`](../../docs/core_catalog/bindings/audio.lm2#L24402)

  Create object from Parks-McClellan algorithm prototype

  **Call shape [`firfilt_crcf_create_firdespm`](../../docs/core_catalog/bindings/audio.lm2#L24402):**

  ```lm2
  audio.dsp\liquid_dsp\firfilt_crcf_create_firdespm(input__h_len input__fc input__as)
  ```

  **C implementation:** [firfilt.proto.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=en#line-152)

  Source: [liquid.h:3336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3336) · [LMX adapter: audio.lm2:24393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24393) · [liquid.h:3468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3468) · [LMX adapter: audio.lm2:24393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24393)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d9aa76f3d96a233a).

  <a id="reading-method-capi_d9aa76f3d96a233a"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firfilt_crcf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L24550)

  Create object using Kaiser-Bessel windowed sinc method

  **Call shape [`firfilt_crcf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L24550):**

  ```lm2
  audio.dsp\liquid_dsp\firfilt_crcf_create_kaiser(input__n input__fc input__as input__mu)
  ```

  **C implementation:** [firfilt.proto.c:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=en#line-99)

  Source: [liquid.h:3312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3312) · [LMX adapter: audio.lm2:24540](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24540) · [liquid.h:3468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3468) · [LMX adapter: audio.lm2:24540](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24540)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a7bb27cdb5509faa).

  <a id="reading-method-capi_a7bb27cdb5509faa"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firfilt_crcf_create_notch`](../../docs/core_catalog/bindings/audio.lm2#L24441)

  Create notch filter from prototype

  **Call shape [`firfilt_crcf_create_notch`](../../docs/core_catalog/bindings/audio.lm2#L24441):**

  ```lm2
  audio.dsp\liquid_dsp\firfilt_crcf_create_notch(input__m input__as input__f0)
  ```

  **C implementation:** [firfilt.proto.c:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=en#line-215)

  Source: [liquid.h:3355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3355) · [LMX adapter: audio.lm2:24432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24432) · [liquid.h:3468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3468) · [LMX adapter: audio.lm2:24432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24432)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9e83546470d374f1).

  <a id="reading-method-capi_9e83546470d374f1"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firfilt_crcf_create_rect`](../../docs/core_catalog/bindings/audio.lm2#L30910)

  Create rectangular filter prototype; that is \( \vec{h} = \{ 1, 1, 1, \ldots 1 \} \)

  **Call shape [`firfilt_crcf_create_rect`](../../docs/core_catalog/bindings/audio.lm2#L30910):**

  ```lm2
  audio.dsp\liquid_dsp\firfilt_crcf_create_rect(input__n)
  ```

  **C implementation:** [firfilt.proto.c:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=en#line-173)

  Source: [liquid.h:3344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3344) · [LMX adapter: audio.lm2:30904](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30904) · [liquid.h:3468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3468) · [LMX adapter: audio.lm2:30904](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30904)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ae87c57234ee91b5).

  <a id="reading-method-capi_ae87c57234ee91b5"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firfilt_crcf_create_rnyquist`](../../docs/core_catalog/bindings/audio.lm2#L15951)

  Create object from square-root Nyquist prototype. The filter length will be \(2 k m + 1 \) samples long with a delay of \( k m + 1 \) samples.

  **Call shape [`firfilt_crcf_create_rnyquist`](../../docs/core_catalog/bindings/audio.lm2#L15951):**

  ```lm2
  audio.dsp\liquid_dsp\firfilt_crcf_create_rnyquist(input__type input__k input__m input__beta input__mu)
  ```

  **C implementation:** [firfilt.proto.c:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=en#line-126)

  Source: [liquid.h:3322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3322) · [LMX adapter: audio.lm2:15938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15938) · [liquid.h:3468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3468) · [LMX adapter: audio.lm2:15938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15938)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_abcb71cb845ccf26).

  <a id="reading-method-capi_abcb71cb845ccf26"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firfilt_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L7299)

  Destroy filter object and free all internal memory

  **Call shape [`firfilt_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L7299):**

  ```lm2
  audio.dsp\liquid_dsp\firfilt_crcf_destroy(input__q)
  ```

  **C implementation:** [firfilt.proto.c:311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=en#line-311)

  Source: [liquid.h:3376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3376) · [LMX adapter: audio.lm2:7292](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7292) · [liquid.h:3468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3468) · [LMX adapter: audio.lm2:7292](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7292)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d4b89a6e9b752fb2).

  <a id="reading-method-capi_d4b89a6e9b752fb2"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firfilt_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L12982)

  Execute vector dot product on the filter's internal buffer and coefficients

  **Call shape [`firfilt_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L12982):**

  ```lm2
  audio.dsp\liquid_dsp\firfilt_crcf_execute(input__q input__y)
  ```

  **C implementation:** [firfilt.proto.c:415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=en#line-415)

  Source: [liquid.h:3411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3411) · [LMX adapter: audio.lm2:12974](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12974) · [liquid.h:3468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3468) · [LMX adapter: audio.lm2:12974](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12974)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_31f1f37736bf1f6e).

  <a id="reading-method-capi_31f1f37736bf1f6e"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firfilt_crcf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L13015)

  Execute the filter on a block of input samples; in-place operation is permitted (_x and _y may point to the same place in memory)

  **Call shape [`firfilt_crcf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L13015):**

  ```lm2
  audio.dsp\liquid_dsp\firfilt_crcf_execute_block(input__q input__x input__n input__y)
  ```

  **C implementation:** [firfilt.proto.c:449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=en#line-449)

  Source: [liquid.h:3426](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3426) · [LMX adapter: audio.lm2:13002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13002) · [liquid.h:3468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3468) · [LMX adapter: audio.lm2:13002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13002)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f8af1a36a435b6af).

  <a id="reading-method-capi_f8af1a36a435b6af"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firfilt_crcf_execute_one`](../../docs/core_catalog/bindings/audio.lm2#L12928)

  Execute filter on one sample, equivalent to push() and execute()

  **Call shape [`firfilt_crcf_execute_one`](../../docs/core_catalog/bindings/audio.lm2#L12928):**

  ```lm2
  audio.dsp\liquid_dsp\firfilt_crcf_execute_one(input__q input__x input__y)
  ```

  **C implementation:** [firfilt.proto.c:435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=en#line-435)

  Source: [liquid.h:3418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3418) · [LMX adapter: audio.lm2:12918](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12918) · [liquid.h:3468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3468) · [LMX adapter: audio.lm2:12918](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12918)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1deb7920e29ae084).

  <a id="reading-method-capi_1deb7920e29ae084"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firfilt_crcf_freqresponse`](../../docs/core_catalog/bindings/audio.lm2#L12900)

  Compute complex frequency response of filter object

  **Call shape [`firfilt_crcf_freqresponse`](../../docs/core_catalog/bindings/audio.lm2#L12900):**

  ```lm2
  audio.dsp\liquid_dsp\firfilt_crcf_freqresponse(input__q input__fc input__H)
  ```

  **C implementation:** [firfilt.proto.c:490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=en#line-490)

  Source: [liquid.h:3449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3449) · [LMX adapter: audio.lm2:12890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12890) · [liquid.h:3468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3468) · [LMX adapter: audio.lm2:12890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12890)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e705ea77b46756e4).

  <a id="reading-method-capi_e705ea77b46756e4"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firfilt_crcf_get_coefficients`](../../docs/core_catalog/bindings/audio.lm2#L7288)

  Get pointer to coefficients array

  **Call shape [`firfilt_crcf_get_coefficients`](../../docs/core_catalog/bindings/audio.lm2#L7288):**

  ```lm2
  audio.dsp\liquid_dsp\firfilt_crcf_get_coefficients(input__q)
  ```

  **C implementation:** [firfilt.proto.c:472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=en#line-472)

  Source: [liquid.h:3440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3440) · [LMX adapter: audio.lm2:7281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7281) · [liquid.h:3468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3468) · [LMX adapter: audio.lm2:7281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7281)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1ca6e867ed96a5e5).

  <a id="reading-method-capi_1ca6e867ed96a5e5"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firfilt_crcf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L7324)

  Get length of filter object (number of internal coefficients)

  **Call shape [`firfilt_crcf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L7324):**

  ```lm2
  audio.dsp\liquid_dsp\firfilt_crcf_get_length(input__q)
  ```

  **C implementation:** [firfilt.proto.c:466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=en#line-466)

  Source: [liquid.h:3437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3437) · [LMX adapter: audio.lm2:7317](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7317) · [liquid.h:3468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3468) · [LMX adapter: audio.lm2:7317](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7317)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6969a3709afef45f).

  <a id="reading-method-capi_6969a3709afef45f"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firfilt_crcf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L12953)

  Get output scaling for filter

  **Call shape [`firfilt_crcf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L12953):**

  ```lm2
  audio.dsp\liquid_dsp\firfilt_crcf_get_scale(input__q input__scale)
  ```

  **C implementation:** [firfilt.proto.c:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=en#line-357)

  Source: [liquid.h:3391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3391) · [LMX adapter: audio.lm2:12945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12945) · [liquid.h:3468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3468) · [LMX adapter: audio.lm2:12945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12945)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6b81b7b5ad8a15da).

  <a id="reading-method-capi_6b81b7b5ad8a15da"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firfilt_crcf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L12873)

  Compute and return group delay of filter object

  **Call shape [`firfilt_crcf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L12873):**

  ```lm2
  audio.dsp\liquid_dsp\firfilt_crcf_groupdelay(input__q input__fc)
  ```

  **C implementation:** [firfilt.proto.c:510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=en#line-510)

  Source: [liquid.h:3457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3457) · [LMX adapter: audio.lm2:12865](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12865) · [liquid.h:3468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3468) · [LMX adapter: audio.lm2:12865](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12865)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5f680e9d9232a6da).

  <a id="reading-method-capi_5f680e9d9232a6da"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firfilt_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L7306)

  Print filter object information to stdout

  **Call shape [`firfilt_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L7306):**

  ```lm2
  audio.dsp\liquid_dsp\firfilt_crcf_print(input__q)
  ```

  **C implementation:** [firfilt.proto.c:339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=en#line-339)

  Source: [liquid.h:3382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3382) · [LMX adapter: audio.lm2:7292](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7292) · [liquid.h:3468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3468) · [LMX adapter: audio.lm2:7292](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7292)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d5c78b4d87f06e44).

  <a id="reading-method-capi_d5c78b4d87f06e44"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firfilt_crcf_push`](../../docs/core_catalog/bindings/audio.lm2#L12913)

  Push sample into filter object's internal buffer

  **Call shape [`firfilt_crcf_push`](../../docs/core_catalog/bindings/audio.lm2#L12913):**

  ```lm2
  audio.dsp\liquid_dsp\firfilt_crcf_push(input__q input__x)
  ```

  **C implementation:** [firfilt.proto.c:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=en#line-367)

  Source: [liquid.h:3397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3397) · [LMX adapter: audio.lm2:12905](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12905) · [liquid.h:3468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3468) · [LMX adapter: audio.lm2:12905](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12905)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_54da3da42d22b1c2).

  <a id="reading-method-capi_54da3da42d22b1c2"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firfilt_crcf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L12969)

  Re-create filter object of potentially a different length with different coefficients. If the length of the filter does not change, not memory reallocation is invoked.

  **Call shape [`firfilt_crcf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L12969):**

  ```lm2
  audio.dsp\liquid_dsp\firfilt_crcf_recreate(input__q input__h input__n)
  ```

  **C implementation:** [firfilt.proto.c:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=en#line-248)

  Source: [liquid.h:3363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3363) · [LMX adapter: audio.lm2:12958](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12958) · [liquid.h:3468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3468) · [LMX adapter: audio.lm2:12958](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12958)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6c273045bd2362a6).

  <a id="reading-method-capi_6c273045bd2362a6"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firfilt_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L7313)

  Reset filter object's internal buffer

  **Call shape [`firfilt_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L7313):**

  ```lm2
  audio.dsp\liquid_dsp\firfilt_crcf_reset(input__q)
  ```

  **C implementation:** [firfilt.proto.c:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=en#line-325)

  Source: [liquid.h:3379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3379) · [LMX adapter: audio.lm2:7292](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7292) · [liquid.h:3468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3468) · [LMX adapter: audio.lm2:7292](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7292)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f99497e310d1372b).

  <a id="reading-method-capi_f99497e310d1372b"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firfilt_crcf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L12885)

  Set output scaling for filter

  **Call shape [`firfilt_crcf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L12885):**

  ```lm2
  audio.dsp\liquid_dsp\firfilt_crcf_set_scale(input__q input__scale)
  ```

  **C implementation:** [firfilt.proto.c:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=en#line-349)

  Source: [liquid.h:3385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3385) · [LMX adapter: audio.lm2:12877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12877) · [liquid.h:3468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3468) · [LMX adapter: audio.lm2:12877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12877)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a77e8071899e0edb).

  <a id="reading-method-capi_a77e8071899e0edb"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firfilt_crcf_write`](../../docs/core_catalog/bindings/audio.lm2#L12997)

  Write block of samples into filter object's internal buffer

  **Call shape [`firfilt_crcf_write`](../../docs/core_catalog/bindings/audio.lm2#L12997):**

  ```lm2
  audio.dsp\liquid_dsp\firfilt_crcf_write(input__q input__x input__n)
  ```

  **C implementation:** [firfilt.proto.c:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=en#line-393)

  Source: [liquid.h:3403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3403) · [LMX adapter: audio.lm2:12987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12987) · [liquid.h:3468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3468) · [LMX adapter: audio.lm2:12987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12987)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ed947e657e30d5fd).

  <a id="reading-method-capi_ed947e657e30d5fd"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firfilt_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L7336)

  Copy object including all internal objects and state

  **Call shape [`firfilt_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L7336):**

  ```lm2
  audio.dsp\liquid_dsp\firfilt_rrrf_copy(input__q)
  ```

  **C implementation:** [firfilt.proto.c:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=en#line-284)

  Source: [liquid.h:3373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3373) · [LMX adapter: audio.lm2:7329](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7329) · [liquid.h:3463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3463) · [LMX adapter: audio.lm2:7329](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7329)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_62f0e846efce7d40).

  <a id="reading-method-capi_62f0e846efce7d40"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firfilt_rrrf_copy_coefficients`](../../docs/core_catalog/bindings/audio.lm2#L13095)

  Copy internal coefficients to external buffer

  **Call shape [`firfilt_rrrf_copy_coefficients`](../../docs/core_catalog/bindings/audio.lm2#L13095):**

  ```lm2
  audio.dsp\liquid_dsp\firfilt_rrrf_copy_coefficients(input__q input__h)
  ```

  **C implementation:** [firfilt.proto.c:478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=en#line-478)

  Source: [liquid.h:3443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3443) · [LMX adapter: audio.lm2:13087](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13087) · [liquid.h:3463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3463) · [LMX adapter: audio.lm2:13087](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13087)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a0f48a7ee31fa9e0).

  <a id="reading-method-capi_a0f48a7ee31fa9e0"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firfilt_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L19322)

  Create a finite impulse response filter (firfilt) object by directly specifying the filter coefficients in an array

  **Call shape [`firfilt_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L19322):**

  ```lm2
  audio.dsp\liquid_dsp\firfilt_rrrf_create(input__h input__n)
  ```

  **C implementation:** [firfilt.proto.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=en#line-56)

  Source: [liquid.h:3305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3305) · [LMX adapter: audio.lm2:19313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19313) · [liquid.h:3463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3463) · [LMX adapter: audio.lm2:19313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19313)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_79e3273d25fb9595).

  <a id="reading-method-capi_79e3273d25fb9595"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firfilt_rrrf_create_dc_blocker`](../../docs/core_catalog/bindings/audio.lm2#L24301)

  Create DC blocking filter from prototype

  **Call shape [`firfilt_rrrf_create_dc_blocker`](../../docs/core_catalog/bindings/audio.lm2#L24301):**

  ```lm2
  audio.dsp\liquid_dsp\firfilt_rrrf_create_dc_blocker(input__m input__as)
  ```

  **C implementation:** [firfilt.proto.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=en#line-195)

  Source: [liquid.h:3349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3349) · [LMX adapter: audio.lm2:24293](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24293) · [liquid.h:3463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3463) · [LMX adapter: audio.lm2:24293](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24293)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6c4bde4e57ed8872).

  <a id="reading-method-capi_6c4bde4e57ed8872"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firfilt_rrrf_create_firdespm`](../../docs/core_catalog/bindings/audio.lm2#L24415)

  Create object from Parks-McClellan algorithm prototype

  **Call shape [`firfilt_rrrf_create_firdespm`](../../docs/core_catalog/bindings/audio.lm2#L24415):**

  ```lm2
  audio.dsp\liquid_dsp\firfilt_rrrf_create_firdespm(input__h_len input__fc input__as)
  ```

  **C implementation:** [firfilt.proto.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=en#line-152)

  Source: [liquid.h:3336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3336) · [LMX adapter: audio.lm2:24406](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24406) · [liquid.h:3463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3463) · [LMX adapter: audio.lm2:24406](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24406)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_29188dff2e06c2ea).

  <a id="reading-method-capi_29188dff2e06c2ea"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firfilt_rrrf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L24564)

  Create object using Kaiser-Bessel windowed sinc method

  **Call shape [`firfilt_rrrf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L24564):**

  ```lm2
  audio.dsp\liquid_dsp\firfilt_rrrf_create_kaiser(input__n input__fc input__as input__mu)
  ```

  **C implementation:** [firfilt.proto.c:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=en#line-99)

  Source: [liquid.h:3312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3312) · [LMX adapter: audio.lm2:24554](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24554) · [liquid.h:3463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3463) · [LMX adapter: audio.lm2:24554](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24554)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_55e43ed222a5fc0a).

  <a id="reading-method-capi_55e43ed222a5fc0a"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firfilt_rrrf_create_notch`](../../docs/core_catalog/bindings/audio.lm2#L24454)

  Create notch filter from prototype

  **Call shape [`firfilt_rrrf_create_notch`](../../docs/core_catalog/bindings/audio.lm2#L24454):**

  ```lm2
  audio.dsp\liquid_dsp\firfilt_rrrf_create_notch(input__m input__as input__f0)
  ```

  **C implementation:** [firfilt.proto.c:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=en#line-215)

  Source: [liquid.h:3355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3355) · [LMX adapter: audio.lm2:24445](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24445) · [liquid.h:3463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3463) · [LMX adapter: audio.lm2:24445](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24445)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_bd56c51ea8f6a13a).

  <a id="reading-method-capi_bd56c51ea8f6a13a"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firfilt_rrrf_create_rect`](../../docs/core_catalog/bindings/audio.lm2#L30920)

  Create rectangular filter prototype; that is \( \vec{h} = \{ 1, 1, 1, \ldots 1 \} \)

  **Call shape [`firfilt_rrrf_create_rect`](../../docs/core_catalog/bindings/audio.lm2#L30920):**

  ```lm2
  audio.dsp\liquid_dsp\firfilt_rrrf_create_rect(input__n)
  ```

  **C implementation:** [firfilt.proto.c:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=en#line-173)

  Source: [liquid.h:3344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3344) · [LMX adapter: audio.lm2:30914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30914) · [liquid.h:3463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3463) · [LMX adapter: audio.lm2:30914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30914)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b5bcc27b6f4ca435).

  <a id="reading-method-capi_b5bcc27b6f4ca435"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firfilt_rrrf_create_rnyquist`](../../docs/core_catalog/bindings/audio.lm2#L15968)

  Create object from square-root Nyquist prototype. The filter length will be \(2 k m + 1 \) samples long with a delay of \( k m + 1 \) samples.

  **Call shape [`firfilt_rrrf_create_rnyquist`](../../docs/core_catalog/bindings/audio.lm2#L15968):**

  ```lm2
  audio.dsp\liquid_dsp\firfilt_rrrf_create_rnyquist(input__type input__k input__m input__beta input__mu)
  ```

  **C implementation:** [firfilt.proto.c:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=en#line-126)

  Source: [liquid.h:3322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3322) · [LMX adapter: audio.lm2:15955](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15955) · [liquid.h:3463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3463) · [LMX adapter: audio.lm2:15955](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15955)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_82f130d75afe61ee).

  <a id="reading-method-capi_82f130d75afe61ee"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firfilt_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L7358)

  Destroy filter object and free all internal memory

  **Call shape [`firfilt_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L7358):**

  ```lm2
  audio.dsp\liquid_dsp\firfilt_rrrf_destroy(input__q)
  ```

  **C implementation:** [firfilt.proto.c:311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=en#line-311)

  Source: [liquid.h:3376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3376) · [LMX adapter: audio.lm2:7351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7351) · [liquid.h:3463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3463) · [LMX adapter: audio.lm2:7351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7351)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_df1de0992401c170).

  <a id="reading-method-capi_df1de0992401c170"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firfilt_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L13119)

  Execute vector dot product on the filter's internal buffer and coefficients

  **Call shape [`firfilt_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L13119):**

  ```lm2
  audio.dsp\liquid_dsp\firfilt_rrrf_execute(input__q input__y)
  ```

  **C implementation:** [firfilt.proto.c:415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=en#line-415)

  Source: [liquid.h:3411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3411) · [LMX adapter: audio.lm2:13111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13111) · [liquid.h:3463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3463) · [LMX adapter: audio.lm2:13111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13111)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c6e5e8be771fc922).

  <a id="reading-method-capi_c6e5e8be771fc922"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firfilt_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L13167)

  Execute the filter on a block of input samples; in-place operation is permitted (_x and _y may point to the same place in memory)

  **Call shape [`firfilt_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L13167):**

  ```lm2
  audio.dsp\liquid_dsp\firfilt_rrrf_execute_block(input__q input__x input__n input__y)
  ```

  **C implementation:** [firfilt.proto.c:449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=en#line-449)

  Source: [liquid.h:3426](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3426) · [LMX adapter: audio.lm2:13154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13154) · [liquid.h:3463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3463) · [LMX adapter: audio.lm2:13154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13154)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_905bbbde8d50c675).

  <a id="reading-method-capi_905bbbde8d50c675"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firfilt_rrrf_execute_one`](../../docs/core_catalog/bindings/audio.lm2#L13067)

  Execute filter on one sample, equivalent to push() and execute()

  **Call shape [`firfilt_rrrf_execute_one`](../../docs/core_catalog/bindings/audio.lm2#L13067):**

  ```lm2
  audio.dsp\liquid_dsp\firfilt_rrrf_execute_one(input__q input__x input__y)
  ```

  **C implementation:** [firfilt.proto.c:435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=en#line-435)

  Source: [liquid.h:3418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3418) · [LMX adapter: audio.lm2:13057](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13057) · [liquid.h:3463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3463) · [LMX adapter: audio.lm2:13057](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13057)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_fe9eed2abab2740b).

  <a id="reading-method-capi_fe9eed2abab2740b"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firfilt_rrrf_freqresponse`](../../docs/core_catalog/bindings/audio.lm2#L13082)

  Compute complex frequency response of filter object

  **Call shape [`firfilt_rrrf_freqresponse`](../../docs/core_catalog/bindings/audio.lm2#L13082):**

  ```lm2
  audio.dsp\liquid_dsp\firfilt_rrrf_freqresponse(input__q input__fc input__H)
  ```

  **C implementation:** [firfilt.proto.c:490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=en#line-490)

  Source: [liquid.h:3449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3449) · [LMX adapter: audio.lm2:13072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13072) · [liquid.h:3463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3463) · [LMX adapter: audio.lm2:13072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13072)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3e4d5eb91ae33efa).

  <a id="reading-method-capi_3e4d5eb91ae33efa"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firfilt_rrrf_get_coefficients`](../../docs/core_catalog/bindings/audio.lm2#L7347)

  Get pointer to coefficients array

  **Call shape [`firfilt_rrrf_get_coefficients`](../../docs/core_catalog/bindings/audio.lm2#L7347):**

  ```lm2
  audio.dsp\liquid_dsp\firfilt_rrrf_get_coefficients(input__q)
  ```

  **C implementation:** [firfilt.proto.c:472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=en#line-472)

  Source: [liquid.h:3440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3440) · [LMX adapter: audio.lm2:7340](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7340) · [liquid.h:3463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3463) · [LMX adapter: audio.lm2:7340](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7340)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2d2ce0cd69abe897).

  <a id="reading-method-capi_2d2ce0cd69abe897"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firfilt_rrrf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L7383)

  Get length of filter object (number of internal coefficients)

  **Call shape [`firfilt_rrrf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L7383):**

  ```lm2
  audio.dsp\liquid_dsp\firfilt_rrrf_get_length(input__q)
  ```

  **C implementation:** [firfilt.proto.c:466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=en#line-466)

  Source: [liquid.h:3437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3437) · [LMX adapter: audio.lm2:7376](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7376) · [liquid.h:3463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3463) · [LMX adapter: audio.lm2:7376](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7376)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f7a5a2e135e5b594).

  <a id="reading-method-capi_f7a5a2e135e5b594"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firfilt_rrrf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L13107)

  Get output scaling for filter

  **Call shape [`firfilt_rrrf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L13107):**

  ```lm2
  audio.dsp\liquid_dsp\firfilt_rrrf_get_scale(input__q input__scale)
  ```

  **C implementation:** [firfilt.proto.c:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=en#line-357)

  Source: [liquid.h:3391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3391) · [LMX adapter: audio.lm2:13099](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13099) · [liquid.h:3463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3463) · [LMX adapter: audio.lm2:13099](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13099)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_565ec4a5f25a8d3f).

  <a id="reading-method-capi_565ec4a5f25a8d3f"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firfilt_rrrf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L13028)

  Compute and return group delay of filter object

  **Call shape [`firfilt_rrrf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L13028):**

  ```lm2
  audio.dsp\liquid_dsp\firfilt_rrrf_groupdelay(input__q input__fc)
  ```

  **C implementation:** [firfilt.proto.c:510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=en#line-510)

  Source: [liquid.h:3457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3457) · [LMX adapter: audio.lm2:13020](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13020) · [liquid.h:3463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3463) · [LMX adapter: audio.lm2:13020](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13020)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_cf11060da82d4ad9).

  <a id="reading-method-capi_cf11060da82d4ad9"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firfilt_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L7365)

  Print filter object information to stdout

  **Call shape [`firfilt_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L7365):**

  ```lm2
  audio.dsp\liquid_dsp\firfilt_rrrf_print(input__q)
  ```

  **C implementation:** [firfilt.proto.c:339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=en#line-339)

  Source: [liquid.h:3382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3382) · [LMX adapter: audio.lm2:7351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7351) · [liquid.h:3463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3463) · [LMX adapter: audio.lm2:7351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7351)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_85c029c83ecba1ab).

  <a id="reading-method-capi_85c029c83ecba1ab"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firfilt_rrrf_push`](../../docs/core_catalog/bindings/audio.lm2#L13052)

  Push sample into filter object's internal buffer

  **Call shape [`firfilt_rrrf_push`](../../docs/core_catalog/bindings/audio.lm2#L13052):**

  ```lm2
  audio.dsp\liquid_dsp\firfilt_rrrf_push(input__q input__x)
  ```

  **C implementation:** [firfilt.proto.c:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=en#line-367)

  Source: [liquid.h:3397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3397) · [LMX adapter: audio.lm2:13044](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13044) · [liquid.h:3463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3463) · [LMX adapter: audio.lm2:13044](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13044)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0f32362c67332295).

  <a id="reading-method-capi_0f32362c67332295"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firfilt_rrrf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L13135)

  Re-create filter object of potentially a different length with different coefficients. If the length of the filter does not change, not memory reallocation is invoked.

  **Call shape [`firfilt_rrrf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L13135):**

  ```lm2
  audio.dsp\liquid_dsp\firfilt_rrrf_recreate(input__q input__h input__n)
  ```

  **C implementation:** [firfilt.proto.c:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=en#line-248)

  Source: [liquid.h:3363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3363) · [LMX adapter: audio.lm2:13124](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13124) · [liquid.h:3463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3463) · [LMX adapter: audio.lm2:13124](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13124)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_8ab9c3a980fb247b).

  <a id="reading-method-capi_8ab9c3a980fb247b"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firfilt_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L7372)

  Reset filter object's internal buffer

  **Call shape [`firfilt_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L7372):**

  ```lm2
  audio.dsp\liquid_dsp\firfilt_rrrf_reset(input__q)
  ```

  **C implementation:** [firfilt.proto.c:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=en#line-325)

  Source: [liquid.h:3379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3379) · [LMX adapter: audio.lm2:7351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7351) · [liquid.h:3463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3463) · [LMX adapter: audio.lm2:7351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7351)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_8a58b4d614be3f7b).

  <a id="reading-method-capi_8a58b4d614be3f7b"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firfilt_rrrf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L13040)

  Set output scaling for filter

  **Call shape [`firfilt_rrrf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L13040):**

  ```lm2
  audio.dsp\liquid_dsp\firfilt_rrrf_set_scale(input__q input__scale)
  ```

  **C implementation:** [firfilt.proto.c:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=en#line-349)

  Source: [liquid.h:3385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3385) · [LMX adapter: audio.lm2:13032](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13032) · [liquid.h:3463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3463) · [LMX adapter: audio.lm2:13032](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13032)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_cd88b47facc6916f).

  <a id="reading-method-capi_cd88b47facc6916f"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firfilt_rrrf_write`](../../docs/core_catalog/bindings/audio.lm2#L13149)

  Write block of samples into filter object's internal buffer

  **Call shape [`firfilt_rrrf_write`](../../docs/core_catalog/bindings/audio.lm2#L13149):**

  ```lm2
  audio.dsp\liquid_dsp\firfilt_rrrf_write(input__q input__x input__n)
  ```

  **C implementation:** [firfilt.proto.c:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=en#line-393)

  Source: [liquid.h:3403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3403) · [LMX adapter: audio.lm2:13139](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13139) · [liquid.h:3463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3463) · [LMX adapter: audio.lm2:13139](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13139)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5f1fe5c42e0e0367).

  <a id="reading-method-capi_5f1fe5c42e0e0367"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

<a id="family-dsp-hilbert"></a>
### Hilbert transforms

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_x`, `_y`, `_n` | Hilbert decimator: `2×_n` real input samples → `_n` complex outputs. Interpolator: `_n` complex inputs → `2×_n` real outputs. |
| `_y0`, `_y1` | Two real `c2r` outputs retaining the lower and upper sidebands. |
| `_m`, `_as` | FIR semi-length or IIR prototype type; attenuation/ripple are in dB. |

- [`audio.dsp\firhilbf_c2r_execute`](../../docs/core_catalog/bindings/audio.lm2#L13213)

  Execute Hilbert transform (complex to real)

  **Call shape [`firhilbf_c2r_execute`](../../docs/core_catalog/bindings/audio.lm2#L13213):**

  ```lm2
  audio.dsp\liquid_dsp\firhilbf_c2r_execute(input__q input__x input__y0 input__y1)
  ```

  **C implementation:** [firhilb.proto.c:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirhilb.proto.c&lang=en#line-229)

  Source: [liquid.h:3629](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3629) · [LMX adapter: audio.lm2:13202](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13202) · [liquid.h:3677](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3677) · [LMX adapter: audio.lm2:13202](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13202)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ee124e5905b73827).

  <a id="reading-method-capi_ee124e5905b73827"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firhilbf_copy`](../../docs/core_catalog/bindings/audio.lm2#L7394)

  Copy object including all internal objects and state

  **Call shape [`firhilbf_copy`](../../docs/core_catalog/bindings/audio.lm2#L7394):**

  ```lm2
  audio.dsp\liquid_dsp\firhilbf_copy(input__q)
  ```

  <a id="worked-capi_557ff2f26e303421"></a>
  **LMX example · `firhilbf_copy`**

  Collect the inputs of `firhilbf_copy` in one method description.

  ```lm2
  ReadFirhilbfCopy:
      _q :audio.dsp\liquid_dsp\firhilbf
      return: audio.dsp\liquid_dsp\firhilbf
      run:
          return: audio.dsp\liquid_dsp\firhilbf_copy(_q)
  ```

  Calling `run` yields a `firhilbf` value that another method of the same input type can receive.

  **C implementation:** [firhilb.proto.c:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirhilb.proto.c&lang=en#line-111)

  Source: [liquid.h:3608](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3608) · [LMX adapter: audio.lm2:7388](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7388) · [liquid.h:3677](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3677) · [LMX adapter: audio.lm2:7388](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7388)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_557ff2f26e303421).

  <a id="reading-method-capi_557ff2f26e303421"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firhilbf_create`](../../docs/core_catalog/bindings/audio.lm2#L24315)

  Create a firhilb object with a particular filter semi-length and desired stop-band attenuation. Internally the object designs a half-band filter based on applying a Kaiser-Bessel window to a sinc function to guarantee zeros at all off-center odd indexed samples.

  **Call shape [`firhilbf_create`](../../docs/core_catalog/bindings/audio.lm2#L24315):**

  ```lm2
  audio.dsp\liquid_dsp\firhilbf_create(input__m input__as)
  ```

  **C implementation:** [firhilb.proto.c:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirhilb.proto.c&lang=en#line-60)

  Source: [liquid.h:3598](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3598) · [LMX adapter: audio.lm2:24305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24305) · [liquid.h:3677](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3677) · [LMX adapter: audio.lm2:24305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24305)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_85437751c9e1d940).

  <a id="reading-method-capi_85437751c9e1d940"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firhilbf_decim_execute`](../../docs/core_catalog/bindings/audio.lm2#L13228)

  Execute Hilbert transform decimator (real to complex)

  **Call shape [`firhilbf_decim_execute`](../../docs/core_catalog/bindings/audio.lm2#L13228):**

  ```lm2
  audio.dsp\liquid_dsp\firhilbf_decim_execute(input__q input__x input__y)
  ```

  **C implementation:** [firhilb.proto.c:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirhilb.proto.c&lang=en#line-275)

  Source: [liquid.h:3639](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3639) · [LMX adapter: audio.lm2:13218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13218) · [liquid.h:3677](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3677) · [LMX adapter: audio.lm2:13218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13218)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1ebf094e6f062891).

  <a id="reading-method-capi_1ebf094e6f062891"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firhilbf_decim_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L13245)

  Execute Hilbert transform decimator (real to complex) on a block of samples

  **Call shape [`firhilbf_decim_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L13245):**

  ```lm2
  audio.dsp\liquid_dsp\firhilbf_decim_execute_block(input__q input__x input__n input__y)
  ```

  **C implementation:** [firhilb.proto.c:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirhilb.proto.c&lang=en#line-307)

  Source: [liquid.h:3647](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3647) · [LMX adapter: audio.lm2:13233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13233) · [liquid.h:3677](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3677) · [LMX adapter: audio.lm2:13233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13233)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0bc22e1637b78f87).

  <a id="reading-method-capi_0bc22e1637b78f87"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firhilbf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L7404)

  Destroy finite impulse response Hilbert transform, freeing all internally-allocated memory and objects.

  **Call shape [`firhilbf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L7404):**

  ```lm2
  audio.dsp\liquid_dsp\firhilbf_destroy(input__q)
  ```

  **C implementation:** [firhilb.proto.c:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirhilb.proto.c&lang=en#line-136)

  Source: [liquid.h:3611](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3611) · [LMX adapter: audio.lm2:7398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7398) · [liquid.h:3677](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3677) · [LMX adapter: audio.lm2:7398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7398)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d557ad81326f707a).

  <a id="reading-method-capi_d557ad81326f707a"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firhilbf_interp_execute`](../../docs/core_catalog/bindings/audio.lm2#L13197)

  Execute Hilbert transform interpolator (real to complex)

  **Call shape [`firhilbf_interp_execute`](../../docs/core_catalog/bindings/audio.lm2#L13197):**

  ```lm2
  audio.dsp\liquid_dsp\firhilbf_interp_execute(input__q input__x input__y)
  ```

  **C implementation:** [firhilb.proto.c:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirhilb.proto.c&lang=en#line-324)

  Source: [liquid.h:3658](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3658) · [LMX adapter: audio.lm2:13187](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13187) · [liquid.h:3677](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3677) · [LMX adapter: audio.lm2:13187](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13187)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_03136347b6782b82).

  <a id="reading-method-capi_03136347b6782b82"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firhilbf_interp_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L13262)

  Execute Hilbert transform interpolator (complex to real) on a block of samples

  **Call shape [`firhilbf_interp_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L13262):**

  ```lm2
  audio.dsp\liquid_dsp\firhilbf_interp_execute_block(input__q input__x input__n input__y)
  ```

  **C implementation:** [firhilb.proto.c:354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirhilb.proto.c&lang=en#line-354)

  Source: [liquid.h:3666](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3666) · [LMX adapter: audio.lm2:13250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13250) · [liquid.h:3677](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3677) · [LMX adapter: audio.lm2:13250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13250)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_13b82574f0e2a6b2).

  <a id="reading-method-capi_13b82574f0e2a6b2"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firhilbf_print`](../../docs/core_catalog/bindings/audio.lm2#L7410)

  Print firhilb object internals to stdout

  **Call shape [`firhilbf_print`](../../docs/core_catalog/bindings/audio.lm2#L7410):**

  ```lm2
  audio.dsp\liquid_dsp\firhilbf_print(input__q)
  ```

  **C implementation:** [firhilb.proto.c:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirhilb.proto.c&lang=en#line-158)

  Source: [liquid.h:3615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3615) · [LMX adapter: audio.lm2:7398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7398) · [liquid.h:3677](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3677) · [LMX adapter: audio.lm2:7398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7398)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_8f4b14574955bfd0).

  <a id="reading-method-capi_8f4b14574955bfd0"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firhilbf_r2c_execute`](../../docs/core_catalog/bindings/audio.lm2#L13182)

  Execute Hilbert transform (real to complex)

  **Call shape [`firhilbf_r2c_execute`](../../docs/core_catalog/bindings/audio.lm2#L13182):**

  ```lm2
  audio.dsp\liquid_dsp\firhilbf_r2c_execute(input__q input__x input__y)
  ```

  **C implementation:** [firhilb.proto.c:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirhilb.proto.c&lang=en#line-182)

  Source: [liquid.h:3621](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3621) · [LMX adapter: audio.lm2:13172](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13172) · [liquid.h:3677](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3677) · [LMX adapter: audio.lm2:13172](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13172)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f78b6dc218f278a3).

  <a id="reading-method-capi_f78b6dc218f278a3"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firhilbf_reset`](../../docs/core_catalog/bindings/audio.lm2#L7416)

  Reset firhilb object internal state

  **Call shape [`firhilbf_reset`](../../docs/core_catalog/bindings/audio.lm2#L7416):**

  ```lm2
  audio.dsp\liquid_dsp\firhilbf_reset(input__q)
  ```

  **C implementation:** [firhilb.proto.c:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirhilb.proto.c&lang=en#line-165)

  Source: [liquid.h:3618](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3618) · [LMX adapter: audio.lm2:7398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7398) · [liquid.h:3677](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3677) · [LMX adapter: audio.lm2:7398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7398)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1e5f85a4b7c3471e).

  <a id="reading-method-capi_1e5f85a4b7c3471e"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

<a id="family-dsp-firinterp"></a>
### FIR interpolation

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_x`, `_y`, `_n` | One input sample produces M outputs. In `execute_block`, the input has `_n` elements and the output `_n×M`. |
| `_h`, `_h_len` | Filter coefficients and their count. |
| `_interp` | Integer sample-rate change factor. |
| `_type`, `_m`, `_beta`, `_dt` | Prototype type; for pulse-shaping filters, `_k` is samples per symbol, `_m` delay in symbols, `_beta` roll-off, and `_dt`/`_mu` a fractional-sample offset. |
| `_as` | Frequency/bandwidth are normalized to sample rate; attenuation `_as`/`_As` and passband ripple `_ap` are in dB. |
| `_scale` | Output-sample scale: a value for `set_scale`, a result location for `get_scale`. |

- [`audio.dsp\firinterp_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L7427)

  Copy object including all internal objects and state

  **Call shape [`firinterp_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L7427):**

  ```lm2
  audio.dsp\liquid_dsp\firinterp_cccf_copy(input__q)
  ```

  **C implementation:** [firinterp.proto.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirinterp.proto.c&lang=en#line-187)

  Source: [liquid.h:4353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4353) · [LMX adapter: audio.lm2:7421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7421) · [liquid.h:4420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4420) · [LMX adapter: audio.lm2:7421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7421)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_50ca09588bce9136).

  <a id="reading-method-capi_50ca09588bce9136"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firinterp_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L25454)

  Create interpolator from external coefficients. Internally the interpolator creates a polyphase filter bank to efficiently realize resampling of the input signal. If the input filter length is not a multiple of the interpolation factor \(M\), the object internally pads the coefficients with zeros to compensate.

  **Call shape [`firinterp_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L25454):**

  ```lm2
  audio.dsp\liquid_dsp\firinterp_cccf_create(input__interp input__h input__h_len)
  ```

  **C implementation:** [firinterp.proto.c:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirinterp.proto.c&lang=en#line-41)

  Source: [liquid.h:4309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4309) · [LMX adapter: audio.lm2:25442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25442) · [liquid.h:4420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4420) · [LMX adapter: audio.lm2:25442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25442)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_cfd7129cd59d4d0c).

  <a id="reading-method-capi_cfd7129cd59d4d0c"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firinterp_cccf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L25658)

  Create interpolator from filter prototype prototype (Kaiser-Bessel windowed-sinc function)

  **Call shape [`firinterp_cccf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L25658):**

  ```lm2
  audio.dsp\liquid_dsp\firinterp_cccf_create_kaiser(input__interp input__m input__as)
  ```

  **C implementation:** [firinterp.proto.c:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirinterp.proto.c&lang=en#line-81)

  Source: [liquid.h:4322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4322) · [LMX adapter: audio.lm2:25649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25649) · [liquid.h:4420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4420) · [LMX adapter: audio.lm2:25649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25649)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ae0f9f3b5e3e8a9a).

  <a id="reading-method-capi_ae0f9f3b5e3e8a9a"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firinterp_cccf_create_linear`](../../docs/core_catalog/bindings/audio.lm2#L30695)

  Create linear interpolator object

  **Call shape [`firinterp_cccf_create_linear`](../../docs/core_catalog/bindings/audio.lm2#L30695):**

  ```lm2
  audio.dsp\liquid_dsp\firinterp_cccf_create_linear(input__interp)
  ```

  **C implementation:** [firinterp.proto.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirinterp.proto.c&lang=en#line-148)

  Source: [liquid.h:4343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4343) · [LMX adapter: audio.lm2:30689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30689) · [liquid.h:4420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4420) · [LMX adapter: audio.lm2:30689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30689)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_12e44c5b8e43cdf8).

  <a id="reading-method-capi_12e44c5b8e43cdf8"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firinterp_cccf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L15849)

  Create interpolator object from filter prototype

  **Call shape [`firinterp_cccf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L15849):**

  ```lm2
  audio.dsp\liquid_dsp\firinterp_cccf_create_prototype(input__type input__interp input__m input__beta input__dt)
  ```

  **C implementation:** [firinterp.proto.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirinterp.proto.c&lang=en#line-115)

  Source: [liquid.h:4331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4331) · [LMX adapter: audio.lm2:15837](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15837) · [liquid.h:4420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4420) · [LMX adapter: audio.lm2:15837](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15837)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_fddc6f096bdc4001).

  <a id="reading-method-capi_fddc6f096bdc4001"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firinterp_cccf_create_window`](../../docs/core_catalog/bindings/audio.lm2#L30663)

  Create window interpolator object

  **Call shape [`firinterp_cccf_create_window`](../../docs/core_catalog/bindings/audio.lm2#L30663):**

  ```lm2
  audio.dsp\liquid_dsp\firinterp_cccf_create_window(input__interp input__m)
  ```

  **C implementation:** [firinterp.proto.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirinterp.proto.c&lang=en#line-167)

  Source: [liquid.h:4347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4347) · [LMX adapter: audio.lm2:30656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30656) · [liquid.h:4420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4420) · [LMX adapter: audio.lm2:30656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30656)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2d45f92030c3c384).

  <a id="reading-method-capi_2d45f92030c3c384"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firinterp_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L7437)

  Destroy firinterp object, freeing all internal memory

  **Call shape [`firinterp_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L7437):**

  ```lm2
  audio.dsp\liquid_dsp\firinterp_cccf_destroy(input__q)
  ```

  **C implementation:** [firinterp.proto.c:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirinterp.proto.c&lang=en#line-204)

  Source: [liquid.h:4356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4356) · [LMX adapter: audio.lm2:7431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7431) · [liquid.h:4420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4420) · [LMX adapter: audio.lm2:7431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7431)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a71f66c757a302ee).

  <a id="reading-method-capi_a71f66c757a302ee"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firinterp_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L13290)

  Execute interpolation on single input sample and write \(M\) output samples (\(M\) is the interpolation factor)

  **Call shape [`firinterp_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L13290):**

  ```lm2
  audio.dsp\liquid_dsp\firinterp_cccf_execute(input__q input__x input__y)
  ```

  **C implementation:** [firinterp.proto.c:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirinterp.proto.c&lang=en#line-259)

  Source: [liquid.h:4383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4383) · [LMX adapter: audio.lm2:13280](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13280) · [liquid.h:4420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4420) · [LMX adapter: audio.lm2:13280](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13280)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1ef9bb839ab1d3e2).

  <a id="reading-method-capi_1ef9bb839ab1d3e2"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firinterp_cccf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L13333)

  Execute interpolation on block of input samples, increasing the sample rate of the input by the interpolation factor \(M\).

  **Call shape [`firinterp_cccf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L13333):**

  ```lm2
  audio.dsp\liquid_dsp\firinterp_cccf_execute_block(input__q input__x input__n input__y)
  ```

  **C implementation:** [firinterp.proto.c:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirinterp.proto.c&lang=en#line-279)

  Source: [liquid.h:4392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4392) · [LMX adapter: audio.lm2:13320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13320) · [liquid.h:4420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4420) · [LMX adapter: audio.lm2:13320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13320)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_bbd8526b6f8be331).

  <a id="reading-method-capi_bbd8526b6f8be331"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firinterp_cccf_flush`](../../docs/core_catalog/bindings/audio.lm2#L13315)

  Execute interpolation with zero-valued input (e.g. flush internal state)

  **Call shape [`firinterp_cccf_flush`](../../docs/core_catalog/bindings/audio.lm2#L13315):**

  ```lm2
  audio.dsp\liquid_dsp\firinterp_cccf_flush(input__q input__y)
  ```

  **C implementation:** [firinterp.proto.c:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirinterp.proto.c&lang=en#line-295)

  Source: [liquid.h:4403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4403) · [LMX adapter: audio.lm2:13307](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13307) · [liquid.h:4420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4420) · [LMX adapter: audio.lm2:13307](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13307)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_bf6a0bf12fa9a44a).

  <a id="reading-method-capi_bf6a0bf12fa9a44a"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firinterp_cccf_get_interp_rate`](../../docs/core_catalog/bindings/audio.lm2#L7459)

  Get interpolation rate

  **Call shape [`firinterp_cccf_get_interp_rate`](../../docs/core_catalog/bindings/audio.lm2#L7459):**

  ```lm2
  audio.dsp\liquid_dsp\firinterp_cccf_get_interp_rate(input__q)
  ```

  **C implementation:** [firinterp.proto.c:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirinterp.proto.c&lang=en#line-226)

  Source: [liquid.h:4365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4365) · [LMX adapter: audio.lm2:7453](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7453) · [liquid.h:4420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4420) · [LMX adapter: audio.lm2:7453](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7453)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_95b952ca94d77f7c).

  <a id="reading-method-capi_95b952ca94d77f7c"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firinterp_cccf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L13303)

  Get output scaling for interpolator

  **Call shape [`firinterp_cccf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L13303):**

  ```lm2
  audio.dsp\liquid_dsp\firinterp_cccf_get_scale(input__q input__scale)
  ```

  **C implementation:** [firinterp.proto.c:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirinterp.proto.c&lang=en#line-249)

  Source: [liquid.h:4377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4377) · [LMX adapter: audio.lm2:13295](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13295) · [liquid.h:4420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4420) · [LMX adapter: audio.lm2:13295](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13295)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_737fb14432c6f5bf).

  <a id="reading-method-capi_737fb14432c6f5bf"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firinterp_cccf_get_sub_len`](../../docs/core_catalog/bindings/audio.lm2#L7465)

  Get sub-filter length (length of each poly-phase filter)

  **Call shape [`firinterp_cccf_get_sub_len`](../../docs/core_catalog/bindings/audio.lm2#L7465):**

  ```lm2
  audio.dsp\liquid_dsp\firinterp_cccf_get_sub_len(input__q)
  ```

  <a id="worked-capi_2b7657612e8cd0a9"></a>
  **LMX example · `firinterp_cccf_get_sub_len`**

  Compare the result of `firinterp_cccf_get_sub_len` with a threshold of 16, including the boundary.

  ```lm2
  measured :uint audio.dsp\liquid_dsp\firinterp_cccf_get_sub_len(_q)
  atLeast16 :int (measured >= 16)
  ```

  The test is false for 15 and true for 16. The measured value remains available.

  **C implementation:** [firinterp.proto.c:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirinterp.proto.c&lang=en#line-232)

  Source: [liquid.h:4368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4368) · [LMX adapter: audio.lm2:7453](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7453) · [liquid.h:4420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4420) · [LMX adapter: audio.lm2:7453](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7453)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2b7657612e8cd0a9).

  <a id="reading-method-capi_2b7657612e8cd0a9"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firinterp_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L7443)

  Print firinterp object's internal properties to stdout

  **Call shape [`firinterp_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L7443):**

  ```lm2
  audio.dsp\liquid_dsp\firinterp_cccf_print(input__q)
  ```

  **C implementation:** [firinterp.proto.c:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirinterp.proto.c&lang=en#line-213)

  Source: [liquid.h:4359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4359) · [LMX adapter: audio.lm2:7431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7431) · [liquid.h:4420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4420) · [LMX adapter: audio.lm2:7431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7431)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_010087db6e093286).

  <a id="reading-method-capi_010087db6e093286"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firinterp_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L7449)

  Reset internal state

  **Call shape [`firinterp_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L7449):**

  ```lm2
  audio.dsp\liquid_dsp\firinterp_cccf_reset(input__q)
  ```

  **C implementation:** [firinterp.proto.c:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirinterp.proto.c&lang=en#line-220)

  Source: [liquid.h:4362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4362) · [LMX adapter: audio.lm2:7431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7431) · [liquid.h:4420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4420) · [LMX adapter: audio.lm2:7431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7431)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_430db40c921e2edc).

  <a id="reading-method-capi_430db40c921e2edc"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firinterp_cccf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L13275)

  Set output scaling for interpolator

  **Call shape [`firinterp_cccf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L13275):**

  ```lm2
  audio.dsp\liquid_dsp\firinterp_cccf_set_scale(input__q input__scale)
  ```

  **C implementation:** [firinterp.proto.c:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirinterp.proto.c&lang=en#line-240)

  Source: [liquid.h:4371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4371) · [LMX adapter: audio.lm2:13267](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13267) · [liquid.h:4420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4420) · [LMX adapter: audio.lm2:13267](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13267)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d279c60515a5799e).

  <a id="reading-method-capi_d279c60515a5799e"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firinterp_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L7476)

  Copy object including all internal objects and state

  **Call shape [`firinterp_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L7476):**

  ```lm2
  audio.dsp\liquid_dsp\firinterp_crcf_copy(input__q)
  ```

  **C implementation:** [firinterp.proto.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirinterp.proto.c&lang=en#line-187)

  Source: [liquid.h:4353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4353) · [LMX adapter: audio.lm2:7470](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7470) · [liquid.h:4415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4415) · [LMX adapter: audio.lm2:7470](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7470)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0d2e4560dbc4b29b).

  <a id="reading-method-capi_0d2e4560dbc4b29b"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firinterp_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L25173)

  Create interpolator from external coefficients. Internally the interpolator creates a polyphase filter bank to efficiently realize resampling of the input signal. If the input filter length is not a multiple of the interpolation factor \(M\), the object internally pads the coefficients with zeros to compensate.

  **Call shape [`firinterp_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L25173):**

  ```lm2
  audio.dsp\liquid_dsp\firinterp_crcf_create(input__interp input__h input__h_len)
  ```

  **C implementation:** [firinterp.proto.c:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirinterp.proto.c&lang=en#line-41)

  Source: [liquid.h:4309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4309) · [LMX adapter: audio.lm2:25161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25161) · [liquid.h:4415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4415) · [LMX adapter: audio.lm2:25161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25161)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_83c4027163ea08ad).

  <a id="reading-method-capi_83c4027163ea08ad"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firinterp_crcf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L25671)

  Create interpolator from filter prototype prototype (Kaiser-Bessel windowed-sinc function)

  **Call shape [`firinterp_crcf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L25671):**

  ```lm2
  audio.dsp\liquid_dsp\firinterp_crcf_create_kaiser(input__interp input__m input__as)
  ```

  **C implementation:** [firinterp.proto.c:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirinterp.proto.c&lang=en#line-81)

  Source: [liquid.h:4322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4322) · [LMX adapter: audio.lm2:25662](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25662) · [liquid.h:4415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4415) · [LMX adapter: audio.lm2:25662](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25662)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2dd9c1ec518e09cd).

  <a id="reading-method-capi_2dd9c1ec518e09cd"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firinterp_crcf_create_linear`](../../docs/core_catalog/bindings/audio.lm2#L30705)

  Create linear interpolator object

  **Call shape [`firinterp_crcf_create_linear`](../../docs/core_catalog/bindings/audio.lm2#L30705):**

  ```lm2
  audio.dsp\liquid_dsp\firinterp_crcf_create_linear(input__interp)
  ```

  **C implementation:** [firinterp.proto.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirinterp.proto.c&lang=en#line-148)

  Source: [liquid.h:4343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4343) · [LMX adapter: audio.lm2:30699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30699) · [liquid.h:4415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4415) · [LMX adapter: audio.lm2:30699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30699)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a3348b36b1dc7ec6).

  <a id="reading-method-capi_a3348b36b1dc7ec6"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firinterp_crcf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L15865)

  Create interpolator object from filter prototype

  **Call shape [`firinterp_crcf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L15865):**

  ```lm2
  audio.dsp\liquid_dsp\firinterp_crcf_create_prototype(input__type input__interp input__m input__beta input__dt)
  ```

  **C implementation:** [firinterp.proto.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirinterp.proto.c&lang=en#line-115)

  Source: [liquid.h:4331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4331) · [LMX adapter: audio.lm2:15853](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15853) · [liquid.h:4415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4415) · [LMX adapter: audio.lm2:15853](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15853)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_abac0b34b7173333).

  <a id="reading-method-capi_abac0b34b7173333"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firinterp_crcf_create_window`](../../docs/core_catalog/bindings/audio.lm2#L30674)

  Create window interpolator object

  **Call shape [`firinterp_crcf_create_window`](../../docs/core_catalog/bindings/audio.lm2#L30674):**

  ```lm2
  audio.dsp\liquid_dsp\firinterp_crcf_create_window(input__interp input__m)
  ```

  **C implementation:** [firinterp.proto.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirinterp.proto.c&lang=en#line-167)

  Source: [liquid.h:4347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4347) · [LMX adapter: audio.lm2:30667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30667) · [liquid.h:4415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4415) · [LMX adapter: audio.lm2:30667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30667)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_eac7316b4f2185ee).

  <a id="reading-method-capi_eac7316b4f2185ee"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firinterp_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L7486)

  Destroy firinterp object, freeing all internal memory

  **Call shape [`firinterp_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L7486):**

  ```lm2
  audio.dsp\liquid_dsp\firinterp_crcf_destroy(input__q)
  ```

  **C implementation:** [firinterp.proto.c:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirinterp.proto.c&lang=en#line-204)

  Source: [liquid.h:4356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4356) · [LMX adapter: audio.lm2:7480](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7480) · [liquid.h:4415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4415) · [LMX adapter: audio.lm2:7480](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7480)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_264c4edcd67950e2).

  <a id="reading-method-capi_264c4edcd67950e2"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firinterp_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L13361)

  Execute interpolation on single input sample and write \(M\) output samples (\(M\) is the interpolation factor)

  **Call shape [`firinterp_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L13361):**

  ```lm2
  audio.dsp\liquid_dsp\firinterp_crcf_execute(input__q input__x input__y)
  ```

  **C implementation:** [firinterp.proto.c:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirinterp.proto.c&lang=en#line-259)

  Source: [liquid.h:4383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4383) · [LMX adapter: audio.lm2:13351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13351) · [liquid.h:4415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4415) · [LMX adapter: audio.lm2:13351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13351)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0ce6fe80a8303c43).

  <a id="reading-method-capi_0ce6fe80a8303c43"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firinterp_crcf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L13405)

  Execute interpolation on block of input samples, increasing the sample rate of the input by the interpolation factor \(M\).

  **Call shape [`firinterp_crcf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L13405):**

  ```lm2
  audio.dsp\liquid_dsp\firinterp_crcf_execute_block(input__q input__x input__n input__y)
  ```

  **C implementation:** [firinterp.proto.c:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirinterp.proto.c&lang=en#line-279)

  Source: [liquid.h:4392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4392) · [LMX adapter: audio.lm2:13392](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13392) · [liquid.h:4415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4415) · [LMX adapter: audio.lm2:13392](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13392)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_23efcb9ee42e7069).

  <a id="reading-method-capi_23efcb9ee42e7069"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firinterp_crcf_flush`](../../docs/core_catalog/bindings/audio.lm2#L13387)

  Execute interpolation with zero-valued input (e.g. flush internal state)

  **Call shape [`firinterp_crcf_flush`](../../docs/core_catalog/bindings/audio.lm2#L13387):**

  ```lm2
  audio.dsp\liquid_dsp\firinterp_crcf_flush(input__q input__y)
  ```

  **C implementation:** [firinterp.proto.c:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirinterp.proto.c&lang=en#line-295)

  Source: [liquid.h:4403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4403) · [LMX adapter: audio.lm2:13379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13379) · [liquid.h:4415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4415) · [LMX adapter: audio.lm2:13379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13379)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_bb715d7c84af20fc).

  <a id="reading-method-capi_bb715d7c84af20fc"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firinterp_crcf_get_interp_rate`](../../docs/core_catalog/bindings/audio.lm2#L7508)

  Get interpolation rate

  **Call shape [`firinterp_crcf_get_interp_rate`](../../docs/core_catalog/bindings/audio.lm2#L7508):**

  ```lm2
  audio.dsp\liquid_dsp\firinterp_crcf_get_interp_rate(input__q)
  ```

  **C implementation:** [firinterp.proto.c:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirinterp.proto.c&lang=en#line-226)

  Source: [liquid.h:4365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4365) · [LMX adapter: audio.lm2:7502](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7502) · [liquid.h:4415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4415) · [LMX adapter: audio.lm2:7502](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7502)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9afd2391dc46da3f).

  <a id="reading-method-capi_9afd2391dc46da3f"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firinterp_crcf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L13374)

  Get output scaling for interpolator

  **Call shape [`firinterp_crcf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L13374):**

  ```lm2
  audio.dsp\liquid_dsp\firinterp_crcf_get_scale(input__q input__scale)
  ```

  **C implementation:** [firinterp.proto.c:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirinterp.proto.c&lang=en#line-249)

  Source: [liquid.h:4377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4377) · [LMX adapter: audio.lm2:13366](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13366) · [liquid.h:4415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4415) · [LMX adapter: audio.lm2:13366](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13366)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_8687bbf477f01ef8).

  <a id="reading-method-capi_8687bbf477f01ef8"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firinterp_crcf_get_sub_len`](../../docs/core_catalog/bindings/audio.lm2#L7514)

  Get sub-filter length (length of each poly-phase filter)

  **Call shape [`firinterp_crcf_get_sub_len`](../../docs/core_catalog/bindings/audio.lm2#L7514):**

  ```lm2
  audio.dsp\liquid_dsp\firinterp_crcf_get_sub_len(input__q)
  ```

  **C implementation:** [firinterp.proto.c:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirinterp.proto.c&lang=en#line-232)

  Source: [liquid.h:4368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4368) · [LMX adapter: audio.lm2:7502](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7502) · [liquid.h:4415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4415) · [LMX adapter: audio.lm2:7502](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7502)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9c9dd221bd342458).

  <a id="reading-method-capi_9c9dd221bd342458"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firinterp_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L7492)

  Print firinterp object's internal properties to stdout

  **Call shape [`firinterp_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L7492):**

  ```lm2
  audio.dsp\liquid_dsp\firinterp_crcf_print(input__q)
  ```

  **C implementation:** [firinterp.proto.c:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirinterp.proto.c&lang=en#line-213)

  Source: [liquid.h:4359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4359) · [LMX adapter: audio.lm2:7480](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7480) · [liquid.h:4415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4415) · [LMX adapter: audio.lm2:7480](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7480)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_751d178a94e6c86f).

  <a id="reading-method-capi_751d178a94e6c86f"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firinterp_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L7498)

  Reset internal state

  **Call shape [`firinterp_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L7498):**

  ```lm2
  audio.dsp\liquid_dsp\firinterp_crcf_reset(input__q)
  ```

  **C implementation:** [firinterp.proto.c:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirinterp.proto.c&lang=en#line-220)

  Source: [liquid.h:4362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4362) · [LMX adapter: audio.lm2:7480](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7480) · [liquid.h:4415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4415) · [LMX adapter: audio.lm2:7480](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7480)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_8340754c95731392).

  <a id="reading-method-capi_8340754c95731392"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firinterp_crcf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L13346)

  Set output scaling for interpolator

  **Call shape [`firinterp_crcf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L13346):**

  ```lm2
  audio.dsp\liquid_dsp\firinterp_crcf_set_scale(input__q input__scale)
  ```

  **C implementation:** [firinterp.proto.c:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirinterp.proto.c&lang=en#line-240)

  Source: [liquid.h:4371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4371) · [LMX adapter: audio.lm2:13338](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13338) · [liquid.h:4415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4415) · [LMX adapter: audio.lm2:13338](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13338)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4337277aacb941be).

  <a id="reading-method-capi_4337277aacb941be"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firinterp_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L7525)

  Copy object including all internal objects and state

  **Call shape [`firinterp_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L7525):**

  ```lm2
  audio.dsp\liquid_dsp\firinterp_rrrf_copy(input__q)
  ```

  **C implementation:** [firinterp.proto.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirinterp.proto.c&lang=en#line-187)

  Source: [liquid.h:4353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4353) · [LMX adapter: audio.lm2:7519](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7519) · [liquid.h:4410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4410) · [LMX adapter: audio.lm2:7519](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7519)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1737ebb6ed896acf).

  <a id="reading-method-capi_1737ebb6ed896acf"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firinterp_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L25189)

  Create interpolator from external coefficients. Internally the interpolator creates a polyphase filter bank to efficiently realize resampling of the input signal. If the input filter length is not a multiple of the interpolation factor \(M\), the object internally pads the coefficients with zeros to compensate.

  **Call shape [`firinterp_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L25189):**

  ```lm2
  audio.dsp\liquid_dsp\firinterp_rrrf_create(input__interp input__h input__h_len)
  ```

  **C implementation:** [firinterp.proto.c:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirinterp.proto.c&lang=en#line-41)

  Source: [liquid.h:4309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4309) · [LMX adapter: audio.lm2:25177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25177) · [liquid.h:4410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4410) · [LMX adapter: audio.lm2:25177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25177)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_24c9e7eead3c3a39).

  <a id="reading-method-capi_24c9e7eead3c3a39"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firinterp_rrrf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L25684)

  Create interpolator from filter prototype prototype (Kaiser-Bessel windowed-sinc function)

  **Call shape [`firinterp_rrrf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L25684):**

  ```lm2
  audio.dsp\liquid_dsp\firinterp_rrrf_create_kaiser(input__interp input__m input__as)
  ```

  **C implementation:** [firinterp.proto.c:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirinterp.proto.c&lang=en#line-81)

  Source: [liquid.h:4322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4322) · [LMX adapter: audio.lm2:25675](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25675) · [liquid.h:4410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4410) · [LMX adapter: audio.lm2:25675](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25675)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d5d6d24c43fccc4e).

  <a id="reading-method-capi_d5d6d24c43fccc4e"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firinterp_rrrf_create_linear`](../../docs/core_catalog/bindings/audio.lm2#L30715)

  Create linear interpolator object

  **Call shape [`firinterp_rrrf_create_linear`](../../docs/core_catalog/bindings/audio.lm2#L30715):**

  ```lm2
  audio.dsp\liquid_dsp\firinterp_rrrf_create_linear(input__interp)
  ```

  **C implementation:** [firinterp.proto.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirinterp.proto.c&lang=en#line-148)

  Source: [liquid.h:4343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4343) · [LMX adapter: audio.lm2:30709](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30709) · [liquid.h:4410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4410) · [LMX adapter: audio.lm2:30709](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30709)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_7bfe88ae7fd333aa).

  <a id="reading-method-capi_7bfe88ae7fd333aa"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firinterp_rrrf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L15881)

  Create interpolator object from filter prototype

  **Call shape [`firinterp_rrrf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L15881):**

  ```lm2
  audio.dsp\liquid_dsp\firinterp_rrrf_create_prototype(input__type input__interp input__m input__beta input__dt)
  ```

  **C implementation:** [firinterp.proto.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirinterp.proto.c&lang=en#line-115)

  Source: [liquid.h:4331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4331) · [LMX adapter: audio.lm2:15869](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15869) · [liquid.h:4410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4410) · [LMX adapter: audio.lm2:15869](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15869)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2dfb6ec7333d18c7).

  <a id="reading-method-capi_2dfb6ec7333d18c7"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firinterp_rrrf_create_window`](../../docs/core_catalog/bindings/audio.lm2#L30685)

  Create window interpolator object

  **Call shape [`firinterp_rrrf_create_window`](../../docs/core_catalog/bindings/audio.lm2#L30685):**

  ```lm2
  audio.dsp\liquid_dsp\firinterp_rrrf_create_window(input__interp input__m)
  ```

  **C implementation:** [firinterp.proto.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirinterp.proto.c&lang=en#line-167)

  Source: [liquid.h:4347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4347) · [LMX adapter: audio.lm2:30678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30678) · [liquid.h:4410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4410) · [LMX adapter: audio.lm2:30678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30678)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_de35a8a6ff1babcd).

  <a id="reading-method-capi_de35a8a6ff1babcd"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firinterp_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L7535)

  Destroy firinterp object, freeing all internal memory

  **Call shape [`firinterp_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L7535):**

  ```lm2
  audio.dsp\liquid_dsp\firinterp_rrrf_destroy(input__q)
  ```

  **C implementation:** [firinterp.proto.c:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirinterp.proto.c&lang=en#line-204)

  Source: [liquid.h:4356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4356) · [LMX adapter: audio.lm2:7529](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7529) · [liquid.h:4410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4410) · [LMX adapter: audio.lm2:7529](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7529)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_58b399811ffc8cb1).

  <a id="reading-method-capi_58b399811ffc8cb1"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firinterp_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L13433)

  Execute interpolation on single input sample and write \(M\) output samples (\(M\) is the interpolation factor)

  **Call shape [`firinterp_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L13433):**

  ```lm2
  audio.dsp\liquid_dsp\firinterp_rrrf_execute(input__q input__x input__y)
  ```

  **C implementation:** [firinterp.proto.c:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirinterp.proto.c&lang=en#line-259)

  Source: [liquid.h:4383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4383) · [LMX adapter: audio.lm2:13423](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13423) · [liquid.h:4410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4410) · [LMX adapter: audio.lm2:13423](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13423)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b20c6d67334234ea).

  <a id="reading-method-capi_b20c6d67334234ea"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firinterp_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L13476)

  Execute interpolation on block of input samples, increasing the sample rate of the input by the interpolation factor \(M\).

  **Call shape [`firinterp_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L13476):**

  ```lm2
  audio.dsp\liquid_dsp\firinterp_rrrf_execute_block(input__q input__x input__n input__y)
  ```

  **C implementation:** [firinterp.proto.c:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirinterp.proto.c&lang=en#line-279)

  Source: [liquid.h:4392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4392) · [LMX adapter: audio.lm2:13463](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13463) · [liquid.h:4410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4410) · [LMX adapter: audio.lm2:13463](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13463)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_38a8bc6c91c76e4e).

  <a id="reading-method-capi_38a8bc6c91c76e4e"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firinterp_rrrf_flush`](../../docs/core_catalog/bindings/audio.lm2#L13458)

  Execute interpolation with zero-valued input (e.g. flush internal state)

  **Call shape [`firinterp_rrrf_flush`](../../docs/core_catalog/bindings/audio.lm2#L13458):**

  ```lm2
  audio.dsp\liquid_dsp\firinterp_rrrf_flush(input__q input__y)
  ```

  **C implementation:** [firinterp.proto.c:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirinterp.proto.c&lang=en#line-295)

  Source: [liquid.h:4403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4403) · [LMX adapter: audio.lm2:13450](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13450) · [liquid.h:4410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4410) · [LMX adapter: audio.lm2:13450](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13450)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2f772bba6c7fd0ae).

  <a id="reading-method-capi_2f772bba6c7fd0ae"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firinterp_rrrf_get_interp_rate`](../../docs/core_catalog/bindings/audio.lm2#L7557)

  Get interpolation rate

  **Call shape [`firinterp_rrrf_get_interp_rate`](../../docs/core_catalog/bindings/audio.lm2#L7557):**

  ```lm2
  audio.dsp\liquid_dsp\firinterp_rrrf_get_interp_rate(input__q)
  ```

  **C implementation:** [firinterp.proto.c:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirinterp.proto.c&lang=en#line-226)

  Source: [liquid.h:4365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4365) · [LMX adapter: audio.lm2:7551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7551) · [liquid.h:4410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4410) · [LMX adapter: audio.lm2:7551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7551)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_68448050cf543af3).

  <a id="reading-method-capi_68448050cf543af3"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firinterp_rrrf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L13446)

  Get output scaling for interpolator

  **Call shape [`firinterp_rrrf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L13446):**

  ```lm2
  audio.dsp\liquid_dsp\firinterp_rrrf_get_scale(input__q input__scale)
  ```

  **C implementation:** [firinterp.proto.c:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirinterp.proto.c&lang=en#line-249)

  Source: [liquid.h:4377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4377) · [LMX adapter: audio.lm2:13438](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13438) · [liquid.h:4410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4410) · [LMX adapter: audio.lm2:13438](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13438)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b2fb1f77f1b344ed).

  <a id="reading-method-capi_b2fb1f77f1b344ed"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firinterp_rrrf_get_sub_len`](../../docs/core_catalog/bindings/audio.lm2#L7563)

  Get sub-filter length (length of each poly-phase filter)

  **Call shape [`firinterp_rrrf_get_sub_len`](../../docs/core_catalog/bindings/audio.lm2#L7563):**

  ```lm2
  audio.dsp\liquid_dsp\firinterp_rrrf_get_sub_len(input__q)
  ```

  **C implementation:** [firinterp.proto.c:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirinterp.proto.c&lang=en#line-232)

  Source: [liquid.h:4368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4368) · [LMX adapter: audio.lm2:7551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7551) · [liquid.h:4410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4410) · [LMX adapter: audio.lm2:7551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7551)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_8d77e9272cf68166).

  <a id="reading-method-capi_8d77e9272cf68166"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firinterp_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L7541)

  Print firinterp object's internal properties to stdout

  **Call shape [`firinterp_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L7541):**

  ```lm2
  audio.dsp\liquid_dsp\firinterp_rrrf_print(input__q)
  ```

  **C implementation:** [firinterp.proto.c:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirinterp.proto.c&lang=en#line-213)

  Source: [liquid.h:4359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4359) · [LMX adapter: audio.lm2:7529](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7529) · [liquid.h:4410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4410) · [LMX adapter: audio.lm2:7529](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7529)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e134f21b2a7a76c9).

  <a id="reading-method-capi_e134f21b2a7a76c9"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firinterp_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L7547)

  Reset internal state

  **Call shape [`firinterp_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L7547):**

  ```lm2
  audio.dsp\liquid_dsp\firinterp_rrrf_reset(input__q)
  ```

  **C implementation:** [firinterp.proto.c:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirinterp.proto.c&lang=en#line-220)

  Source: [liquid.h:4362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4362) · [LMX adapter: audio.lm2:7529](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7529) · [liquid.h:4410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4410) · [LMX adapter: audio.lm2:7529](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7529)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_177877a5e8b86521).

  <a id="reading-method-capi_177877a5e8b86521"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firinterp_rrrf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L13418)

  Set output scaling for interpolator

  **Call shape [`firinterp_rrrf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L13418):**

  ```lm2
  audio.dsp\liquid_dsp\firinterp_rrrf_set_scale(input__q input__scale)
  ```

  **C implementation:** [firinterp.proto.c:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirinterp.proto.c&lang=en#line-240)

  Source: [liquid.h:4371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4371) · [LMX adapter: audio.lm2:13410](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13410) · [liquid.h:4410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4410) · [LMX adapter: audio.lm2:13410](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13410)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ef3b120b1066e0cd).

  <a id="reading-method-capi_ef3b120b1066e0cd"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

<a id="family-dsp-firpfb"></a>
### Polyphase filter bank

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_h`, `_h_len` | Filter coefficients and their count. |
| `_num_filters`, `_i` | Number of bank phases and selected phase index. |
| `_x`, `_y`, `_n` | Input/output samples; a block processes `_n` samples using the selected phase. |
| `_type`, `_k`, `_m`, `_beta` | Prototype type; for pulse-shaping filters, `_k` is samples per symbol, `_m` delay in symbols, `_beta` roll-off, and `_dt`/`_mu` a fractional-sample offset. |
| `_fc`, `_as` | Frequency/bandwidth are normalized to sample rate; attenuation `_as`/`_As` and passband ripple `_ap` are in dB. |
| `_scale` | Output-sample scale: a value for `set_scale`, a result location for `get_scale`. |

- [`audio.dsp\firpfb_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L7574)

  Copy object including all internal objects and state

  **Call shape [`firpfb_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L7574):**

  ```lm2
  audio.dsp\liquid_dsp\firpfb_cccf_copy(input__q)
  ```

  <a id="worked-capi_374a4b65fc94500a"></a>
  **LMX example · `firpfb_cccf_copy`**

  Collect the inputs of `firpfb_cccf_copy` in one method description.

  ```lm2
  ReadFirpfbCccfCopy:
      _q :audio.dsp\liquid_dsp\firpfb_cccf
      return: audio.dsp\liquid_dsp\firpfb_cccf
      run:
          return: audio.dsp\liquid_dsp\firpfb_cccf_copy(_q)
  ```

  Calling `run` yields a `firpfb_cccf` value that another method of the same input type can receive.

  **C implementation:** [firpfb.proto.c:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirpfb.proto.c&lang=en#line-262)

  Source: [liquid.h:4219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4219) · [LMX adapter: audio.lm2:7568](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7568) · [liquid.h:4290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4290) · [LMX adapter: audio.lm2:7568](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7568)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_374a4b65fc94500a).

  <a id="reading-method-capi_374a4b65fc94500a"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firpfb_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L25469)

  Create firpfb object with _num_filters sub-filters each having exactly _h_len/_num_filters coefficients from an external array of coefficients multiple of _num_filters), _h_len >= _num_filters

  **Call shape [`firpfb_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L25469):**

  ```lm2
  audio.dsp\liquid_dsp\firpfb_cccf_create(input__num_filters input__h input__h_len)
  ```

  **C implementation:** [firpfb.proto.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirpfb.proto.c&lang=en#line-45)

  Source: [liquid.h:4150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4150) · [LMX adapter: audio.lm2:25458](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25458) · [liquid.h:4290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4290) · [LMX adapter: audio.lm2:25458](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25458)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_7d3856b0a947b61a).

  <a id="reading-method-capi_7d3856b0a947b61a"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firpfb_cccf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L31115)

  Create firpfb object using Kaiser-Bessel windowed sinc filter design method, using default values for cut-off frequency and stop-band attenuation. This is equivalent to: FIRPFB(_create_kaiser)(_M, _m, 0.5, 60.0) which creates a Nyquist filter at the appropriate cut-off frequency.

  **Call shape [`firpfb_cccf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L31115):**

  ```lm2
  audio.dsp\liquid_dsp\firpfb_cccf_create_default(input__num_filters input__m)
  ```

  **C implementation:** [firpfb.proto.c:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirpfb.proto.c&lang=en#line-95)

  Source: [liquid.h:4161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4161) · [LMX adapter: audio.lm2:31106](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31106) · [liquid.h:4290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4290) · [LMX adapter: audio.lm2:31106](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31106)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_535cb470b49d579f).

  <a id="reading-method-capi_535cb470b49d579f"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firpfb_cccf_create_drnyquist`](../../docs/core_catalog/bindings/audio.lm2#L16190)

  Create from square-root derivative Nyquist prototype

  **Call shape [`firpfb_cccf_create_drnyquist`](../../docs/core_catalog/bindings/audio.lm2#L16190):**

  ```lm2
  audio.dsp\liquid_dsp\firpfb_cccf_create_drnyquist(input__type input__num_filters input__k input__m input__beta)
  ```

  **C implementation:** [firpfb.proto.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirpfb.proto.c&lang=en#line-179)

  Source: [liquid.h:4194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4194) · [LMX adapter: audio.lm2:16178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16178) · [liquid.h:4290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4290) · [LMX adapter: audio.lm2:16178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16178)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1923bab3a7aca921).

  <a id="reading-method-capi_1923bab3a7aca921"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firpfb_cccf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L25833)

  Create firpfb object using Kaiser-Bessel windowed sinc filter design method

  **Call shape [`firpfb_cccf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L25833):**

  ```lm2
  audio.dsp\liquid_dsp\firpfb_cccf_create_kaiser(input__num_filters input__m input__fc input__as)
  ```

  **C implementation:** [firpfb.proto.c:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirpfb.proto.c&lang=en#line-106)

  Source: [liquid.h:4171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4171) · [LMX adapter: audio.lm2:25823](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25823) · [liquid.h:4290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4290) · [LMX adapter: audio.lm2:25823](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25823)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_47b007beec7593e5).

  <a id="reading-method-capi_47b007beec7593e5"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firpfb_cccf_create_rnyquist`](../../docs/core_catalog/bindings/audio.lm2#L16200)

  Create firpfb from square-root Nyquist prototype

  **Call shape [`firpfb_cccf_create_rnyquist`](../../docs/core_catalog/bindings/audio.lm2#L16200):**

  ```lm2
  audio.dsp\liquid_dsp\firpfb_cccf_create_rnyquist(input__type input__num_filters input__k input__m input__beta)
  ```

  **C implementation:** [firpfb.proto.c:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirpfb.proto.c&lang=en#line-142)

  Source: [liquid.h:4182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4182) · [LMX adapter: audio.lm2:16178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16178) · [liquid.h:4290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4290) · [LMX adapter: audio.lm2:16178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16178)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_505793b252ff18db).

  <a id="reading-method-capi_505793b252ff18db"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firpfb_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L7584)

  Destroy firpfb object, freeing all internal memory and destroying all internal objects

  **Call shape [`firpfb_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L7584):**

  ```lm2
  audio.dsp\liquid_dsp\firpfb_cccf_destroy(input__q)
  ```

  **C implementation:** [firpfb.proto.c:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirpfb.proto.c&lang=en#line-286)

  Source: [liquid.h:4222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4222) · [LMX adapter: audio.lm2:7578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7578) · [liquid.h:4290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4290) · [LMX adapter: audio.lm2:7578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7578)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4f8e034e7e9d0223).

  <a id="reading-method-capi_4f8e034e7e9d0223"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firpfb_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L13545)

  Execute vector dot product on the filter's internal buffer and coefficients using the coefficients from sub-filter at index _i

  **Call shape [`firpfb_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L13545):**

  ```lm2
  audio.dsp\liquid_dsp\firpfb_cccf_execute(input__q input__i input__y)
  ```

  **C implementation:** [firpfb.proto.c:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirpfb.proto.c&lang=en#line-349)

  Source: [liquid.h:4257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4257) · [LMX adapter: audio.lm2:13534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13534) · [liquid.h:4290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4290) · [LMX adapter: audio.lm2:13534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13534)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e2455bee2519c6d5).

  <a id="reading-method-capi_e2455bee2519c6d5"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firpfb_cccf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L13583)

  Execute the filter on a block of input samples, all using index _i. In-place operation is permitted (_x and _y may point to the same place in memory)

  **Call shape [`firpfb_cccf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L13583):**

  ```lm2
  audio.dsp\liquid_dsp\firpfb_cccf_execute_block(input__q input__i input__x input__n input__y)
  ```

  **C implementation:** [firpfb.proto.c:377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirpfb.proto.c&lang=en#line-377)

  Source: [liquid.h:4266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4266) · [LMX adapter: audio.lm2:13568](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13568) · [liquid.h:4290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4290) · [LMX adapter: audio.lm2:13568](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13568)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_54bcea6d84edb771).

  <a id="reading-method-capi_54bcea6d84edb771"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firpfb_cccf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L13514)

  Get output scaling for filter

  **Call shape [`firpfb_cccf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L13514):**

  ```lm2
  audio.dsp\liquid_dsp\firpfb_cccf_get_scale(input__q input__scale)
  ```

  **C implementation:** [firpfb.proto.c:323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirpfb.proto.c&lang=en#line-323)

  Source: [liquid.h:4235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4235) · [LMX adapter: audio.lm2:13506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13506) · [liquid.h:4290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4290) · [LMX adapter: audio.lm2:13506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13506)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5c06ba471c00569e).

  <a id="reading-method-capi_5c06ba471c00569e"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firpfb_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L7590)

  Print firpfb object's parameters to stdout

  **Call shape [`firpfb_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L7590):**

  ```lm2
  audio.dsp\liquid_dsp\firpfb_cccf_print(input__q)
  ```

  **C implementation:** [firpfb.proto.c:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirpfb.proto.c&lang=en#line-298)

  Source: [liquid.h:4226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4226) · [LMX adapter: audio.lm2:7578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7578) · [liquid.h:4290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4290) · [LMX adapter: audio.lm2:7578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7578)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4ce8b2ff3c9d8483).

  <a id="reading-method-capi_4ce8b2ff3c9d8483"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firpfb_cccf_push`](../../docs/core_catalog/bindings/audio.lm2#L13501)

  Push sample into filter object's internal buffer

  **Call shape [`firpfb_cccf_push`](../../docs/core_catalog/bindings/audio.lm2#L13501):**

  ```lm2
  audio.dsp\liquid_dsp\firpfb_cccf_push(input__q input__x)
  ```

  **C implementation:** [firpfb.proto.c:331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirpfb.proto.c&lang=en#line-331)

  Source: [liquid.h:4244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4244) · [LMX adapter: audio.lm2:13493](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13493) · [liquid.h:4290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4290) · [LMX adapter: audio.lm2:13493](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13493)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_8e973f82d6662333).

  <a id="reading-method-capi_8e973f82d6662333"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firpfb_cccf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L13563)

  Re-create firpfb object of potentially a different length with different coefficients. If the length of the filter does not change, not memory reallocation is invoked. multiple of _num_filters), _h_len >= _num_filters

  **Call shape [`firpfb_cccf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L13563):**

  ```lm2
  audio.dsp\liquid_dsp\firpfb_cccf_recreate(input__q input__num_filters input__h input__h_len)
  ```

  **C implementation:** [firpfb.proto.c:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirpfb.proto.c&lang=en#line-234)

  Source: [liquid.h:4206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4206) · [LMX adapter: audio.lm2:13550](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13550) · [liquid.h:4290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4290) · [LMX adapter: audio.lm2:13550](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13550)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_418b491c4bea6abc).

  <a id="reading-method-capi_418b491c4bea6abc"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firpfb_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L7596)

  Reset firpfb object's internal buffer

  **Call shape [`firpfb_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L7596):**

  ```lm2
  audio.dsp\liquid_dsp\firpfb_cccf_reset(input__q)
  ```

  **C implementation:** [firpfb.proto.c:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirpfb.proto.c&lang=en#line-309)

  Source: [liquid.h:4241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4241) · [LMX adapter: audio.lm2:7578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7578) · [liquid.h:4290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4290) · [LMX adapter: audio.lm2:7578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7578)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ebf1def19901aeac).

  <a id="reading-method-capi_ebf1def19901aeac"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firpfb_cccf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L13489)

  Set output scaling for filter

  **Call shape [`firpfb_cccf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L13489):**

  ```lm2
  audio.dsp\liquid_dsp\firpfb_cccf_set_scale(input__q input__scale)
  ```

  **C implementation:** [firpfb.proto.c:315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirpfb.proto.c&lang=en#line-315)

  Source: [liquid.h:4229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4229) · [LMX adapter: audio.lm2:13481](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13481) · [liquid.h:4290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4290) · [LMX adapter: audio.lm2:13481](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13481)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_73f87dad0686a222).

  <a id="reading-method-capi_73f87dad0686a222"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firpfb_cccf_write`](../../docs/core_catalog/bindings/audio.lm2#L13529)

  Write a block of samples into object's internal buffer

  **Call shape [`firpfb_cccf_write`](../../docs/core_catalog/bindings/audio.lm2#L13529):**

  ```lm2
  audio.dsp\liquid_dsp\firpfb_cccf_write(input__q input__x input__n)
  ```

  **C implementation:** [firpfb.proto.c:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirpfb.proto.c&lang=en#line-338)

  Source: [liquid.h:4250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4250) · [LMX adapter: audio.lm2:13519](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13519) · [liquid.h:4290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4290) · [LMX adapter: audio.lm2:13519](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13519)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_532e1d7216cd36dc).

  <a id="reading-method-capi_532e1d7216cd36dc"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firpfb_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L7607)

  Copy object including all internal objects and state

  **Call shape [`firpfb_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L7607):**

  ```lm2
  audio.dsp\liquid_dsp\firpfb_crcf_copy(input__q)
  ```

  **C implementation:** [firpfb.proto.c:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirpfb.proto.c&lang=en#line-262)

  Source: [liquid.h:4219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4219) · [LMX adapter: audio.lm2:7601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7601) · [liquid.h:4285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4285) · [LMX adapter: audio.lm2:7601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7601)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d7aef14c56452593).

  <a id="reading-method-capi_d7aef14c56452593"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firpfb_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L25204)

  Create firpfb object with _num_filters sub-filters each having exactly _h_len/_num_filters coefficients from an external array of coefficients multiple of _num_filters), _h_len >= _num_filters

  **Call shape [`firpfb_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L25204):**

  ```lm2
  audio.dsp\liquid_dsp\firpfb_crcf_create(input__num_filters input__h input__h_len)
  ```

  **C implementation:** [firpfb.proto.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirpfb.proto.c&lang=en#line-45)

  Source: [liquid.h:4150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4150) · [LMX adapter: audio.lm2:25193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25193) · [liquid.h:4285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4285) · [LMX adapter: audio.lm2:25193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25193)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_22bdeffd9b23e92e).

  <a id="reading-method-capi_22bdeffd9b23e92e"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firpfb_crcf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L31128)

  Create firpfb object using Kaiser-Bessel windowed sinc filter design method, using default values for cut-off frequency and stop-band attenuation. This is equivalent to: FIRPFB(_create_kaiser)(_M, _m, 0.5, 60.0) which creates a Nyquist filter at the appropriate cut-off frequency.

  **Call shape [`firpfb_crcf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L31128):**

  ```lm2
  audio.dsp\liquid_dsp\firpfb_crcf_create_default(input__num_filters input__m)
  ```

  **C implementation:** [firpfb.proto.c:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirpfb.proto.c&lang=en#line-95)

  Source: [liquid.h:4161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4161) · [LMX adapter: audio.lm2:31119](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31119) · [liquid.h:4285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4285) · [LMX adapter: audio.lm2:31119](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31119)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2cafc23b3c8668fa).

  <a id="reading-method-capi_2cafc23b3c8668fa"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firpfb_crcf_create_drnyquist`](../../docs/core_catalog/bindings/audio.lm2#L16216)

  Create from square-root derivative Nyquist prototype

  **Call shape [`firpfb_crcf_create_drnyquist`](../../docs/core_catalog/bindings/audio.lm2#L16216):**

  ```lm2
  audio.dsp\liquid_dsp\firpfb_crcf_create_drnyquist(input__type input__num_filters input__k input__m input__beta)
  ```

  **C implementation:** [firpfb.proto.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirpfb.proto.c&lang=en#line-179)

  Source: [liquid.h:4194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4194) · [LMX adapter: audio.lm2:16204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16204) · [liquid.h:4285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4285) · [LMX adapter: audio.lm2:16204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16204)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3028adf02712ea18).

  <a id="reading-method-capi_3028adf02712ea18"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firpfb_crcf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L25847)

  Create firpfb object using Kaiser-Bessel windowed sinc filter design method

  **Call shape [`firpfb_crcf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L25847):**

  ```lm2
  audio.dsp\liquid_dsp\firpfb_crcf_create_kaiser(input__num_filters input__m input__fc input__as)
  ```

  **C implementation:** [firpfb.proto.c:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirpfb.proto.c&lang=en#line-106)

  Source: [liquid.h:4171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4171) · [LMX adapter: audio.lm2:25837](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25837) · [liquid.h:4285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4285) · [LMX adapter: audio.lm2:25837](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25837)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e7dd8c45ae569d78).

  <a id="reading-method-capi_e7dd8c45ae569d78"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firpfb_crcf_create_rnyquist`](../../docs/core_catalog/bindings/audio.lm2#L16226)

  Create firpfb from square-root Nyquist prototype

  **Call shape [`firpfb_crcf_create_rnyquist`](../../docs/core_catalog/bindings/audio.lm2#L16226):**

  ```lm2
  audio.dsp\liquid_dsp\firpfb_crcf_create_rnyquist(input__type input__num_filters input__k input__m input__beta)
  ```

  **C implementation:** [firpfb.proto.c:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirpfb.proto.c&lang=en#line-142)

  Source: [liquid.h:4182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4182) · [LMX adapter: audio.lm2:16204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16204) · [liquid.h:4285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4285) · [LMX adapter: audio.lm2:16204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16204)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_576d9ab4ac2225fd).

  <a id="reading-method-capi_576d9ab4ac2225fd"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firpfb_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L7617)

  Destroy firpfb object, freeing all internal memory and destroying all internal objects

  **Call shape [`firpfb_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L7617):**

  ```lm2
  audio.dsp\liquid_dsp\firpfb_crcf_destroy(input__q)
  ```

  **C implementation:** [firpfb.proto.c:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirpfb.proto.c&lang=en#line-286)

  Source: [liquid.h:4222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4222) · [LMX adapter: audio.lm2:7611](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7611) · [liquid.h:4285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4285) · [LMX adapter: audio.lm2:7611](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7611)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1d111f51651ebda4).

  <a id="reading-method-capi_1d111f51651ebda4"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firpfb_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L13671)

  Execute vector dot product on the filter's internal buffer and coefficients using the coefficients from sub-filter at index _i

  **Call shape [`firpfb_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L13671):**

  ```lm2
  audio.dsp\liquid_dsp\firpfb_crcf_execute(input__q input__i input__y)
  ```

  **C implementation:** [firpfb.proto.c:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirpfb.proto.c&lang=en#line-349)

  Source: [liquid.h:4257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4257) · [LMX adapter: audio.lm2:13660](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13660) · [liquid.h:4285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4285) · [LMX adapter: audio.lm2:13660](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13660)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f68e634de2620bf0).

  <a id="reading-method-capi_f68e634de2620bf0"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firpfb_crcf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L13691)

  Execute the filter on a block of input samples, all using index _i. In-place operation is permitted (_x and _y may point to the same place in memory)

  **Call shape [`firpfb_crcf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L13691):**

  ```lm2
  audio.dsp\liquid_dsp\firpfb_crcf_execute_block(input__q input__i input__x input__n input__y)
  ```

  **C implementation:** [firpfb.proto.c:377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirpfb.proto.c&lang=en#line-377)

  Source: [liquid.h:4266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4266) · [LMX adapter: audio.lm2:13676](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13676) · [liquid.h:4285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4285) · [LMX adapter: audio.lm2:13676](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13676)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e5cc65f424871cbb).

  <a id="reading-method-capi_e5cc65f424871cbb"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firpfb_crcf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L13622)

  Get output scaling for filter

  **Call shape [`firpfb_crcf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L13622):**

  ```lm2
  audio.dsp\liquid_dsp\firpfb_crcf_get_scale(input__q input__scale)
  ```

  **C implementation:** [firpfb.proto.c:323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirpfb.proto.c&lang=en#line-323)

  Source: [liquid.h:4235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4235) · [LMX adapter: audio.lm2:13614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13614) · [liquid.h:4285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4285) · [LMX adapter: audio.lm2:13614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13614)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_53e398951b41991e).

  <a id="reading-method-capi_53e398951b41991e"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firpfb_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L7623)

  Print firpfb object's parameters to stdout

  **Call shape [`firpfb_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L7623):**

  ```lm2
  audio.dsp\liquid_dsp\firpfb_crcf_print(input__q)
  ```

  **C implementation:** [firpfb.proto.c:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirpfb.proto.c&lang=en#line-298)

  Source: [liquid.h:4226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4226) · [LMX adapter: audio.lm2:7611](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7611) · [liquid.h:4285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4285) · [LMX adapter: audio.lm2:7611](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7611)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_718ffa200b8a6a8e).

  <a id="reading-method-capi_718ffa200b8a6a8e"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firpfb_crcf_push`](../../docs/core_catalog/bindings/audio.lm2#L13609)

  Push sample into filter object's internal buffer

  **Call shape [`firpfb_crcf_push`](../../docs/core_catalog/bindings/audio.lm2#L13609):**

  ```lm2
  audio.dsp\liquid_dsp\firpfb_crcf_push(input__q input__x)
  ```

  **C implementation:** [firpfb.proto.c:331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirpfb.proto.c&lang=en#line-331)

  Source: [liquid.h:4244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4244) · [LMX adapter: audio.lm2:13601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13601) · [liquid.h:4285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4285) · [LMX adapter: audio.lm2:13601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13601)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_eddc8d3d888120f7).

  <a id="reading-method-capi_eddc8d3d888120f7"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firpfb_crcf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L13655)

  Re-create firpfb object of potentially a different length with different coefficients. If the length of the filter does not change, not memory reallocation is invoked. multiple of _num_filters), _h_len >= _num_filters

  **Call shape [`firpfb_crcf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L13655):**

  ```lm2
  audio.dsp\liquid_dsp\firpfb_crcf_recreate(input__q input__num_filters input__h input__h_len)
  ```

  **C implementation:** [firpfb.proto.c:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirpfb.proto.c&lang=en#line-234)

  Source: [liquid.h:4206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4206) · [LMX adapter: audio.lm2:13642](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13642) · [liquid.h:4285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4285) · [LMX adapter: audio.lm2:13642](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13642)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_46f9477ba7f6d0d9).

  <a id="reading-method-capi_46f9477ba7f6d0d9"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firpfb_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L7629)

  Reset firpfb object's internal buffer

  **Call shape [`firpfb_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L7629):**

  ```lm2
  audio.dsp\liquid_dsp\firpfb_crcf_reset(input__q)
  ```

  **C implementation:** [firpfb.proto.c:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirpfb.proto.c&lang=en#line-309)

  Source: [liquid.h:4241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4241) · [LMX adapter: audio.lm2:7611](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7611) · [liquid.h:4285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4285) · [LMX adapter: audio.lm2:7611](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7611)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c14cc3e9b18f86e9).

  <a id="reading-method-capi_c14cc3e9b18f86e9"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firpfb_crcf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L13596)

  Set output scaling for filter

  **Call shape [`firpfb_crcf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L13596):**

  ```lm2
  audio.dsp\liquid_dsp\firpfb_crcf_set_scale(input__q input__scale)
  ```

  **C implementation:** [firpfb.proto.c:315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirpfb.proto.c&lang=en#line-315)

  Source: [liquid.h:4229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4229) · [LMX adapter: audio.lm2:13588](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13588) · [liquid.h:4285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4285) · [LMX adapter: audio.lm2:13588](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13588)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_88c1a67a65678ce1).

  <a id="reading-method-capi_88c1a67a65678ce1"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firpfb_crcf_write`](../../docs/core_catalog/bindings/audio.lm2#L13637)

  Write a block of samples into object's internal buffer

  **Call shape [`firpfb_crcf_write`](../../docs/core_catalog/bindings/audio.lm2#L13637):**

  ```lm2
  audio.dsp\liquid_dsp\firpfb_crcf_write(input__q input__x input__n)
  ```

  **C implementation:** [firpfb.proto.c:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirpfb.proto.c&lang=en#line-338)

  Source: [liquid.h:4250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4250) · [LMX adapter: audio.lm2:13627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13627) · [liquid.h:4285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4285) · [LMX adapter: audio.lm2:13627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13627)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_29caad42bcf98604).

  <a id="reading-method-capi_29caad42bcf98604"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firpfb_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L7640)

  Copy object including all internal objects and state

  **Call shape [`firpfb_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L7640):**

  ```lm2
  audio.dsp\liquid_dsp\firpfb_rrrf_copy(input__q)
  ```

  **C implementation:** [firpfb.proto.c:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirpfb.proto.c&lang=en#line-262)

  Source: [liquid.h:4219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4219) · [LMX adapter: audio.lm2:7634](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7634) · [liquid.h:4280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4280) · [LMX adapter: audio.lm2:7634](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7634)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f4da3078c8f25cbc).

  <a id="reading-method-capi_f4da3078c8f25cbc"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firpfb_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L25219)

  Create firpfb object with _num_filters sub-filters each having exactly _h_len/_num_filters coefficients from an external array of coefficients multiple of _num_filters), _h_len >= _num_filters

  **Call shape [`firpfb_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L25219):**

  ```lm2
  audio.dsp\liquid_dsp\firpfb_rrrf_create(input__num_filters input__h input__h_len)
  ```

  **C implementation:** [firpfb.proto.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirpfb.proto.c&lang=en#line-45)

  Source: [liquid.h:4150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4150) · [LMX adapter: audio.lm2:25208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25208) · [liquid.h:4280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4280) · [LMX adapter: audio.lm2:25208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25208)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_df2f9e66c067926b).

  <a id="reading-method-capi_df2f9e66c067926b"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firpfb_rrrf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L31141)

  Create firpfb object using Kaiser-Bessel windowed sinc filter design method, using default values for cut-off frequency and stop-band attenuation. This is equivalent to: FIRPFB(_create_kaiser)(_M, _m, 0.5, 60.0) which creates a Nyquist filter at the appropriate cut-off frequency.

  **Call shape [`firpfb_rrrf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L31141):**

  ```lm2
  audio.dsp\liquid_dsp\firpfb_rrrf_create_default(input__num_filters input__m)
  ```

  **C implementation:** [firpfb.proto.c:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirpfb.proto.c&lang=en#line-95)

  Source: [liquid.h:4161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4161) · [LMX adapter: audio.lm2:31132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31132) · [liquid.h:4280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4280) · [LMX adapter: audio.lm2:31132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31132)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_7ebb5da4e690af2c).

  <a id="reading-method-capi_7ebb5da4e690af2c"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firpfb_rrrf_create_drnyquist`](../../docs/core_catalog/bindings/audio.lm2#L16242)

  Create from square-root derivative Nyquist prototype

  **Call shape [`firpfb_rrrf_create_drnyquist`](../../docs/core_catalog/bindings/audio.lm2#L16242):**

  ```lm2
  audio.dsp\liquid_dsp\firpfb_rrrf_create_drnyquist(input__type input__num_filters input__k input__m input__beta)
  ```

  **C implementation:** [firpfb.proto.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirpfb.proto.c&lang=en#line-179)

  Source: [liquid.h:4194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4194) · [LMX adapter: audio.lm2:16230](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16230) · [liquid.h:4280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4280) · [LMX adapter: audio.lm2:16230](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16230)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ae5772a97400c48a).

  <a id="reading-method-capi_ae5772a97400c48a"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firpfb_rrrf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L25861)

  Create firpfb object using Kaiser-Bessel windowed sinc filter design method

  **Call shape [`firpfb_rrrf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L25861):**

  ```lm2
  audio.dsp\liquid_dsp\firpfb_rrrf_create_kaiser(input__num_filters input__m input__fc input__as)
  ```

  **C implementation:** [firpfb.proto.c:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirpfb.proto.c&lang=en#line-106)

  Source: [liquid.h:4171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4171) · [LMX adapter: audio.lm2:25851](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25851) · [liquid.h:4280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4280) · [LMX adapter: audio.lm2:25851](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25851)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_87a9c9ee57ae69df).

  <a id="reading-method-capi_87a9c9ee57ae69df"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firpfb_rrrf_create_rnyquist`](../../docs/core_catalog/bindings/audio.lm2#L16252)

  Create firpfb from square-root Nyquist prototype

  **Call shape [`firpfb_rrrf_create_rnyquist`](../../docs/core_catalog/bindings/audio.lm2#L16252):**

  ```lm2
  audio.dsp\liquid_dsp\firpfb_rrrf_create_rnyquist(input__type input__num_filters input__k input__m input__beta)
  ```

  **C implementation:** [firpfb.proto.c:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirpfb.proto.c&lang=en#line-142)

  Source: [liquid.h:4182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4182) · [LMX adapter: audio.lm2:16230](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16230) · [liquid.h:4280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4280) · [LMX adapter: audio.lm2:16230](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16230)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_887e3029a08522b9).

  <a id="reading-method-capi_887e3029a08522b9"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firpfb_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L7650)

  Destroy firpfb object, freeing all internal memory and destroying all internal objects

  **Call shape [`firpfb_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L7650):**

  ```lm2
  audio.dsp\liquid_dsp\firpfb_rrrf_destroy(input__q)
  ```

  **C implementation:** [firpfb.proto.c:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirpfb.proto.c&lang=en#line-286)

  Source: [liquid.h:4222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4222) · [LMX adapter: audio.lm2:7644](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7644) · [liquid.h:4280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4280) · [LMX adapter: audio.lm2:7644](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7644)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6640c9b7716925c6).

  <a id="reading-method-capi_6640c9b7716925c6"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firpfb_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L13760)

  Execute vector dot product on the filter's internal buffer and coefficients using the coefficients from sub-filter at index _i

  **Call shape [`firpfb_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L13760):**

  ```lm2
  audio.dsp\liquid_dsp\firpfb_rrrf_execute(input__q input__i input__y)
  ```

  **C implementation:** [firpfb.proto.c:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirpfb.proto.c&lang=en#line-349)

  Source: [liquid.h:4257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4257) · [LMX adapter: audio.lm2:13749](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13749) · [liquid.h:4280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4280) · [LMX adapter: audio.lm2:13749](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13749)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_745b5f3bacce4c62).

  <a id="reading-method-capi_745b5f3bacce4c62"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firpfb_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L13798)

  Execute the filter on a block of input samples, all using index _i. In-place operation is permitted (_x and _y may point to the same place in memory)

  **Call shape [`firpfb_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L13798):**

  ```lm2
  audio.dsp\liquid_dsp\firpfb_rrrf_execute_block(input__q input__i input__x input__n input__y)
  ```

  **C implementation:** [firpfb.proto.c:377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirpfb.proto.c&lang=en#line-377)

  Source: [liquid.h:4266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4266) · [LMX adapter: audio.lm2:13783](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13783) · [liquid.h:4280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4280) · [LMX adapter: audio.lm2:13783](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13783)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2d089bc2cc62f95b).

  <a id="reading-method-capi_2d089bc2cc62f95b"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firpfb_rrrf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L13729)

  Get output scaling for filter

  **Call shape [`firpfb_rrrf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L13729):**

  ```lm2
  audio.dsp\liquid_dsp\firpfb_rrrf_get_scale(input__q input__scale)
  ```

  **C implementation:** [firpfb.proto.c:323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirpfb.proto.c&lang=en#line-323)

  Source: [liquid.h:4235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4235) · [LMX adapter: audio.lm2:13721](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13721) · [liquid.h:4280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4280) · [LMX adapter: audio.lm2:13721](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13721)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_852345377d1cab84).

  <a id="reading-method-capi_852345377d1cab84"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firpfb_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L7656)

  Print firpfb object's parameters to stdout

  **Call shape [`firpfb_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L7656):**

  ```lm2
  audio.dsp\liquid_dsp\firpfb_rrrf_print(input__q)
  ```

  **C implementation:** [firpfb.proto.c:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirpfb.proto.c&lang=en#line-298)

  Source: [liquid.h:4226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4226) · [LMX adapter: audio.lm2:7644](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7644) · [liquid.h:4280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4280) · [LMX adapter: audio.lm2:7644](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7644)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_85d0d641864da446).

  <a id="reading-method-capi_85d0d641864da446"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firpfb_rrrf_push`](../../docs/core_catalog/bindings/audio.lm2#L13716)

  Push sample into filter object's internal buffer

  **Call shape [`firpfb_rrrf_push`](../../docs/core_catalog/bindings/audio.lm2#L13716):**

  ```lm2
  audio.dsp\liquid_dsp\firpfb_rrrf_push(input__q input__x)
  ```

  **C implementation:** [firpfb.proto.c:331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirpfb.proto.c&lang=en#line-331)

  Source: [liquid.h:4244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4244) · [LMX adapter: audio.lm2:13708](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13708) · [liquid.h:4280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4280) · [LMX adapter: audio.lm2:13708](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13708)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_301c8d3cd0d36450).

  <a id="reading-method-capi_301c8d3cd0d36450"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firpfb_rrrf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L13778)

  Re-create firpfb object of potentially a different length with different coefficients. If the length of the filter does not change, not memory reallocation is invoked. multiple of _num_filters), _h_len >= _num_filters

  **Call shape [`firpfb_rrrf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L13778):**

  ```lm2
  audio.dsp\liquid_dsp\firpfb_rrrf_recreate(input__q input__num_filters input__h input__h_len)
  ```

  **C implementation:** [firpfb.proto.c:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirpfb.proto.c&lang=en#line-234)

  Source: [liquid.h:4206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4206) · [LMX adapter: audio.lm2:13765](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13765) · [liquid.h:4280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4280) · [LMX adapter: audio.lm2:13765](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13765)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6f566bddf06bb44f).

  <a id="reading-method-capi_6f566bddf06bb44f"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firpfb_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L7662)

  Reset firpfb object's internal buffer

  **Call shape [`firpfb_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L7662):**

  ```lm2
  audio.dsp\liquid_dsp\firpfb_rrrf_reset(input__q)
  ```

  **C implementation:** [firpfb.proto.c:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirpfb.proto.c&lang=en#line-309)

  Source: [liquid.h:4241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4241) · [LMX adapter: audio.lm2:7644](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7644) · [liquid.h:4280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4280) · [LMX adapter: audio.lm2:7644](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7644)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_75100551d0ef1780).

  <a id="reading-method-capi_75100551d0ef1780"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firpfb_rrrf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L13704)

  Set output scaling for filter

  **Call shape [`firpfb_rrrf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L13704):**

  ```lm2
  audio.dsp\liquid_dsp\firpfb_rrrf_set_scale(input__q input__scale)
  ```

  **C implementation:** [firpfb.proto.c:315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirpfb.proto.c&lang=en#line-315)

  Source: [liquid.h:4229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4229) · [LMX adapter: audio.lm2:13696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13696) · [liquid.h:4280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4280) · [LMX adapter: audio.lm2:13696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13696)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_79bc27dd013805d1).

  <a id="reading-method-capi_79bc27dd013805d1"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firpfb_rrrf_write`](../../docs/core_catalog/bindings/audio.lm2#L13744)

  Write a block of samples into object's internal buffer

  **Call shape [`firpfb_rrrf_write`](../../docs/core_catalog/bindings/audio.lm2#L13744):**

  ```lm2
  audio.dsp\liquid_dsp\firpfb_rrrf_write(input__q input__x input__n)
  ```

  **C implementation:** [firpfb.proto.c:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirpfb.proto.c&lang=en#line-338)

  Source: [liquid.h:4250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4250) · [LMX adapter: audio.lm2:13734](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13734) · [liquid.h:4280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4280) · [LMX adapter: audio.lm2:13734](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13734)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_822a6e42c212bc57).

  <a id="reading-method-capi_822a6e42c212bc57"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

<a id="family-dsp-firpfbch"></a>
### Channel analysis and synthesis

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_M`, `_m` | Channel count and filter-prototype semi-length. |
| `_x`, `_y` | Channel-analysis/synthesis buffers. `firpfbch` processes M-sample blocks; `firpfbch2` has M/2 samples on one side and M on the other. |
| `_h`, `_p` | `_p` is the coefficient count per channel; `_h` contains `_M × _p` prototype coefficients. |
| `_type`, `_ftype`, `_beta`, `_As` | Analysis/synthesis mode, prototype type, roll-off and attenuation in dB. |

- [`audio.dsp\firpfbch2_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L7673)

  Copy object recursively including all internal objects and state

  **Call shape [`firpfbch2_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L7673):**

  ```lm2
  audio.dsp\liquid_dsp\firpfbch2_crcf_copy(input__q)
  ```

  **C implementation:** [firpfbch2.proto.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Ffirpfbch2.proto.c&lang=en#line-179)

  Source: [liquid.h:9584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9584) · [LMX adapter: audio.lm2:7667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7667) · [liquid.h:9615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9615) · [LMX adapter: audio.lm2:7667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7667)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b6fa894d8b483d68).

  <a id="reading-method-capi_b6fa894d8b483d68"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firpfbch2_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L16088)

  Create firpfbch2 object with prototype filter from external coefficients

  **Call shape [`firpfbch2_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L16088):**

  ```lm2
  audio.dsp\liquid_dsp\firpfbch2_crcf_create(input__type input__M input__m input__h)
  ```

  **C implementation:** [firpfbch2.proto.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Ffirpfbch2.proto.c&lang=en#line-68)

  Source: [liquid.h:9563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9563) · [LMX adapter: audio.lm2:16077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16077) · [liquid.h:9615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9615) · [LMX adapter: audio.lm2:16077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16077)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_dda3496480d32a7a).

  <a id="reading-method-capi_dda3496480d32a7a"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firpfbch2_crcf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L15754)

  Create firpfbch2 object using Kaiser window prototype

  **Call shape [`firpfbch2_crcf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L15754):**

  ```lm2
  audio.dsp\liquid_dsp\firpfbch2_crcf_create_kaiser(input__type input__M input__m input__As)
  ```

  **C implementation:** [firpfbch2.proto.c:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Ffirpfbch2.proto.c&lang=en#line-132)

  Source: [liquid.h:9574](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9574) · [LMX adapter: audio.lm2:15743](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15743) · [liquid.h:9615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9615) · [LMX adapter: audio.lm2:15743](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15743)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d3b397b9b888e1f7).

  <a id="reading-method-capi_d3b397b9b888e1f7"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firpfbch2_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L7683)

  Destroy firpfbch2 object, freeing internal memory

  **Call shape [`firpfbch2_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L7683):**

  ```lm2
  audio.dsp\liquid_dsp\firpfbch2_crcf_destroy(input__q)
  ```

  **C implementation:** [firpfbch2.proto.c:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Ffirpfbch2.proto.c&lang=en#line-212)

  Source: [liquid.h:9587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9587) · [LMX adapter: audio.lm2:7677](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7677) · [liquid.h:9615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9615) · [LMX adapter: audio.lm2:7677](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7677)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_83a75b4ff76f403f).

  <a id="reading-method-capi_83a75b4ff76f403f"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firpfbch2_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L13812)

  Execute filterbank channelizer LIQUID_ANALYZER: input: M/2, output: M LIQUID_SYNTHESIZER: input: M, output: M/2

  **Call shape [`firpfbch2_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L13812):**

  ```lm2
  audio.dsp\liquid_dsp\firpfbch2_crcf_execute(input__q input__x input__y)
  ```

  **C implementation:** [firpfbch2.proto.c:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Ffirpfbch2.proto.c&lang=en#line-382)

  Source: [liquid.h:9605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9605) · [LMX adapter: audio.lm2:13803](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13803) · [liquid.h:9615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9615) · [LMX adapter: audio.lm2:13803](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13803)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_86de8c1f934bdb97).

  <a id="reading-method-capi_86de8c1f934bdb97"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firpfbch2_crcf_get_M`](../../docs/core_catalog/bindings/audio.lm2#L7711)

  Get number of channels, M

  **Call shape [`firpfbch2_crcf_get_M`](../../docs/core_catalog/bindings/audio.lm2#L7711):**

  ```lm2
  audio.dsp\liquid_dsp\firpfbch2_crcf_get_M(input__q)
  ```

  **C implementation:** [firpfbch2.proto.c:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Ffirpfbch2.proto.c&lang=en#line-271)

  Source: [liquid.h:9599](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9599) · [LMX adapter: audio.lm2:7705](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7705) · [liquid.h:9615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9615) · [LMX adapter: audio.lm2:7705](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7705)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5aa18c15ba00ddfd).

  <a id="reading-method-capi_5aa18c15ba00ddfd"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firpfbch2_crcf_get_m`](../../docs/core_catalog/bindings/audio.lm2#L7717)

  Get prototype filter semi-length, m

  **Call shape [`firpfbch2_crcf_get_m`](../../docs/core_catalog/bindings/audio.lm2#L7717):**

  ```lm2
  audio.dsp\liquid_dsp\firpfbch2_crcf_get_m(input__q)
  ```

  **C implementation:** [firpfbch2.proto.c:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Ffirpfbch2.proto.c&lang=en#line-277)

  Source: [liquid.h:9602](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9602) · [LMX adapter: audio.lm2:7705](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7705) · [liquid.h:9615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9615) · [LMX adapter: audio.lm2:7705](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7705)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3d2c4149566306d2).

  <a id="reading-method-capi_3d2c4149566306d2"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firpfbch2_crcf_get_type`](../../docs/core_catalog/bindings/audio.lm2#L7689)

  Get type, either LIQUID_ANALYZER or LIQUID_SYNTHESIZER

  **Call shape [`firpfbch2_crcf_get_type`](../../docs/core_catalog/bindings/audio.lm2#L7689):**

  ```lm2
  audio.dsp\liquid_dsp\firpfbch2_crcf_get_type(input__q)
  ```

  **C implementation:** [firpfbch2.proto.c:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Ffirpfbch2.proto.c&lang=en#line-265)

  Source: [liquid.h:9596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9596) · [LMX adapter: audio.lm2:7677](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7677) · [liquid.h:9615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9615) · [LMX adapter: audio.lm2:7677](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7677)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_919a5765ef357e4b).

  <a id="reading-method-capi_919a5765ef357e4b"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firpfbch2_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L7695)

  Print firpfbch2 object internals

  **Call shape [`firpfbch2_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L7695):**

  ```lm2
  audio.dsp\liquid_dsp\firpfbch2_crcf_print(input__q)
  ```

  **C implementation:** [firpfbch2.proto.c:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Ffirpfbch2.proto.c&lang=en#line-256)

  Source: [liquid.h:9593](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9593) · [LMX adapter: audio.lm2:7677](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7677) · [liquid.h:9615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9615) · [LMX adapter: audio.lm2:7677](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7677)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6f25e83d0e85efb6).

  <a id="reading-method-capi_6f25e83d0e85efb6"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firpfbch2_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L7701)

  Reset firpfbch2 object internals

  **Call shape [`firpfbch2_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L7701):**

  ```lm2
  audio.dsp\liquid_dsp\firpfbch2_crcf_reset(input__q)
  ```

  **C implementation:** [firpfbch2.proto.c:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Ffirpfbch2.proto.c&lang=en#line-240)

  Source: [liquid.h:9590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9590) · [LMX adapter: audio.lm2:7677](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7677) · [liquid.h:9615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9615) · [LMX adapter: audio.lm2:7677](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7677)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3304d2ce9163f17d).

  <a id="reading-method-capi_3304d2ce9163f17d"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firpfbch_cccf_analyzer_execute`](../../docs/core_catalog/bindings/audio.lm2#L13826)

  Execute filterbank as analyzer on block of samples

  **Call shape [`firpfbch_cccf_analyzer_execute`](../../docs/core_catalog/bindings/audio.lm2#L13826):**

  ```lm2
  audio.dsp\liquid_dsp\firpfbch_cccf_analyzer_execute(input__q input__x input__y)
  ```

  **C implementation:** [firpfbch.proto.c:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Ffirpfbch.proto.c&lang=en#line-313)

  Source: [liquid.h:9525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9525) · [LMX adapter: audio.lm2:13817](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13817) · [liquid.h:9539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9539) · [LMX adapter: audio.lm2:13817](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13817)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a033093e476fed81).

  <a id="reading-method-capi_a033093e476fed81"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firpfbch_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L16119)

  Create finite impulse response polyphase filter-bank channelizer object from external coefficients

  **Call shape [`firpfbch_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L16119):**

  ```lm2
  audio.dsp\liquid_dsp\firpfbch_cccf_create(input__type input__M input__p input__h)
  ```

  **C implementation:** [firpfbch.proto.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Ffirpfbch.proto.c&lang=en#line-69)

  Source: [liquid.h:9473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9473) · [LMX adapter: audio.lm2:16108](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16108) · [liquid.h:9539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9539) · [LMX adapter: audio.lm2:16108](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16108)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_7d78560a1c02c9bb).

  <a id="reading-method-capi_7d78560a1c02c9bb"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firpfbch_cccf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L15769)

  Create FIR polyphase filterbank channelizer object with prototype filter based on windowed Kaiser design

  **Call shape [`firpfbch_cccf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L15769):**

  ```lm2
  audio.dsp\liquid_dsp\firpfbch_cccf_create_kaiser(input__type input__M input__m input__As)
  ```

  **C implementation:** [firpfbch.proto.c:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Ffirpfbch.proto.c&lang=en#line-141)

  Source: [liquid.h:9484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9484) · [LMX adapter: audio.lm2:15758](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15758) · [liquid.h:9539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9539) · [LMX adapter: audio.lm2:15758](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15758)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b45d70ec22528dcc).

  <a id="reading-method-capi_b45d70ec22528dcc"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firpfbch_cccf_create_rnyquist`](../../docs/core_catalog/bindings/audio.lm2#L16020)

  Create FIR polyphase filterbank channelizer object with prototype root-Nyquist filter

  **Call shape [`firpfbch_cccf_create_rnyquist`](../../docs/core_catalog/bindings/audio.lm2#L16020):**

  ```lm2
  audio.dsp\liquid_dsp\firpfbch_cccf_create_rnyquist(input__type input__M input__m input__beta input__ftype)
  ```

  **C implementation:** [firpfbch.proto.c:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Ffirpfbch.proto.c&lang=en#line-183)

  Source: [liquid.h:9495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9495) · [LMX adapter: audio.lm2:16007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16007) · [liquid.h:9539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9539) · [LMX adapter: audio.lm2:16007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16007)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_de8dc143be16cc6f).

  <a id="reading-method-capi_de8dc143be16cc6f"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firpfbch_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L7728)

  Destroy firpfbch object

  **Call shape [`firpfbch_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L7728):**

  ```lm2
  audio.dsp\liquid_dsp\firpfbch_cccf_destroy(input__q)
  ```

  **C implementation:** [firpfbch.proto.c:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Ffirpfbch.proto.c&lang=en#line-225)

  Source: [liquid.h:9508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9508) · [LMX adapter: audio.lm2:7722](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7722) · [liquid.h:9539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9539) · [LMX adapter: audio.lm2:7722](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7722)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e993a4d58afa3d9c).

  <a id="reading-method-capi_e993a4d58afa3d9c"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firpfbch_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L7734)

  Print firpfbch internal parameters to stdout

  **Call shape [`firpfbch_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L7734):**

  ```lm2
  audio.dsp\liquid_dsp\firpfbch_cccf_print(input__q)
  ```

  **C implementation:** [firpfbch.proto.c:264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Ffirpfbch.proto.c&lang=en#line-264)

  Source: [liquid.h:9514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9514) · [LMX adapter: audio.lm2:7722](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7722) · [liquid.h:9539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9539) · [LMX adapter: audio.lm2:7722](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7722)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5737dda9e08ac93e).

  <a id="reading-method-capi_5737dda9e08ac93e"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firpfbch_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L7740)

  Clear/reset firpfbch internal state

  **Call shape [`firpfbch_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L7740):**

  ```lm2
  audio.dsp\liquid_dsp\firpfbch_cccf_reset(input__q)
  ```

  **C implementation:** [firpfbch.proto.c:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Ffirpfbch.proto.c&lang=en#line-251)

  Source: [liquid.h:9511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9511) · [LMX adapter: audio.lm2:7722](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7722) · [liquid.h:9539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9539) · [LMX adapter: audio.lm2:7722](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7722)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_821684fecf3cab3b).

  <a id="reading-method-capi_821684fecf3cab3b"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firpfbch_cccf_synthesizer_execute`](../../docs/core_catalog/bindings/audio.lm2#L13834)

  Execute filterbank as synthesizer on block of samples

  **Call shape [`firpfbch_cccf_synthesizer_execute`](../../docs/core_catalog/bindings/audio.lm2#L13834):**

  ```lm2
  audio.dsp\liquid_dsp\firpfbch_cccf_synthesizer_execute(input__q input__x input__y)
  ```

  <a id="worked-capi_c9859e51e3df01aa"></a>
  **LMX example · `firpfbch_cccf_synthesizer_execute`**

  Feed one complex symbol from each channel into the filter bank. Reserve one output sample per channel in `outputSamples`.

  ```lm2
  int:
      status := audio.dsp\liquid_dsp\firpfbch_cccf_synthesizer_execute(bank channelSymbols outputSamples)
      ready := status = 0
  ```

  A zero status means `outputSamples` holds the next block of samples for the combined signal.

  **C implementation:** [firpfbch.proto.c:280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Ffirpfbch.proto.c&lang=en#line-280)

  Source: [liquid.h:9517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9517) · [LMX adapter: audio.lm2:13817](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13817) · [liquid.h:9539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9539) · [LMX adapter: audio.lm2:13817](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13817)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c9859e51e3df01aa).

  <a id="reading-method-capi_c9859e51e3df01aa"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firpfbch_crcf_analyzer_execute`](../../docs/core_catalog/bindings/audio.lm2#L13848)

  Execute filterbank as analyzer on block of samples

  **Call shape [`firpfbch_crcf_analyzer_execute`](../../docs/core_catalog/bindings/audio.lm2#L13848):**

  ```lm2
  audio.dsp\liquid_dsp\firpfbch_crcf_analyzer_execute(input__q input__x input__y)
  ```

  **C implementation:** [firpfbch.proto.c:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Ffirpfbch.proto.c&lang=en#line-313)

  Source: [liquid.h:9525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9525) · [LMX adapter: audio.lm2:13839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13839) · [liquid.h:9534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9534) · [LMX adapter: audio.lm2:13839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13839)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3494704b45ec0aa6).

  <a id="reading-method-capi_3494704b45ec0aa6"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firpfbch_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L16103)

  Create finite impulse response polyphase filter-bank channelizer object from external coefficients

  **Call shape [`firpfbch_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L16103):**

  ```lm2
  audio.dsp\liquid_dsp\firpfbch_crcf_create(input__type input__M input__p input__h)
  ```

  **C implementation:** [firpfbch.proto.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Ffirpfbch.proto.c&lang=en#line-69)

  Source: [liquid.h:9473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9473) · [LMX adapter: audio.lm2:16092](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16092) · [liquid.h:9534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9534) · [LMX adapter: audio.lm2:16092](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16092)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c838dc848e42c8f0).

  <a id="reading-method-capi_c838dc848e42c8f0"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firpfbch_crcf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L15784)

  Create FIR polyphase filterbank channelizer object with prototype filter based on windowed Kaiser design

  **Call shape [`firpfbch_crcf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L15784):**

  ```lm2
  audio.dsp\liquid_dsp\firpfbch_crcf_create_kaiser(input__type input__M input__m input__As)
  ```

  **C implementation:** [firpfbch.proto.c:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Ffirpfbch.proto.c&lang=en#line-141)

  Source: [liquid.h:9484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9484) · [LMX adapter: audio.lm2:15773](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15773) · [liquid.h:9534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9534) · [LMX adapter: audio.lm2:15773](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15773)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_8d00a9492c657a5e).

  <a id="reading-method-capi_8d00a9492c657a5e"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firpfbch_crcf_create_rnyquist`](../../docs/core_catalog/bindings/audio.lm2#L16037)

  Create FIR polyphase filterbank channelizer object with prototype root-Nyquist filter

  **Call shape [`firpfbch_crcf_create_rnyquist`](../../docs/core_catalog/bindings/audio.lm2#L16037):**

  ```lm2
  audio.dsp\liquid_dsp\firpfbch_crcf_create_rnyquist(input__type input__M input__m input__beta input__ftype)
  ```

  **C implementation:** [firpfbch.proto.c:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Ffirpfbch.proto.c&lang=en#line-183)

  Source: [liquid.h:9495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9495) · [LMX adapter: audio.lm2:16024](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16024) · [liquid.h:9534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9534) · [LMX adapter: audio.lm2:16024](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16024)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1255322d560564b9).

  <a id="reading-method-capi_1255322d560564b9"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firpfbch_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L7751)

  Destroy firpfbch object

  **Call shape [`firpfbch_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L7751):**

  ```lm2
  audio.dsp\liquid_dsp\firpfbch_crcf_destroy(input__q)
  ```

  **C implementation:** [firpfbch.proto.c:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Ffirpfbch.proto.c&lang=en#line-225)

  Source: [liquid.h:9508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9508) · [LMX adapter: audio.lm2:7745](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7745) · [liquid.h:9534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9534) · [LMX adapter: audio.lm2:7745](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7745)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3418df1ccd5df5a5).

  <a id="reading-method-capi_3418df1ccd5df5a5"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firpfbch_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L7757)

  Print firpfbch internal parameters to stdout

  **Call shape [`firpfbch_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L7757):**

  ```lm2
  audio.dsp\liquid_dsp\firpfbch_crcf_print(input__q)
  ```

  **C implementation:** [firpfbch.proto.c:264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Ffirpfbch.proto.c&lang=en#line-264)

  Source: [liquid.h:9514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9514) · [LMX adapter: audio.lm2:7745](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7745) · [liquid.h:9534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9534) · [LMX adapter: audio.lm2:7745](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7745)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_cca54de91dd328ca).

  <a id="reading-method-capi_cca54de91dd328ca"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firpfbch_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L7763)

  Clear/reset firpfbch internal state

  **Call shape [`firpfbch_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L7763):**

  ```lm2
  audio.dsp\liquid_dsp\firpfbch_crcf_reset(input__q)
  ```

  **C implementation:** [firpfbch.proto.c:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Ffirpfbch.proto.c&lang=en#line-251)

  Source: [liquid.h:9511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9511) · [LMX adapter: audio.lm2:7745](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7745) · [liquid.h:9534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9534) · [LMX adapter: audio.lm2:7745](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7745)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_dcfea3bef9f0db94).

  <a id="reading-method-capi_dcfea3bef9f0db94"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firpfbch_crcf_synthesizer_execute`](../../docs/core_catalog/bindings/audio.lm2#L13856)

  Execute filterbank as synthesizer on block of samples

  **Call shape [`firpfbch_crcf_synthesizer_execute`](../../docs/core_catalog/bindings/audio.lm2#L13856):**

  ```lm2
  audio.dsp\liquid_dsp\firpfbch_crcf_synthesizer_execute(input__q input__x input__y)
  ```

  **C implementation:** [firpfbch.proto.c:280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Ffirpfbch.proto.c&lang=en#line-280)

  Source: [liquid.h:9517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9517) · [LMX adapter: audio.lm2:13839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13839) · [liquid.h:9534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9534) · [LMX adapter: audio.lm2:13839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13839)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5890fdaa517f0052).

  <a id="reading-method-capi_5890fdaa517f0052"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

<a id="family-dsp-firpfbchr"></a>
### Rational-rate channel filter bank

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_chans`, `_decim` | Channel count P and decimation factor M: each step processes M input and P output samples. |
| `_x`, `_y` | Input buffer of M samples and output buffer of P samples. |
| `_m`, `_h`, `_as` | Prototype semi-length, coefficients or required attenuation in dB. |

- [`audio.dsp\firpfbchr_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L26315)

  Create rational rate resampling channelizer (firpfbchr) object by specifying filter coefficients directly

  **Call shape [`firpfbchr_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L26315):**

  ```lm2
  audio.dsp\liquid_dsp\firpfbchr_crcf_create(input__chans input__decim input__m input__h)
  ```

  **C implementation:** [firpfbchr.proto.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Ffirpfbchr.proto.c&lang=en#line-62)

  Source: [liquid.h:9633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9633) · [LMX adapter: audio.lm2:26305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26305) · [liquid.h:9695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9695) · [LMX adapter: audio.lm2:26305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26305)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f9f40cfaaa51cdaa).

  <a id="reading-method-capi_f9f40cfaaa51cdaa"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firpfbchr_crcf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L26248)

  Create rational rate resampling channelizer (firpfbchr) object by specifying filter design parameters for Kaiser prototype

  **Call shape [`firpfbchr_crcf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L26248):**

  ```lm2
  audio.dsp\liquid_dsp\firpfbchr_crcf_create_kaiser(input__chans input__decim input__m input__as)
  ```

  **C implementation:** [firpfbchr.proto.c:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Ffirpfbchr.proto.c&lang=en#line-125)

  Source: [liquid.h:9644](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9644) · [LMX adapter: audio.lm2:26237](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26237) · [liquid.h:9695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9695) · [LMX adapter: audio.lm2:26237](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26237)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_71aa99c2dcca7581).

  <a id="reading-method-capi_71aa99c2dcca7581"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firpfbchr_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L7774)

  Destroy firpfbchr object, freeing internal memory

  **Call shape [`firpfbchr_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L7774):**

  ```lm2
  audio.dsp\liquid_dsp\firpfbchr_crcf_destroy(input__q)
  ```

  **C implementation:** [firpfbchr.proto.c:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Ffirpfbchr.proto.c&lang=en#line-173)

  Source: [liquid.h:9655](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9655) · [LMX adapter: audio.lm2:7768](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7768) · [liquid.h:9695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9695) · [LMX adapter: audio.lm2:7768](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7768)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5e6e951c4308b253).

  <a id="reading-method-capi_5e6e951c4308b253"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firpfbchr_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L13881)

  Execute filterbank channelizer, writing complex baseband samples for each channel into output array

  **Call shape [`firpfbchr_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L13881):**

  ```lm2
  audio.dsp\liquid_dsp\firpfbchr_crcf_execute(input__q input__y)
  ```

  **C implementation:** [firpfbchr.proto.c:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Ffirpfbchr.proto.c&lang=en#line-270)

  Source: [liquid.h:9687](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9687) · [LMX adapter: audio.lm2:13873](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13873) · [liquid.h:9695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9695) · [LMX adapter: audio.lm2:13873](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13873)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1b3417ab3583f196).

  <a id="reading-method-capi_1b3417ab3583f196"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firpfbchr_crcf_get_M`](../../docs/core_catalog/bindings/audio.lm2#L7795)

  **Call shape [`firpfbchr_crcf_get_M`](../../docs/core_catalog/bindings/audio.lm2#L7795):**

  ```lm2
  audio.dsp\liquid_dsp\firpfbchr_crcf_get_M(input__q)
  ```

  **C implementation:** [firpfbchr.proto.c:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Ffirpfbchr.proto.c&lang=en#line-220)

  Source: [liquid.h:9695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9695) · [LMX adapter: audio.lm2:7790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7790)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_506eff188a99df02).

  <a id="reading-method-capi_506eff188a99df02"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firpfbchr_crcf_get_P`](../../docs/core_catalog/bindings/audio.lm2#L7800)

  **Call shape [`firpfbchr_crcf_get_P`](../../docs/core_catalog/bindings/audio.lm2#L7800):**

  ```lm2
  audio.dsp\liquid_dsp\firpfbchr_crcf_get_P(input__q)
  ```

  **C implementation:** [firpfbchr.proto.c:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Ffirpfbchr.proto.c&lang=en#line-232)

  Source: [liquid.h:9695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9695) · [LMX adapter: audio.lm2:7790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7790)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_29f0841e33490f72).

  <a id="reading-method-capi_29f0841e33490f72"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firpfbchr_crcf_get_decim_rate`](../../docs/core_catalog/bindings/audio.lm2#L7806)

  Get decimation factor for channelizer

  **Call shape [`firpfbchr_crcf_get_decim_rate`](../../docs/core_catalog/bindings/audio.lm2#L7806):**

  ```lm2
  audio.dsp\liquid_dsp\firpfbchr_crcf_get_decim_rate(input__q)
  ```

  <a id="worked-capi_f43c1c88e2a410bc"></a>
  **LMX example · `firpfbchr_crcf_get_decim_rate`**

  Compare the result of `firpfbchr_crcf_get_decim_rate` with a threshold of 16, including the boundary.

  ```lm2
  measured :uint audio.dsp\liquid_dsp\firpfbchr_crcf_get_decim_rate(_q)
  atLeast16 :int (measured >= 16)
  ```

  The test is false for 15 and true for 16. The measured value remains available.

  **C implementation:** [firpfbchr.proto.c:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Ffirpfbchr.proto.c&lang=en#line-238)

  Source: [liquid.h:9675](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9675) · [LMX adapter: audio.lm2:7790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7790) · [liquid.h:9695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9695) · [LMX adapter: audio.lm2:7790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7790)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f43c1c88e2a410bc).

  <a id="reading-method-capi_f43c1c88e2a410bc"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firpfbchr_crcf_get_m`](../../docs/core_catalog/bindings/audio.lm2#L7812)

  get semi-length to channelizer filter prototype

  **Call shape [`firpfbchr_crcf_get_m`](../../docs/core_catalog/bindings/audio.lm2#L7812):**

  ```lm2
  audio.dsp\liquid_dsp\firpfbchr_crcf_get_m(input__q)
  ```

  **C implementation:** [firpfbchr.proto.c:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Ffirpfbchr.proto.c&lang=en#line-244)

  Source: [liquid.h:9678](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9678) · [LMX adapter: audio.lm2:7790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7790) · [liquid.h:9695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9695) · [LMX adapter: audio.lm2:7790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7790)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_eaaaad35b1e55b72).

  <a id="reading-method-capi_eaaaad35b1e55b72"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firpfbchr_crcf_get_num_channels`](../../docs/core_catalog/bindings/audio.lm2#L7818)

  Get number of output channels to channelizer

  **Call shape [`firpfbchr_crcf_get_num_channels`](../../docs/core_catalog/bindings/audio.lm2#L7818):**

  ```lm2
  audio.dsp\liquid_dsp\firpfbchr_crcf_get_num_channels(input__q)
  ```

  **C implementation:** [firpfbchr.proto.c:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Ffirpfbchr.proto.c&lang=en#line-226)

  Source: [liquid.h:9668](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9668) · [LMX adapter: audio.lm2:7790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7790) · [liquid.h:9695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9695) · [LMX adapter: audio.lm2:7790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7790)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c89a9276c3afaa62).

  <a id="reading-method-capi_c89a9276c3afaa62"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firpfbchr_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L7780)

  Print firpfbchr object internals to stdout

  **Call shape [`firpfbchr_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L7780):**

  ```lm2
  audio.dsp\liquid_dsp\firpfbchr_crcf_print(input__q)
  ```

  **C implementation:** [firpfbchr.proto.c:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Ffirpfbchr.proto.c&lang=en#line-212)

  Source: [liquid.h:9661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9661) · [LMX adapter: audio.lm2:7768](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7768) · [liquid.h:9695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9695) · [LMX adapter: audio.lm2:7768](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7768)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_92ec3259b7c0c77b).

  <a id="reading-method-capi_92ec3259b7c0c77b"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firpfbchr_crcf_push`](../../docs/core_catalog/bindings/audio.lm2#L13869)

  Push buffer of samples into filter bank

  **Call shape [`firpfbchr_crcf_push`](../../docs/core_catalog/bindings/audio.lm2#L13869):**

  ```lm2
  audio.dsp\liquid_dsp\firpfbchr_crcf_push(input__q input__x)
  ```

  **C implementation:** [firpfbchr.proto.c:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Ffirpfbchr.proto.c&lang=en#line-252)

  Source: [liquid.h:9681](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9681) · [LMX adapter: audio.lm2:13861](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13861) · [liquid.h:9695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9695) · [LMX adapter: audio.lm2:13861](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13861)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_8641921198684b19).

  <a id="reading-method-capi_8641921198684b19"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\firpfbchr_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L7786)

  Reset firpfbchr object internal state and buffers

  **Call shape [`firpfbchr_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L7786):**

  ```lm2
  audio.dsp\liquid_dsp\firpfbchr_crcf_reset(input__q)
  ```

  **C implementation:** [firpfbchr.proto.c:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Ffirpfbchr.proto.c&lang=en#line-198)

  Source: [liquid.h:9658](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9658) · [LMX adapter: audio.lm2:7768](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7768) · [liquid.h:9695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9695) · [LMX adapter: audio.lm2:7768](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7768)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_05b599698677029f).

  <a id="reading-method-capi_05b599698677029f"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

[All operator groups](../operators.en.md) · [Signal processing](audio-dsp.en.md)
