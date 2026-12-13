# Filters — 1

Filters — the liquid-dsp library.

[All operator groups](../operators.en.md) · [Signal processing](audio-dsp.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `audio\dsp`.

An FIR filter stores coefficients and input history. Prototype design prepares the coefficients; processing applies them to the stream. A filter bank contains phases or channels selected by the corresponding operation.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| liquid-dsp | [Help](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lm2) · [Example](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#example) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L4873) | Streaming filters, modulation, resampling and signal-processing primitives. |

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

- [`audio\dsp\bessel_azpkf`](../../docs/core_catalog/bindings/audio.lm2#L26876)

  **Call shape [`bessel_azpkf`](../../docs/core_catalog/bindings/audio.lm2#L26876):**

  ```lm2
  audio\dsp\liquid_dsp\bessel_azpkf(input__n input__z input__p input__k)
  ```

  **C implementation:** [bessel.c:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fbessel.c&lang=en#line-66)

  Source: [liquid.h:3025](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3025) · [LMX adapter: audio.lm2:26866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26866) · [bessel.c:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fbessel.c&lang=en#line-66)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e8591dda73442f93).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3025 (liquid_dsp: bessel_azpkf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3025) · [LMX adapter: audio.lm2:26866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26866)

- [`audio\dsp\bilinear_nd`](../../docs/core_catalog/bindings/audio.lm2#L22901)

  compute bilinear z-transform using polynomial expansion in numerator and denominator

  **Call shape [`bilinear_nd`](../../docs/core_catalog/bindings/audio.lm2#L22901):**

  ```lm2
  audio\dsp\liquid_dsp\bilinear_nd(input__b input__b_order input__a input__a_order input__m input__bd input__ad)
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

  Source: [liquid.h:3054](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3054) · [LMX adapter: audio.lm2:22884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22884) · [liquid.h:3074](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3074) · [LMX adapter: audio.lm2:22884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22884)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a1259b14442b0858).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3074 (liquid_dsp: bilinear_nd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3074) · [LMX adapter: audio.lm2:22884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22884)

- [`audio\dsp\bilinear_zpkf`](../../docs/core_catalog/bindings/audio.lm2#L22926)

  convert analog z/p/k form to discrete z/p/k form (bilinear z-transform)

  **Call shape [`bilinear_zpkf`](../../docs/core_catalog/bindings/audio.lm2#L22926):**

  ```lm2
  audio\dsp\liquid_dsp\bilinear_zpkf(input__za input__nza input__pa input__npa input__ka input__m input__zd input__pd input__kd)
  ```

  **C implementation:** [iirdes.c:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirdes.c&lang=en#line-228)

  Source: [liquid.h:3035](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3035) · [LMX adapter: audio.lm2:22906](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22906) · [liquid.h:3044](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3044) · [LMX adapter: audio.lm2:22906](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22906)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_554dcec41d329119).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3044 (liquid_dsp: bilinear_zpkf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3044) · [LMX adapter: audio.lm2:22906](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22906)

- [`audio\dsp\butter_azpkf`](../../docs/core_catalog/bindings/audio.lm2#L26890)

  compute analog zeros, poles, gain for specific filter types

  **Call shape [`butter_azpkf`](../../docs/core_catalog/bindings/audio.lm2#L26890):**

  ```lm2
  audio\dsp\liquid_dsp\butter_azpkf(input__n input__za input__pa input__ka)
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

  Source: [butter.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fbutter.c&lang=en#line-35) · [liquid.h:3004](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3004) · [LMX adapter: audio.lm2:26880](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26880)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4f9f84af1e6789c1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3005 (liquid_dsp: butter_azpkf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3005) · [LMX adapter: audio.lm2:26880](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26880)

- [`audio\dsp\cheby1_azpkf`](../../docs/core_catalog/bindings/audio.lm2#L26207)

  Compute analog zeros, poles, gain of low-pass Chebyshev Type I filter, grouping complex conjugates together. If the filter order is odd, the single real pole is at the end of the array. There are no zeros for the analog Chebyshev Type I filter. _za : output analog zeros [length: 0] _pa : output analog poles [length: _n] _ka : output analog gain

  **Call shape [`cheby1_azpkf`](../../docs/core_catalog/bindings/audio.lm2#L26207):**

  ```lm2
  audio\dsp\liquid_dsp\cheby1_azpkf(input__n input__ep input__z input__p input__k)
  ```

  **C implementation:** [cheby1.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fcheby1.c&lang=en#line-46)

  Source: [cheby1.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fcheby1.c&lang=en#line-36) · [liquid.h:3009](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3009) · [LMX adapter: audio.lm2:26192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26192)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a10b9b53f1706679).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3009 (liquid_dsp: cheby1_azpkf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3009) · [LMX adapter: audio.lm2:26192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26192)

- [`audio\dsp\cheby2_azpkf`](../../docs/core_catalog/bindings/audio.lm2#L26225)

  Compute analog zeros, poles, gain of low-pass Chebyshev Type II filter, grouping complex conjugates together. If the filter order is odd, the single real pole is at the end of the array. _ep : epsilon, related to stop-band ripple _za : output analog zeros [length: 2*floor(_n/2)] _pa : output analog poles [length: _n] _ka : output analog gain

  **Call shape [`cheby2_azpkf`](../../docs/core_catalog/bindings/audio.lm2#L26225):**

  ```lm2
  audio\dsp\liquid_dsp\cheby2_azpkf(input__n input__es input__z input__p input__k)
  ```

  **C implementation:** [cheby2.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fcheby2.c&lang=en#line-45)

  Source: [cheby2.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fcheby2.c&lang=en#line-36) · [liquid.h:3014](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3014) · [LMX adapter: audio.lm2:26211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26211)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6a944c468b94ea0a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3014 (liquid_dsp: cheby2_azpkf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3014) · [LMX adapter: audio.lm2:26211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26211)

- [`audio\dsp\ellip_azpkf`](../../docs/core_catalog/bindings/audio.lm2#L26121)

  **Call shape [`ellip_azpkf`](../../docs/core_catalog/bindings/audio.lm2#L26121):**

  ```lm2
  audio\dsp\liquid_dsp\ellip_azpkf(input__n input__ep input__es input__z input__p input__k)
  ```

  **C implementation:** [ellip.c:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fellip.c&lang=en#line-272)

  Source: [liquid.h:3019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3019) · [LMX adapter: audio.lm2:26109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26109)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_78c9e821953c357d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3019 (liquid_dsp: ellip_azpkf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3019) · [LMX adapter: audio.lm2:26109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26109)

- [`audio\dsp\estimate_req_filter_As`](../../docs/core_catalog/bindings/audio.lm2#L15589)

  estimate filter stop-band attenuation given

  **Call shape [`estimate_req_filter_As`](../../docs/core_catalog/bindings/audio.lm2#L15589):**

  ```lm2
  audio\dsp\liquid_dsp\estimate_req_filter_As(input__df input__n)
  ```

  **C implementation:** [firdes.c:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdes.c&lang=en#line-104)

  Source: [firdes.c:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdes.c&lang=en#line-101) · [liquid.h:2633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2633) · [LMX adapter: audio.lm2:15581](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15581)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_304773b099bbff06).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:2636 (liquid_dsp: estimate_req_filter_As)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2636) · [LMX adapter: audio.lm2:15581](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15581)

- [`audio\dsp\estimate_req_filter_df`](../../docs/core_catalog/bindings/audio.lm2#L15577)

  estimate filter transition bandwidth given

  **Call shape [`estimate_req_filter_df`](../../docs/core_catalog/bindings/audio.lm2#L15577):**

  ```lm2
  audio\dsp\liquid_dsp\estimate_req_filter_df(input__as input__n)
  ```

  **C implementation:** [firdes.c:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdes.c&lang=en#line-144)

  Source: [firdes.c:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdes.c&lang=en#line-141) · [liquid.h:2639](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2639) · [LMX adapter: audio.lm2:15569](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15569)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3817db546ee56c8a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:2642 (liquid_dsp: estimate_req_filter_df)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2642) · [LMX adapter: audio.lm2:15569](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15569)

- [`audio\dsp\estimate_req_filter_len`](../../docs/core_catalog/bindings/audio.lm2#L8856)

  estimate required filter length given

  **Call shape [`estimate_req_filter_len`](../../docs/core_catalog/bindings/audio.lm2#L8856):**

  ```lm2
  audio\dsp\liquid_dsp\estimate_req_filter_len(input__df input__as)
  ```

  <a id="worked-capi_eb9be579328cbcb8"></a>
  **LMX example · `estimate_req_filter_len`**

  Set a transition width of 0.1 and 60 dB of attenuation.

  ```lm2
  float: transition := 0.1, attenuation := 60.0
  uint: taps := audio\dsp\liquid_dsp\estimate_req_filter_len(transition attenuation)
  ```

  The estimated number of filter coefficients is stored in `taps`.

  <details>
  <summary>Details from the library documentation</summary>

  estimate required filter length given transition bandwidth and
  stop-band attenuation

  </details>

  **C implementation:** [firdes.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdes.c&lang=en#line-76)

  Source: [firdes.c:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdes.c&lang=en#line-72) · [liquid.h:2627](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2627) · [LMX adapter: audio.lm2:8849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8849)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_eb9be579328cbcb8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:2630 (liquid_dsp: estimate_req_filter_len)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2630) · [LMX adapter: audio.lm2:8849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8849)

- [`audio\dsp\fir_group_delay`](../../docs/core_catalog/bindings/audio.lm2#L20896)

  Compute group delay for an FIR filter

  **Call shape [`fir_group_delay`](../../docs/core_catalog/bindings/audio.lm2#L20896):**

  ```lm2
  audio\dsp\liquid_dsp\fir_group_delay(input__h input__n input__fc)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Compute group delay for a FIR filter

  </details>

  **C implementation:** [group_delay.c:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fgroup_delay.c&lang=en#line-34)

  Source: [group_delay.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fgroup_delay.c&lang=en#line-30) · [liquid.h:2858](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2858) · [LMX adapter: audio.lm2:20886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20886)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1b43c664e25119e7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:2862 (liquid_dsp: fir_group_delay)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2862) · [LMX adapter: audio.lm2:20886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20886)

- [`audio\dsp\firdespm_copy`](../../docs/core_catalog/bindings/audio.lm2#L7715)

  Copy object including all internal objects and state

  **Call shape [`firdespm_copy`](../../docs/core_catalog/bindings/audio.lm2#L7715):**

  ```lm2
  audio\dsp\liquid_dsp\firdespm_copy(input__q)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  copy object

  </details>

  **C implementation:** [firdespm.c:413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdespm.c&lang=en#line-413)

  Source: [firdespm.c:412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdespm.c&lang=en#line-412) · [liquid.h:2741](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2741) · [LMX adapter: audio.lm2:7709](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7709)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_bb4dbade6409eccb).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:2742 (liquid_dsp: firdespm_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2742) · [LMX adapter: audio.lm2:7709](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7709)

- [`audio\dsp\firdespm_create`](../../docs/core_catalog/bindings/audio.lm2#L27602)

  create firdespm object

  **Call shape [`firdespm_create`](../../docs/core_catalog/bindings/audio.lm2#L27602):**

  ```lm2
  audio\dsp\liquid_dsp\firdespm_create(input__h_len input__num_bands input__bands input__des input__weights input__wtype input__btype)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  create firdespm object

  </details>

  **C implementation:** [firdespm.c:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdespm.c&lang=en#line-221)

  Source: [firdespm.c:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdespm.c&lang=en#line-213) · [liquid.h:2711](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2711) · [LMX adapter: audio.lm2:27587](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27587)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_96c41cbdcc9f0b4d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:2719 (liquid_dsp: firdespm_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2719) · [LMX adapter: audio.lm2:27587](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27587)

- [`audio\dsp\firdespm_create_callback`](../../docs/core_catalog/bindings/audio.lm2#L27582)

  create firdespm object with user-defined callback

  **Call shape [`firdespm_create_callback`](../../docs/core_catalog/bindings/audio.lm2#L27582):**

  ```lm2
  audio\dsp\liquid_dsp\firdespm_create_callback(input__h_len input__num_bands input__bands input__btype input__callback input__userdata)
  ```

  **C implementation:** [firdespm.c:329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdespm.c&lang=en#line-329)

  Source: [firdespm.c:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdespm.c&lang=en#line-322) · [liquid.h:2727](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2727) · [LMX adapter: audio.lm2:27567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27567)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a3d0a2380c94daf5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:2734 (liquid_dsp: firdespm_create_callback)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2734) · [LMX adapter: audio.lm2:27567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27567)

- [`audio\dsp\firdespm_destroy`](../../docs/core_catalog/bindings/audio.lm2#L7725)

  destroy firdespm object

  **Call shape [`firdespm_destroy`](../../docs/core_catalog/bindings/audio.lm2#L7725):**

  ```lm2
  audio\dsp\liquid_dsp\firdespm_destroy(input__q)
  ```

  **C implementation:** [firdespm.c:445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdespm.c&lang=en#line-445)

  Source: [firdespm.c:444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdespm.c&lang=en#line-444) · [liquid.h:2744](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2744) · [LMX adapter: audio.lm2:7719](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7719)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_71229ecd289604ad).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:2745 (liquid_dsp: firdespm_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2745) · [LMX adapter: audio.lm2:7719](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7719)

- [`audio\dsp\firdespm_execute`](../../docs/core_catalog/bindings/audio.lm2#L13982)

  execute filter design, storing result in _h

  **Call shape [`firdespm_execute`](../../docs/core_catalog/bindings/audio.lm2#L13982):**

  ```lm2
  audio\dsp\liquid_dsp\firdespm_execute(input__q input__h)
  ```

  **C implementation:** [firdespm.c:501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdespm.c&lang=en#line-501)

  Source: [firdespm.c:500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdespm.c&lang=en#line-500) · [liquid.h:2750](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2750) · [LMX adapter: audio.lm2:13974](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13974)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_692dc3774c859e47).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:2751 (liquid_dsp: firdespm_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2751) · [LMX adapter: audio.lm2:13974](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13974)

- [`audio\dsp\firdespm_lowpass`](../../docs/core_catalog/bindings/audio.lm2#L26062)

  run filter design for basic low-pass filter

  **Call shape [`firdespm_lowpass`](../../docs/core_catalog/bindings/audio.lm2#L26062):**

  ```lm2
  audio\dsp\liquid_dsp\firdespm_lowpass(input__n input__fc input__as input__mu input__h)
  ```

  **C implementation:** [firdespm.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdespm.c&lang=en#line-168)

  Source: [firdespm.c:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdespm.c&lang=en#line-162) · [liquid.h:2686](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2686) · [LMX adapter: audio.lm2:26050](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26050)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_7e1cc6403337e06f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:2692 (liquid_dsp: firdespm_lowpass)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2692) · [LMX adapter: audio.lm2:26050](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26050)

- [`audio\dsp\firdespm_print`](../../docs/core_catalog/bindings/audio.lm2#L7731)

  print firdespm object internals

  **Call shape [`firdespm_print`](../../docs/core_catalog/bindings/audio.lm2#L7731):**

  ```lm2
  audio\dsp\liquid_dsp\firdespm_print(input__q)
  ```

  **C implementation:** [firdespm.c:475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdespm.c&lang=en#line-475)

  Source: [firdespm.c:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdespm.c&lang=en#line-474) · [liquid.h:2747](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2747) · [LMX adapter: audio.lm2:7719](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7719)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4d7c8b9860de0d24).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:2748 (liquid_dsp: firdespm_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2748) · [LMX adapter: audio.lm2:7719](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7719)

- [`audio\dsp\firdespm_run`](../../docs/core_catalog/bindings/audio.lm2#L27624)

  run filter design (full life cycle of object)

  **Call shape [`firdespm_run`](../../docs/core_catalog/bindings/audio.lm2#L27624):**

  ```lm2
  audio\dsp\liquid_dsp\firdespm_run(input__h_len input__num_bands input__bands input__des input__weights input__wtype input__btype input__h)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  run filter design (full life cycle of object)

  </details>

  **C implementation:** [firdespm.c:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdespm.c&lang=en#line-142)

  Source: [firdespm.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdespm.c&lang=en#line-133) · [liquid.h:2668](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2668) · [LMX adapter: audio.lm2:27607](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27607)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5bda7d239b80cf19).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:2677 (liquid_dsp: firdespm_run)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2677) · [LMX adapter: audio.lm2:27607](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27607)

- [`audio\dsp\iir_group_delay`](../../docs/core_catalog/bindings/audio.lm2#L21180)

  Compute group delay for an IIR filter

  **Call shape [`iir_group_delay`](../../docs/core_catalog/bindings/audio.lm2#L21180):**

  ```lm2
  audio\dsp\liquid_dsp\iir_group_delay(input__b input__nb input__a input__na input__fc)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Compute group delay for an IIR filter

  </details>

  **C implementation:** [group_delay.c:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fgroup_delay.c&lang=en#line-64)

  Source: [group_delay.c:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fgroup_delay.c&lang=en#line-58) · [liquid.h:2866](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2866) · [LMX adapter: audio.lm2:21166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21166)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_13ef2e1524925e2c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:2872 (liquid_dsp: iir_group_delay)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2872) · [LMX adapter: audio.lm2:21166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21166)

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

- [`audio\dsp\firdecim_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L7550)

  Copy object including all internal objects and state

  **Call shape [`firdecim_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L7550):**

  ```lm2
  audio\dsp\liquid_dsp\firdecim_cccf_copy(input__q)
  ```

  **C implementation:** [firdecim.proto.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdecim.proto.c&lang=en#line-152)

  Source: [liquid.h:4577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4577) · [LMX adapter: audio.lm2:7544](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7544) · [liquid.h:4641](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4641) · [LMX adapter: audio.lm2:7544](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7544)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_97192eb7da135086).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4641 (liquid_dsp: firdecim_cccf_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4641) · [LMX adapter: audio.lm2:7544](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7544)

- [`audio\dsp\firdecim_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L26905)

  Create decimator from external coefficients

  **Call shape [`firdecim_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L26905):**

  ```lm2
  audio\dsp\liquid_dsp\firdecim_cccf_create(input__M input__h input__h_len)
  ```

  **C implementation:** [firdecim.proto.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdecim.proto.c&lang=en#line-44)

  Source: [liquid.h:4548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4548) · [LMX adapter: audio.lm2:26895](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26895) · [liquid.h:4641](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4641) · [LMX adapter: audio.lm2:26895](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26895)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e9940a60898b3349).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4641 (liquid_dsp: firdecim_cccf_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4641) · [LMX adapter: audio.lm2:26895](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26895)

- [`audio\dsp\firdecim_cccf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L27045)

  Create decimator from filter prototype prototype (Kaiser-Bessel windowed-sinc function)

  **Call shape [`firdecim_cccf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L27045):**

  ```lm2
  audio\dsp\liquid_dsp\firdecim_cccf_create_kaiser(input__M input__m input__as)
  ```

  **C implementation:** [firdecim.proto.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdecim.proto.c&lang=en#line-85)

  Source: [liquid.h:4556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4556) · [LMX adapter: audio.lm2:27036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27036) · [liquid.h:4641](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4641) · [LMX adapter: audio.lm2:27036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27036)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9967a2d7665512dd).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4641 (liquid_dsp: firdecim_cccf_create_kaiser)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4641) · [LMX adapter: audio.lm2:27036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27036)

- [`audio\dsp\firdecim_cccf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L17268)

  Create decimator object from filter prototype

  **Call shape [`firdecim_cccf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L17268):**

  ```lm2
  audio\dsp\liquid_dsp\firdecim_cccf_create_prototype(input__type input__M input__m input__beta input__dt)
  ```

  **C implementation:** [firdecim.proto.c:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdecim.proto.c&lang=en#line-119)

  Source: [liquid.h:4565](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4565) · [LMX adapter: audio.lm2:17256](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17256) · [liquid.h:4641](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4641) · [LMX adapter: audio.lm2:17256](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17256)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_7dec186c7f75cbe4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4641 (liquid_dsp: firdecim_cccf_create_prototype)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4641) · [LMX adapter: audio.lm2:17256](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17256)

- [`audio\dsp\firdecim_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L7560)

  Destroy decimator object, freeing all internal memory

  **Call shape [`firdecim_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L7560):**

  ```lm2
  audio\dsp\liquid_dsp\firdecim_cccf_destroy(input__q)
  ```

  **C implementation:** [firdecim.proto.c:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdecim.proto.c&lang=en#line-173)

  Source: [liquid.h:4580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4580) · [LMX adapter: audio.lm2:7554](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7554) · [liquid.h:4641](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4641) · [LMX adapter: audio.lm2:7554](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7554)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b47ec788c0e4afe6).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4641 (liquid_dsp: firdecim_cccf_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4641) · [LMX adapter: audio.lm2:7554](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7554)

- [`audio\dsp\firdecim_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L13806)

  Execute decimator on _M input samples

  **Call shape [`firdecim_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L13806):**

  ```lm2
  audio\dsp\liquid_dsp\firdecim_cccf_execute(input__q input__x input__y)
  ```

  **C implementation:** [firdecim.proto.c:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdecim.proto.c&lang=en#line-251)

  Source: [liquid.h:4613](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4613) · [LMX adapter: audio.lm2:13797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13797) · [liquid.h:4641](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4641) · [LMX adapter: audio.lm2:13797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13797)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f3f911a9ef66fc55).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4641 (liquid_dsp: firdecim_cccf_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4641) · [LMX adapter: audio.lm2:13797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13797)

- [`audio\dsp\firdecim_cccf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L13823)

  Execute decimator on block of _n*_M input samples

  **Call shape [`firdecim_cccf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L13823):**

  ```lm2
  audio\dsp\liquid_dsp\firdecim_cccf_execute_block(input__q input__x input__n input__y)
  ```

  **C implementation:** [firdecim.proto.c:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdecim.proto.c&lang=en#line-279)

  Source: [liquid.h:4621](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4621) · [LMX adapter: audio.lm2:13811](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13811) · [liquid.h:4641](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4641) · [LMX adapter: audio.lm2:13811](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13811)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f860f3cddd4a5c0d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4641 (liquid_dsp: firdecim_cccf_execute_block)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4641) · [LMX adapter: audio.lm2:13811](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13811)

- [`audio\dsp\firdecim_cccf_freqresp`](../../docs/core_catalog/bindings/audio.lm2#L13766)

  Compute complex frequency response \(H\) of decimator on prototype filter coefficients at a specific frequency \(f_c\)

  **Call shape [`firdecim_cccf_freqresp`](../../docs/core_catalog/bindings/audio.lm2#L13766):**

  ```lm2
  audio\dsp\liquid_dsp\firdecim_cccf_freqresp(input__q input__fc input__H)
  ```

  **C implementation:** [firdecim.proto.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdecim.proto.c&lang=en#line-230)

  Source: [liquid.h:4604](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4604) · [LMX adapter: audio.lm2:13755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13755) · [liquid.h:4641](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4641) · [LMX adapter: audio.lm2:13755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13755)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9ecdc271cdf86742).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4641 (liquid_dsp: firdecim_cccf_freqresp)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4641) · [LMX adapter: audio.lm2:13755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13755)

- [`audio\dsp\firdecim_cccf_get_decim_rate`](../../docs/core_catalog/bindings/audio.lm2#L7582)

  Get decimation rate as an integer value

  **Call shape [`firdecim_cccf_get_decim_rate`](../../docs/core_catalog/bindings/audio.lm2#L7582):**

  ```lm2
  audio\dsp\liquid_dsp\firdecim_cccf_get_decim_rate(input__q)
  ```

  <a id="worked-capi_43a1f9bca8c567ee"></a>
  **LMX example · `firdecim_cccf_get_decim_rate`**

  Compare the result of `firdecim_cccf_get_decim_rate` with a threshold of 16, including the boundary.

  ```lm2
  uint: measured := audio\dsp\liquid_dsp\firdecim_cccf_get_decim_rate(_q)
  int: atLeast16 := measured >= 16
  ```

  The test is false for 15 and true for 16. The measured value remains available.

  **C implementation:** [firdecim.proto.c:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdecim.proto.c&lang=en#line-200)

  Source: [liquid.h:4589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4589) · [LMX adapter: audio.lm2:7576](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7576) · [liquid.h:4641](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4641) · [LMX adapter: audio.lm2:7576](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7576)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_43a1f9bca8c567ee).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4641 (liquid_dsp: firdecim_cccf_get_decim_rate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4641) · [LMX adapter: audio.lm2:7576](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7576)

- [`audio\dsp\firdecim_cccf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L13792)

  Get output scaling for decimator

  **Call shape [`firdecim_cccf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L13792):**

  ```lm2
  audio\dsp\liquid_dsp\firdecim_cccf_get_scale(input__q input__scale)
  ```

  **C implementation:** [firdecim.proto.c:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdecim.proto.c&lang=en#line-218)

  Source: [liquid.h:4598](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4598) · [LMX adapter: audio.lm2:13784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13784) · [liquid.h:4641](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4641) · [LMX adapter: audio.lm2:13784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13784)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_90d699eb4a2cfbc8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4641 (liquid_dsp: firdecim_cccf_get_scale)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4641) · [LMX adapter: audio.lm2:13784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13784)

- [`audio\dsp\firdecim_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L7566)

  Print decimator object properties to stdout

  **Call shape [`firdecim_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L7566):**

  ```lm2
  audio\dsp\liquid_dsp\firdecim_cccf_print(input__q)
  ```

  **C implementation:** [firdecim.proto.c:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdecim.proto.c&lang=en#line-183)

  Source: [liquid.h:4583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4583) · [LMX adapter: audio.lm2:7554](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7554) · [liquid.h:4641](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4641) · [LMX adapter: audio.lm2:7554](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7554)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4ca4a5e038cc8085).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4641 (liquid_dsp: firdecim_cccf_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4641) · [LMX adapter: audio.lm2:7554](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7554)

- [`audio\dsp\firdecim_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L7572)

  Reset decimator object internal state

  **Call shape [`firdecim_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L7572):**

  ```lm2
  audio\dsp\liquid_dsp\firdecim_cccf_reset(input__q)
  ```

  **C implementation:** [firdecim.proto.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdecim.proto.c&lang=en#line-194)

  Source: [liquid.h:4586](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4586) · [LMX adapter: audio.lm2:7554](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7554) · [liquid.h:4641](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4641) · [LMX adapter: audio.lm2:7554](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7554)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4461b9b06b8173b5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4641 (liquid_dsp: firdecim_cccf_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4641) · [LMX adapter: audio.lm2:7554](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7554)

- [`audio\dsp\firdecim_cccf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L13779)

  Set output scaling for decimator

  **Call shape [`firdecim_cccf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L13779):**

  ```lm2
  audio\dsp\liquid_dsp\firdecim_cccf_set_scale(input__q input__scale)
  ```

  **C implementation:** [firdecim.proto.c:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdecim.proto.c&lang=en#line-208)

  Source: [liquid.h:4592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4592) · [LMX adapter: audio.lm2:13771](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13771) · [liquid.h:4641](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4641) · [LMX adapter: audio.lm2:13771](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13771)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3d5afbe28d01f304).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4641 (liquid_dsp: firdecim_cccf_set_scale)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4641) · [LMX adapter: audio.lm2:13771](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13771)

- [`audio\dsp\firdecim_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L7605)

  Copy object including all internal objects and state

  **Call shape [`firdecim_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L7605):**

  ```lm2
  audio\dsp\liquid_dsp\firdecim_crcf_copy(input__q)
  ```

  **C implementation:** [firdecim.proto.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdecim.proto.c&lang=en#line-152)

  Source: [liquid.h:4577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4577) · [LMX adapter: audio.lm2:7599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7599) · [liquid.h:4636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4636) · [LMX adapter: audio.lm2:7599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7599)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e846c940f557f308).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4636 (liquid_dsp: firdecim_crcf_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4636) · [LMX adapter: audio.lm2:7599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7599)

- [`audio\dsp\firdecim_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L26610)

  Create decimator from external coefficients

  **Call shape [`firdecim_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L26610):**

  ```lm2
  audio\dsp\liquid_dsp\firdecim_crcf_create(input__M input__h input__h_len)
  ```

  **C implementation:** [firdecim.proto.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdecim.proto.c&lang=en#line-44)

  Source: [liquid.h:4548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4548) · [LMX adapter: audio.lm2:26600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26600) · [liquid.h:4636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4636) · [LMX adapter: audio.lm2:26600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26600)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4177991bc4a8fdff).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4636 (liquid_dsp: firdecim_crcf_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4636) · [LMX adapter: audio.lm2:26600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26600)

- [`audio\dsp\firdecim_crcf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L27058)

  Create decimator from filter prototype prototype (Kaiser-Bessel windowed-sinc function)

  **Call shape [`firdecim_crcf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L27058):**

  ```lm2
  audio\dsp\liquid_dsp\firdecim_crcf_create_kaiser(input__M input__m input__as)
  ```

  **C implementation:** [firdecim.proto.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdecim.proto.c&lang=en#line-85)

  Source: [liquid.h:4556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4556) · [LMX adapter: audio.lm2:27049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27049) · [liquid.h:4636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4636) · [LMX adapter: audio.lm2:27049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27049)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ce2be486104e0cd8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4636 (liquid_dsp: firdecim_crcf_create_kaiser)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4636) · [LMX adapter: audio.lm2:27049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27049)

- [`audio\dsp\firdecim_crcf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L17284)

  Create decimator object from filter prototype

  **Call shape [`firdecim_crcf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L17284):**

  ```lm2
  audio\dsp\liquid_dsp\firdecim_crcf_create_prototype(input__type input__M input__m input__beta input__dt)
  ```

  **C implementation:** [firdecim.proto.c:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdecim.proto.c&lang=en#line-119)

  Source: [liquid.h:4565](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4565) · [LMX adapter: audio.lm2:17272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17272) · [liquid.h:4636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4636) · [LMX adapter: audio.lm2:17272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17272)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3e24172ee38357cb).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4636 (liquid_dsp: firdecim_crcf_create_prototype)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4636) · [LMX adapter: audio.lm2:17272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17272)

- [`audio\dsp\firdecim_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L7615)

  Destroy decimator object, freeing all internal memory

  **Call shape [`firdecim_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L7615):**

  ```lm2
  audio\dsp\liquid_dsp\firdecim_crcf_destroy(input__q)
  ```

  **C implementation:** [firdecim.proto.c:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdecim.proto.c&lang=en#line-173)

  Source: [liquid.h:4580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4580) · [LMX adapter: audio.lm2:7609](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7609) · [liquid.h:4636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4636) · [LMX adapter: audio.lm2:7609](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7609)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_efd82ef042988b72).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4636 (liquid_dsp: firdecim_crcf_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4636) · [LMX adapter: audio.lm2:7609](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7609)

- [`audio\dsp\firdecim_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L13879)

  Execute decimator on _M input samples

  **Call shape [`firdecim_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L13879):**

  ```lm2
  audio\dsp\liquid_dsp\firdecim_crcf_execute(input__q input__x input__y)
  ```

  **C implementation:** [firdecim.proto.c:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdecim.proto.c&lang=en#line-251)

  Source: [liquid.h:4613](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4613) · [LMX adapter: audio.lm2:13870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13870) · [liquid.h:4636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4636) · [LMX adapter: audio.lm2:13870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13870)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_8214ec16e602449d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4636 (liquid_dsp: firdecim_crcf_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4636) · [LMX adapter: audio.lm2:13870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13870)

- [`audio\dsp\firdecim_crcf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L13896)

  Execute decimator on block of _n*_M input samples

  **Call shape [`firdecim_crcf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L13896):**

  ```lm2
  audio\dsp\liquid_dsp\firdecim_crcf_execute_block(input__q input__x input__n input__y)
  ```

  **C implementation:** [firdecim.proto.c:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdecim.proto.c&lang=en#line-279)

  Source: [liquid.h:4621](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4621) · [LMX adapter: audio.lm2:13884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13884) · [liquid.h:4636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4636) · [LMX adapter: audio.lm2:13884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13884)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_14bb40872ad0141e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4636 (liquid_dsp: firdecim_crcf_execute_block)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4636) · [LMX adapter: audio.lm2:13884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13884)

- [`audio\dsp\firdecim_crcf_freqresp`](../../docs/core_catalog/bindings/audio.lm2#L13852)

  Compute complex frequency response \(H\) of decimator on prototype filter coefficients at a specific frequency \(f_c\)

  **Call shape [`firdecim_crcf_freqresp`](../../docs/core_catalog/bindings/audio.lm2#L13852):**

  ```lm2
  audio\dsp\liquid_dsp\firdecim_crcf_freqresp(input__q input__fc input__H)
  ```

  **C implementation:** [firdecim.proto.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdecim.proto.c&lang=en#line-230)

  Source: [liquid.h:4604](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4604) · [LMX adapter: audio.lm2:13841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13841) · [liquid.h:4636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4636) · [LMX adapter: audio.lm2:13841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13841)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9286f98adf6f5ab1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4636 (liquid_dsp: firdecim_crcf_freqresp)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4636) · [LMX adapter: audio.lm2:13841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13841)

- [`audio\dsp\firdecim_crcf_get_decim_rate`](../../docs/core_catalog/bindings/audio.lm2#L7637)

  Get decimation rate as an integer value

  **Call shape [`firdecim_crcf_get_decim_rate`](../../docs/core_catalog/bindings/audio.lm2#L7637):**

  ```lm2
  audio\dsp\liquid_dsp\firdecim_crcf_get_decim_rate(input__q)
  ```

  **C implementation:** [firdecim.proto.c:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdecim.proto.c&lang=en#line-200)

  Source: [liquid.h:4589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4589) · [LMX adapter: audio.lm2:7631](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7631) · [liquid.h:4636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4636) · [LMX adapter: audio.lm2:7631](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7631)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_37d42b1b06fd4018).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4636 (liquid_dsp: firdecim_crcf_get_decim_rate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4636) · [LMX adapter: audio.lm2:7631](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7631)

- [`audio\dsp\firdecim_crcf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L13865)

  Get output scaling for decimator

  **Call shape [`firdecim_crcf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L13865):**

  ```lm2
  audio\dsp\liquid_dsp\firdecim_crcf_get_scale(input__q input__scale)
  ```

  **C implementation:** [firdecim.proto.c:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdecim.proto.c&lang=en#line-218)

  Source: [liquid.h:4598](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4598) · [LMX adapter: audio.lm2:13857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13857) · [liquid.h:4636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4636) · [LMX adapter: audio.lm2:13857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13857)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2d671f2fbae486f5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4636 (liquid_dsp: firdecim_crcf_get_scale)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4636) · [LMX adapter: audio.lm2:13857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13857)

- [`audio\dsp\firdecim_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L7621)

  Print decimator object properties to stdout

  **Call shape [`firdecim_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L7621):**

  ```lm2
  audio\dsp\liquid_dsp\firdecim_crcf_print(input__q)
  ```

  **C implementation:** [firdecim.proto.c:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdecim.proto.c&lang=en#line-183)

  Source: [liquid.h:4583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4583) · [LMX adapter: audio.lm2:7609](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7609) · [liquid.h:4636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4636) · [LMX adapter: audio.lm2:7609](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7609)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_10474ddbf702bace).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4636 (liquid_dsp: firdecim_crcf_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4636) · [LMX adapter: audio.lm2:7609](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7609)

- [`audio\dsp\firdecim_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L7627)

  Reset decimator object internal state

  **Call shape [`firdecim_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L7627):**

  ```lm2
  audio\dsp\liquid_dsp\firdecim_crcf_reset(input__q)
  ```

  **C implementation:** [firdecim.proto.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdecim.proto.c&lang=en#line-194)

  Source: [liquid.h:4586](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4586) · [LMX adapter: audio.lm2:7609](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7609) · [liquid.h:4636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4636) · [LMX adapter: audio.lm2:7609](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7609)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_713568c67c7ea037).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4636 (liquid_dsp: firdecim_crcf_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4636) · [LMX adapter: audio.lm2:7609](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7609)

- [`audio\dsp\firdecim_crcf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L13836)

  Set output scaling for decimator

  **Call shape [`firdecim_crcf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L13836):**

  ```lm2
  audio\dsp\liquid_dsp\firdecim_crcf_set_scale(input__q input__scale)
  ```

  **C implementation:** [firdecim.proto.c:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdecim.proto.c&lang=en#line-208)

  Source: [liquid.h:4592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4592) · [LMX adapter: audio.lm2:13828](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13828) · [liquid.h:4636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4636) · [LMX adapter: audio.lm2:13828](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13828)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a18a25c3b8748102).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4636 (liquid_dsp: firdecim_crcf_set_scale)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4636) · [LMX adapter: audio.lm2:13828](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13828)

- [`audio\dsp\firdecim_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L7660)

  Copy object including all internal objects and state

  **Call shape [`firdecim_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L7660):**

  ```lm2
  audio\dsp\liquid_dsp\firdecim_rrrf_copy(input__q)
  ```

  **C implementation:** [firdecim.proto.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdecim.proto.c&lang=en#line-152)

  Source: [liquid.h:4577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4577) · [LMX adapter: audio.lm2:7654](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7654) · [liquid.h:4631](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4631) · [LMX adapter: audio.lm2:7654](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7654)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_297dfe1aafb08a68).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4631 (liquid_dsp: firdecim_rrrf_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4631) · [LMX adapter: audio.lm2:7654](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7654)

- [`audio\dsp\firdecim_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L26624)

  Create decimator from external coefficients

  **Call shape [`firdecim_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L26624):**

  ```lm2
  audio\dsp\liquid_dsp\firdecim_rrrf_create(input__M input__h input__h_len)
  ```

  **C implementation:** [firdecim.proto.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdecim.proto.c&lang=en#line-44)

  Source: [liquid.h:4548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4548) · [LMX adapter: audio.lm2:26614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26614) · [liquid.h:4631](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4631) · [LMX adapter: audio.lm2:26614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26614)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a0b1d25d5b93c918).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4631 (liquid_dsp: firdecim_rrrf_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4631) · [LMX adapter: audio.lm2:26614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26614)

- [`audio\dsp\firdecim_rrrf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L27071)

  Create decimator from filter prototype prototype (Kaiser-Bessel windowed-sinc function)

  **Call shape [`firdecim_rrrf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L27071):**

  ```lm2
  audio\dsp\liquid_dsp\firdecim_rrrf_create_kaiser(input__M input__m input__as)
  ```

  **C implementation:** [firdecim.proto.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdecim.proto.c&lang=en#line-85)

  Source: [liquid.h:4556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4556) · [LMX adapter: audio.lm2:27062](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27062) · [liquid.h:4631](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4631) · [LMX adapter: audio.lm2:27062](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27062)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2b75c04380456813).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4631 (liquid_dsp: firdecim_rrrf_create_kaiser)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4631) · [LMX adapter: audio.lm2:27062](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27062)

- [`audio\dsp\firdecim_rrrf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L17300)

  Create decimator object from filter prototype

  **Call shape [`firdecim_rrrf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L17300):**

  ```lm2
  audio\dsp\liquid_dsp\firdecim_rrrf_create_prototype(input__type input__M input__m input__beta input__dt)
  ```

  **C implementation:** [firdecim.proto.c:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdecim.proto.c&lang=en#line-119)

  Source: [liquid.h:4565](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4565) · [LMX adapter: audio.lm2:17288](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17288) · [liquid.h:4631](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4631) · [LMX adapter: audio.lm2:17288](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17288)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2772fb9056953d82).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4631 (liquid_dsp: firdecim_rrrf_create_prototype)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4631) · [LMX adapter: audio.lm2:17288](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17288)

- [`audio\dsp\firdecim_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L7670)

  Destroy decimator object, freeing all internal memory

  **Call shape [`firdecim_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L7670):**

  ```lm2
  audio\dsp\liquid_dsp\firdecim_rrrf_destroy(input__q)
  ```

  **C implementation:** [firdecim.proto.c:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdecim.proto.c&lang=en#line-173)

  Source: [liquid.h:4580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4580) · [LMX adapter: audio.lm2:7664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7664) · [liquid.h:4631](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4631) · [LMX adapter: audio.lm2:7664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7664)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_34bc7991a1537c45).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4631 (liquid_dsp: firdecim_rrrf_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4631) · [LMX adapter: audio.lm2:7664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7664)

- [`audio\dsp\firdecim_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L13952)

  Execute decimator on _M input samples

  **Call shape [`firdecim_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L13952):**

  ```lm2
  audio\dsp\liquid_dsp\firdecim_rrrf_execute(input__q input__x input__y)
  ```

  **C implementation:** [firdecim.proto.c:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdecim.proto.c&lang=en#line-251)

  Source: [liquid.h:4613](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4613) · [LMX adapter: audio.lm2:13943](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13943) · [liquid.h:4631](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4631) · [LMX adapter: audio.lm2:13943](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13943)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f2f31dbcaece6ff6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4631 (liquid_dsp: firdecim_rrrf_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4631) · [LMX adapter: audio.lm2:13943](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13943)

- [`audio\dsp\firdecim_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L13969)

  Execute decimator on block of _n*_M input samples

  **Call shape [`firdecim_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L13969):**

  ```lm2
  audio\dsp\liquid_dsp\firdecim_rrrf_execute_block(input__q input__x input__n input__y)
  ```

  **C implementation:** [firdecim.proto.c:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdecim.proto.c&lang=en#line-279)

  Source: [liquid.h:4621](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4621) · [LMX adapter: audio.lm2:13957](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13957) · [liquid.h:4631](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4631) · [LMX adapter: audio.lm2:13957](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13957)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ef92ff90a27310c8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4631 (liquid_dsp: firdecim_rrrf_execute_block)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4631) · [LMX adapter: audio.lm2:13957](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13957)

- [`audio\dsp\firdecim_rrrf_freqresp`](../../docs/core_catalog/bindings/audio.lm2#L13925)

  Compute complex frequency response \(H\) of decimator on prototype filter coefficients at a specific frequency \(f_c\)

  **Call shape [`firdecim_rrrf_freqresp`](../../docs/core_catalog/bindings/audio.lm2#L13925):**

  ```lm2
  audio\dsp\liquid_dsp\firdecim_rrrf_freqresp(input__q input__fc input__H)
  ```

  **C implementation:** [firdecim.proto.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdecim.proto.c&lang=en#line-230)

  Source: [liquid.h:4604](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4604) · [LMX adapter: audio.lm2:13914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13914) · [liquid.h:4631](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4631) · [LMX adapter: audio.lm2:13914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13914)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_76e066e51c2d43d1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4631 (liquid_dsp: firdecim_rrrf_freqresp)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4631) · [LMX adapter: audio.lm2:13914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13914)

- [`audio\dsp\firdecim_rrrf_get_decim_rate`](../../docs/core_catalog/bindings/audio.lm2#L7692)

  Get decimation rate as an integer value

  **Call shape [`firdecim_rrrf_get_decim_rate`](../../docs/core_catalog/bindings/audio.lm2#L7692):**

  ```lm2
  audio\dsp\liquid_dsp\firdecim_rrrf_get_decim_rate(input__q)
  ```

  **C implementation:** [firdecim.proto.c:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdecim.proto.c&lang=en#line-200)

  Source: [liquid.h:4589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4589) · [LMX adapter: audio.lm2:7686](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7686) · [liquid.h:4631](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4631) · [LMX adapter: audio.lm2:7686](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7686)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d25f849dc60c77fd).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4631 (liquid_dsp: firdecim_rrrf_get_decim_rate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4631) · [LMX adapter: audio.lm2:7686](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7686)

- [`audio\dsp\firdecim_rrrf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L13938)

  Get output scaling for decimator

  **Call shape [`firdecim_rrrf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L13938):**

  ```lm2
  audio\dsp\liquid_dsp\firdecim_rrrf_get_scale(input__q input__scale)
  ```

  **C implementation:** [firdecim.proto.c:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdecim.proto.c&lang=en#line-218)

  Source: [liquid.h:4598](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4598) · [LMX adapter: audio.lm2:13930](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13930) · [liquid.h:4631](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4631) · [LMX adapter: audio.lm2:13930](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13930)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0af6cd4de998e774).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4631 (liquid_dsp: firdecim_rrrf_get_scale)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4631) · [LMX adapter: audio.lm2:13930](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13930)

- [`audio\dsp\firdecim_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L7676)

  Print decimator object properties to stdout

  **Call shape [`firdecim_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L7676):**

  ```lm2
  audio\dsp\liquid_dsp\firdecim_rrrf_print(input__q)
  ```

  **C implementation:** [firdecim.proto.c:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdecim.proto.c&lang=en#line-183)

  Source: [liquid.h:4583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4583) · [LMX adapter: audio.lm2:7664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7664) · [liquid.h:4631](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4631) · [LMX adapter: audio.lm2:7664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7664)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_74e0a2222639851c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4631 (liquid_dsp: firdecim_rrrf_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4631) · [LMX adapter: audio.lm2:7664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7664)

- [`audio\dsp\firdecim_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L7682)

  Reset decimator object internal state

  **Call shape [`firdecim_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L7682):**

  ```lm2
  audio\dsp\liquid_dsp\firdecim_rrrf_reset(input__q)
  ```

  **C implementation:** [firdecim.proto.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdecim.proto.c&lang=en#line-194)

  Source: [liquid.h:4586](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4586) · [LMX adapter: audio.lm2:7664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7664) · [liquid.h:4631](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4631) · [LMX adapter: audio.lm2:7664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7664)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_22f24c5d27cda00c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4631 (liquid_dsp: firdecim_rrrf_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4631) · [LMX adapter: audio.lm2:7664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7664)

- [`audio\dsp\firdecim_rrrf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L13909)

  Set output scaling for decimator

  **Call shape [`firdecim_rrrf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L13909):**

  ```lm2
  audio\dsp\liquid_dsp\firdecim_rrrf_set_scale(input__q input__scale)
  ```

  **C implementation:** [firdecim.proto.c:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdecim.proto.c&lang=en#line-208)

  Source: [liquid.h:4592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4592) · [LMX adapter: audio.lm2:13901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13901) · [liquid.h:4631](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4631) · [LMX adapter: audio.lm2:13901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13901)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0a7a824cbe05b0b2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4631 (liquid_dsp: firdecim_rrrf_set_scale)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4631) · [LMX adapter: audio.lm2:13901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13901)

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

- [`audio\dsp\firfarrow_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L27257)

  Create firfarrow object

  **Call shape [`firfarrow_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L27257):**

  ```lm2
  audio\dsp\liquid_dsp\firfarrow_crcf_create(input__h_len input__p input__fc input__as)
  ```

  **C implementation:** [firfarrow.proto.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfarrow.proto.c&lang=en#line-71)

  Source: [liquid.h:5577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5577) · [LMX adapter: audio.lm2:27247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27247) · [liquid.h:5654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5654) · [LMX adapter: audio.lm2:27247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27247)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_40fd05c9b107e1bc).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5654 (liquid_dsp: firfarrow_crcf_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5654) · [LMX adapter: audio.lm2:27247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27247)

- [`audio\dsp\firfarrow_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L7766)

  Destroy firfarrow object, freeing all internal memory

  **Call shape [`firfarrow_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L7766):**

  ```lm2
  audio\dsp\liquid_dsp\firfarrow_crcf_destroy(input__q)
  ```

  **C implementation:** [firfarrow.proto.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfarrow.proto.c&lang=en#line-121)

  Source: [liquid.h:5587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5587) · [LMX adapter: audio.lm2:7760](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7760) · [liquid.h:5654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5654) · [LMX adapter: audio.lm2:7760](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7760)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1a185fcc85b41d74).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5654 (liquid_dsp: firfarrow_crcf_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5654) · [LMX adapter: audio.lm2:7760](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7760)

- [`audio\dsp\firfarrow_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L14061)

  Execute firfarrow internal dot product

  **Call shape [`firfarrow_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L14061):**

  ```lm2
  audio\dsp\liquid_dsp\firfarrow_crcf_execute(input__q input__y)
  ```

  **C implementation:** [firfarrow.proto.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfarrow.proto.c&lang=en#line-223)

  Source: [liquid.h:5608](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5608) · [LMX adapter: audio.lm2:14053](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14053) · [liquid.h:5654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5654) · [LMX adapter: audio.lm2:14053](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14053)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9118b9742d0c4075).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5654 (liquid_dsp: firfarrow_crcf_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5654) · [LMX adapter: audio.lm2:14053](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14053)

- [`audio\dsp\firfarrow_crcf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L14079)

  Execute firfarrow filter on block of samples. In-place operation is permitted (the input and output arrays may share the same pointer)

  **Call shape [`firfarrow_crcf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L14079):**

  ```lm2
  audio\dsp\liquid_dsp\firfarrow_crcf_execute_block(input__q input__x input__n input__y)
  ```

  **C implementation:** [firfarrow.proto.c:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfarrow.proto.c&lang=en#line-246)

  Source: [liquid.h:5614](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5614) · [LMX adapter: audio.lm2:14066](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14066) · [liquid.h:5654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5654) · [LMX adapter: audio.lm2:14066](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14066)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c493b32c0fa29cca).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5654 (liquid_dsp: firfarrow_crcf_execute_block)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5654) · [LMX adapter: audio.lm2:14066](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14066)

- [`audio\dsp\firfarrow_crcf_freqresponse`](../../docs/core_catalog/bindings/audio.lm2#L14022)

  Compute complex frequency response

  **Call shape [`firfarrow_crcf_freqresponse`](../../docs/core_catalog/bindings/audio.lm2#L14022):**

  ```lm2
  audio\dsp\liquid_dsp\firfarrow_crcf_freqresponse(input__q input__fc input__H)
  ```

  **C implementation:** [firfarrow.proto.c:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfarrow.proto.c&lang=en#line-283)

  Source: [liquid.h:5635](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5635) · [LMX adapter: audio.lm2:14012](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14012) · [liquid.h:5654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5654) · [LMX adapter: audio.lm2:14012](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14012)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_20aa101e86a97045).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5654 (liquid_dsp: firfarrow_crcf_freqresponse)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5654) · [LMX adapter: audio.lm2:14012](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14012)

- [`audio\dsp\firfarrow_crcf_get_coefficients`](../../docs/core_catalog/bindings/audio.lm2#L14048)

  Get coefficients of firfarrow object

  **Call shape [`firfarrow_crcf_get_coefficients`](../../docs/core_catalog/bindings/audio.lm2#L14048):**

  ```lm2
  audio\dsp\liquid_dsp\firfarrow_crcf_get_coefficients(input__q input__h)
  ```

  **C implementation:** [firfarrow.proto.c:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfarrow.proto.c&lang=en#line-272)

  Source: [liquid.h:5629](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5629) · [LMX adapter: audio.lm2:14040](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14040) · [liquid.h:5654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5654) · [LMX adapter: audio.lm2:14040](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14040)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5f99ef030804472b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5654 (liquid_dsp: firfarrow_crcf_get_coefficients)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5654) · [LMX adapter: audio.lm2:14040](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14040)

- [`audio\dsp\firfarrow_crcf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L7788)

  Get length of firfarrow object (number of filter taps)

  **Call shape [`firfarrow_crcf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L7788):**

  ```lm2
  audio\dsp\liquid_dsp\firfarrow_crcf_get_length(input__q)
  ```

  <a id="worked-capi_06e7e7ad7b47f866"></a>
  **LMX example · `firfarrow_crcf_get_length`**

  Compare the result of `firfarrow_crcf_get_length` with a threshold of 16, including the boundary.

  ```lm2
  uint: measured := audio\dsp\liquid_dsp\firfarrow_crcf_get_length(_q)
  int: atLeast16 := measured >= 16
  ```

  The test is false for 15 and true for 16. The measured value remains available.

  **C implementation:** [firfarrow.proto.c:264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfarrow.proto.c&lang=en#line-264)

  Source: [liquid.h:5626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5626) · [LMX adapter: audio.lm2:7782](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7782) · [liquid.h:5654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5654) · [LMX adapter: audio.lm2:7782](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7782)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_06e7e7ad7b47f866).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5654 (liquid_dsp: firfarrow_crcf_get_length)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5654) · [LMX adapter: audio.lm2:7782](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7782)

- [`audio\dsp\firfarrow_crcf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L13995)

  Compute group delay [samples]

  **Call shape [`firfarrow_crcf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L13995):**

  ```lm2
  audio\dsp\liquid_dsp\firfarrow_crcf_groupdelay(input__q input__fc)
  ```

  **C implementation:** [firfarrow.proto.c:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfarrow.proto.c&lang=en#line-301)

  Source: [liquid.h:5643](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5643) · [LMX adapter: audio.lm2:13987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13987) · [liquid.h:5654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5654) · [LMX adapter: audio.lm2:13987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13987)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_881142def6c406c1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5654 (liquid_dsp: firfarrow_crcf_groupdelay)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5654) · [LMX adapter: audio.lm2:13987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13987)

- [`audio\dsp\firfarrow_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L7772)

  Print firfarrow object's internal properties

  **Call shape [`firfarrow_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L7772):**

  ```lm2
  audio\dsp\liquid_dsp\firfarrow_crcf_print(input__q)
  ```

  **C implementation:** [firfarrow.proto.c:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfarrow.proto.c&lang=en#line-137)

  Source: [liquid.h:5590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5590) · [LMX adapter: audio.lm2:7760](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7760) · [liquid.h:5654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5654) · [LMX adapter: audio.lm2:7760](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7760)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1fe7fd42e3c0cb74).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5654 (liquid_dsp: firfarrow_crcf_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5654) · [LMX adapter: audio.lm2:7760](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7760)

- [`audio\dsp\firfarrow_crcf_push`](../../docs/core_catalog/bindings/audio.lm2#L14035)

  Push sample into firfarrow object

  **Call shape [`firfarrow_crcf_push`](../../docs/core_catalog/bindings/audio.lm2#L14035):**

  ```lm2
  audio\dsp\liquid_dsp\firfarrow_crcf_push(input__q input__x)
  ```

  **C implementation:** [firfarrow.proto.c:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfarrow.proto.c&lang=en#line-180)

  Source: [liquid.h:5596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5596) · [LMX adapter: audio.lm2:14027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14027) · [liquid.h:5654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5654) · [LMX adapter: audio.lm2:14027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14027)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0d7c1e3d4dafb262).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5654 (liquid_dsp: firfarrow_crcf_push)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5654) · [LMX adapter: audio.lm2:14027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14027)

- [`audio\dsp\firfarrow_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L7778)

  Reset firfarrow object's internal state

  **Call shape [`firfarrow_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L7778):**

  ```lm2
  audio\dsp\liquid_dsp\firfarrow_crcf_reset(input__q)
  ```

  **C implementation:** [firfarrow.proto.c:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfarrow.proto.c&lang=en#line-164)

  Source: [liquid.h:5593](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5593) · [LMX adapter: audio.lm2:7760](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7760) · [liquid.h:5654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5654) · [LMX adapter: audio.lm2:7760](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7760)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_161da36bc7d024c1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5654 (liquid_dsp: firfarrow_crcf_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5654) · [LMX adapter: audio.lm2:7760](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7760)

- [`audio\dsp\firfarrow_crcf_set_delay`](../../docs/core_catalog/bindings/audio.lm2#L14007)

  Set fractional delay of firfarrow object

  **Call shape [`firfarrow_crcf_set_delay`](../../docs/core_catalog/bindings/audio.lm2#L14007):**

  ```lm2
  audio\dsp\liquid_dsp\firfarrow_crcf_set_delay(input__q input__mu)
  ```

  **C implementation:** [firfarrow.proto.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfarrow.proto.c&lang=en#line-196)

  Source: [liquid.h:5602](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5602) · [LMX adapter: audio.lm2:13999](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13999) · [liquid.h:5654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5654) · [LMX adapter: audio.lm2:13999](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13999)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ce3c39662a3f58b1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5654 (liquid_dsp: firfarrow_crcf_set_delay)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5654) · [LMX adapter: audio.lm2:13999](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-13999)

- [`audio\dsp\firfarrow_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L27271)

  Create firfarrow object

  **Call shape [`firfarrow_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L27271):**

  ```lm2
  audio\dsp\liquid_dsp\firfarrow_rrrf_create(input__h_len input__p input__fc input__as)
  ```

  **C implementation:** [firfarrow.proto.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfarrow.proto.c&lang=en#line-71)

  Source: [liquid.h:5577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5577) · [LMX adapter: audio.lm2:27261](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27261) · [liquid.h:5649](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5649) · [LMX adapter: audio.lm2:27261](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27261)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d454e46b51fe69b4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5649 (liquid_dsp: firfarrow_rrrf_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5649) · [LMX adapter: audio.lm2:27261](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27261)

- [`audio\dsp\firfarrow_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L7811)

  Destroy firfarrow object, freeing all internal memory

  **Call shape [`firfarrow_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L7811):**

  ```lm2
  audio\dsp\liquid_dsp\firfarrow_rrrf_destroy(input__q)
  ```

  **C implementation:** [firfarrow.proto.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfarrow.proto.c&lang=en#line-121)

  Source: [liquid.h:5587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5587) · [LMX adapter: audio.lm2:7805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7805) · [liquid.h:5649](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5649) · [LMX adapter: audio.lm2:7805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7805)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b16b2a69117f608d).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5649 (liquid_dsp: firfarrow_rrrf_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5649) · [LMX adapter: audio.lm2:7805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7805)

- [`audio\dsp\firfarrow_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L14156)

  Execute firfarrow internal dot product

  **Call shape [`firfarrow_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L14156):**

  ```lm2
  audio\dsp\liquid_dsp\firfarrow_rrrf_execute(input__q input__y)
  ```

  **C implementation:** [firfarrow.proto.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfarrow.proto.c&lang=en#line-223)

  Source: [liquid.h:5608](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5608) · [LMX adapter: audio.lm2:14148](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14148) · [liquid.h:5649](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5649) · [LMX adapter: audio.lm2:14148](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14148)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e0363c6e1c6adf66).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5649 (liquid_dsp: firfarrow_rrrf_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5649) · [LMX adapter: audio.lm2:14148](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14148)

- [`audio\dsp\firfarrow_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L14174)

  Execute firfarrow filter on block of samples. In-place operation is permitted (the input and output arrays may share the same pointer)

  **Call shape [`firfarrow_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L14174):**

  ```lm2
  audio\dsp\liquid_dsp\firfarrow_rrrf_execute_block(input__q input__x input__n input__y)
  ```

  **C implementation:** [firfarrow.proto.c:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfarrow.proto.c&lang=en#line-246)

  Source: [liquid.h:5614](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5614) · [LMX adapter: audio.lm2:14161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14161) · [liquid.h:5649](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5649) · [LMX adapter: audio.lm2:14161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14161)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_70d130e2bf0ac8b2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5649 (liquid_dsp: firfarrow_rrrf_execute_block)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5649) · [LMX adapter: audio.lm2:14161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14161)

- [`audio\dsp\firfarrow_rrrf_freqresponse`](../../docs/core_catalog/bindings/audio.lm2#L14131)

  Compute complex frequency response

  **Call shape [`firfarrow_rrrf_freqresponse`](../../docs/core_catalog/bindings/audio.lm2#L14131):**

  ```lm2
  audio\dsp\liquid_dsp\firfarrow_rrrf_freqresponse(input__q input__fc input__H)
  ```

  **C implementation:** [firfarrow.proto.c:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfarrow.proto.c&lang=en#line-283)

  Source: [liquid.h:5635](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5635) · [LMX adapter: audio.lm2:14121](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14121) · [liquid.h:5649](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5649) · [LMX adapter: audio.lm2:14121](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14121)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9ce0ff782b64bd20).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5649 (liquid_dsp: firfarrow_rrrf_freqresponse)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5649) · [LMX adapter: audio.lm2:14121](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14121)

- [`audio\dsp\firfarrow_rrrf_get_coefficients`](../../docs/core_catalog/bindings/audio.lm2#L14144)

  Get coefficients of firfarrow object

  **Call shape [`firfarrow_rrrf_get_coefficients`](../../docs/core_catalog/bindings/audio.lm2#L14144):**

  ```lm2
  audio\dsp\liquid_dsp\firfarrow_rrrf_get_coefficients(input__q input__h)
  ```

  **C implementation:** [firfarrow.proto.c:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfarrow.proto.c&lang=en#line-272)

  Source: [liquid.h:5629](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5629) · [LMX adapter: audio.lm2:14136](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14136) · [liquid.h:5649](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5649) · [LMX adapter: audio.lm2:14136](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14136)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4a1447c01743b919).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5649 (liquid_dsp: firfarrow_rrrf_get_coefficients)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5649) · [LMX adapter: audio.lm2:14136](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14136)

- [`audio\dsp\firfarrow_rrrf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L7833)

  Get length of firfarrow object (number of filter taps)

  **Call shape [`firfarrow_rrrf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L7833):**

  ```lm2
  audio\dsp\liquid_dsp\firfarrow_rrrf_get_length(input__q)
  ```

  **C implementation:** [firfarrow.proto.c:264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfarrow.proto.c&lang=en#line-264)

  Source: [liquid.h:5626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5626) · [LMX adapter: audio.lm2:7827](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7827) · [liquid.h:5649](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5649) · [LMX adapter: audio.lm2:7827](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7827)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_18f23f881e55c1b2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5649 (liquid_dsp: firfarrow_rrrf_get_length)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5649) · [LMX adapter: audio.lm2:7827](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7827)

- [`audio\dsp\firfarrow_rrrf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L14092)

  Compute group delay [samples]

  **Call shape [`firfarrow_rrrf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L14092):**

  ```lm2
  audio\dsp\liquid_dsp\firfarrow_rrrf_groupdelay(input__q input__fc)
  ```

  **C implementation:** [firfarrow.proto.c:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfarrow.proto.c&lang=en#line-301)

  Source: [liquid.h:5643](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5643) · [LMX adapter: audio.lm2:14084](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14084) · [liquid.h:5649](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5649) · [LMX adapter: audio.lm2:14084](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14084)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3d465a0d42a69c55).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5649 (liquid_dsp: firfarrow_rrrf_groupdelay)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5649) · [LMX adapter: audio.lm2:14084](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14084)

- [`audio\dsp\firfarrow_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L7817)

  Print firfarrow object's internal properties

  **Call shape [`firfarrow_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L7817):**

  ```lm2
  audio\dsp\liquid_dsp\firfarrow_rrrf_print(input__q)
  ```

  **C implementation:** [firfarrow.proto.c:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfarrow.proto.c&lang=en#line-137)

  Source: [liquid.h:5590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5590) · [LMX adapter: audio.lm2:7805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7805) · [liquid.h:5649](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5649) · [LMX adapter: audio.lm2:7805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7805)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_268069eef4074e88).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5649 (liquid_dsp: firfarrow_rrrf_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5649) · [LMX adapter: audio.lm2:7805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7805)

- [`audio\dsp\firfarrow_rrrf_push`](../../docs/core_catalog/bindings/audio.lm2#L14116)

  Push sample into firfarrow object

  **Call shape [`firfarrow_rrrf_push`](../../docs/core_catalog/bindings/audio.lm2#L14116):**

  ```lm2
  audio\dsp\liquid_dsp\firfarrow_rrrf_push(input__q input__x)
  ```

  **C implementation:** [firfarrow.proto.c:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfarrow.proto.c&lang=en#line-180)

  Source: [liquid.h:5596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5596) · [LMX adapter: audio.lm2:14108](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14108) · [liquid.h:5649](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5649) · [LMX adapter: audio.lm2:14108](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14108)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5947fe4cb83ee011).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5649 (liquid_dsp: firfarrow_rrrf_push)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5649) · [LMX adapter: audio.lm2:14108](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14108)

- [`audio\dsp\firfarrow_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L7823)

  Reset firfarrow object's internal state

  **Call shape [`firfarrow_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L7823):**

  ```lm2
  audio\dsp\liquid_dsp\firfarrow_rrrf_reset(input__q)
  ```

  **C implementation:** [firfarrow.proto.c:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfarrow.proto.c&lang=en#line-164)

  Source: [liquid.h:5593](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5593) · [LMX adapter: audio.lm2:7805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7805) · [liquid.h:5649](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5649) · [LMX adapter: audio.lm2:7805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7805)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a093c02b8ad92baa).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5649 (liquid_dsp: firfarrow_rrrf_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5649) · [LMX adapter: audio.lm2:7805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7805)

- [`audio\dsp\firfarrow_rrrf_set_delay`](../../docs/core_catalog/bindings/audio.lm2#L14104)

  Set fractional delay of firfarrow object

  **Call shape [`firfarrow_rrrf_set_delay`](../../docs/core_catalog/bindings/audio.lm2#L14104):**

  ```lm2
  audio\dsp\liquid_dsp\firfarrow_rrrf_set_delay(input__q input__mu)
  ```

  **C implementation:** [firfarrow.proto.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfarrow.proto.c&lang=en#line-196)

  Source: [liquid.h:5602](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5602) · [LMX adapter: audio.lm2:14096](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14096) · [liquid.h:5649](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5649) · [LMX adapter: audio.lm2:14096](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14096)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5442d1544b335984).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5649 (liquid_dsp: firfarrow_rrrf_set_delay)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5649) · [LMX adapter: audio.lm2:14096](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14096)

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

- [`audio\dsp\firfilt_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L7857)

  Copy object including all internal objects and state

  **Call shape [`firfilt_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L7857):**

  ```lm2
  audio\dsp\liquid_dsp\firfilt_cccf_copy(input__q)
  ```

  **C implementation:** [firfilt.proto.c:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=en#line-284)

  Source: [liquid.h:3373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3373) · [LMX adapter: audio.lm2:7850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7850) · [liquid.h:3473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3473) · [LMX adapter: audio.lm2:7850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7850)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2da418915838fa54).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3473 (liquid_dsp: firfilt_cccf_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3473) · [LMX adapter: audio.lm2:7850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7850)

- [`audio\dsp\firfilt_cccf_copy_coefficients`](../../docs/core_catalog/bindings/audio.lm2#L14255)

  Copy internal coefficients to external buffer

  **Call shape [`firfilt_cccf_copy_coefficients`](../../docs/core_catalog/bindings/audio.lm2#L14255):**

  ```lm2
  audio\dsp\liquid_dsp\firfilt_cccf_copy_coefficients(input__q input__h)
  ```

  **C implementation:** [firfilt.proto.c:478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=en#line-478)

  Source: [liquid.h:3443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3443) · [LMX adapter: audio.lm2:14247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14247) · [liquid.h:3473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3473) · [LMX adapter: audio.lm2:14247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14247)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_fd85be77cc1dd605).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3473 (liquid_dsp: firfilt_cccf_copy_coefficients)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3473) · [LMX adapter: audio.lm2:14247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14247)

- [`audio\dsp\firfilt_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L22479)

  Create a finite impulse response filter (firfilt) object by directly specifying the filter coefficients in an array

  **Call shape [`firfilt_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L22479):**

  ```lm2
  audio\dsp\liquid_dsp\firfilt_cccf_create(input__h input__n)
  ```

  **C implementation:** [firfilt.proto.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=en#line-56)

  Source: [liquid.h:3305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3305) · [LMX adapter: audio.lm2:22470](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22470) · [liquid.h:3473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3473) · [LMX adapter: audio.lm2:22470](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22470)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ff181bf5d8488428).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3473 (liquid_dsp: firfilt_cccf_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3473) · [LMX adapter: audio.lm2:22470](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22470)

- [`audio\dsp\firfilt_cccf_create_dc_blocker`](../../docs/core_catalog/bindings/audio.lm2#L25744)

  Create DC blocking filter from prototype

  **Call shape [`firfilt_cccf_create_dc_blocker`](../../docs/core_catalog/bindings/audio.lm2#L25744):**

  ```lm2
  audio\dsp\liquid_dsp\firfilt_cccf_create_dc_blocker(input__m input__as)
  ```

  **C implementation:** [firfilt.proto.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=en#line-195)

  Source: [liquid.h:3349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3349) · [LMX adapter: audio.lm2:25736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25736) · [liquid.h:3473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3473) · [LMX adapter: audio.lm2:25736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25736)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_65361c256fd84a8a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3473 (liquid_dsp: firfilt_cccf_create_dc_blocker)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3473) · [LMX adapter: audio.lm2:25736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25736)

- [`audio\dsp\firfilt_cccf_create_firdespm`](../../docs/core_catalog/bindings/audio.lm2#L25856)

  Create object from Parks-McClellan algorithm prototype

  **Call shape [`firfilt_cccf_create_firdespm`](../../docs/core_catalog/bindings/audio.lm2#L25856):**

  ```lm2
  audio\dsp\liquid_dsp\firfilt_cccf_create_firdespm(input__h_len input__fc input__as)
  ```

  **C implementation:** [firfilt.proto.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=en#line-152)

  Source: [liquid.h:3336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3336) · [LMX adapter: audio.lm2:25847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25847) · [liquid.h:3473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3473) · [LMX adapter: audio.lm2:25847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25847)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a11fefe94eeec204).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3473 (liquid_dsp: firfilt_cccf_create_firdespm)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3473) · [LMX adapter: audio.lm2:25847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25847)

- [`audio\dsp\firfilt_cccf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L26003)

  Create object using Kaiser-Bessel windowed sinc method

  **Call shape [`firfilt_cccf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L26003):**

  ```lm2
  audio\dsp\liquid_dsp\firfilt_cccf_create_kaiser(input__n input__fc input__as input__mu)
  ```

  **C implementation:** [firfilt.proto.c:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=en#line-99)

  Source: [liquid.h:3312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3312) · [LMX adapter: audio.lm2:25993](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25993) · [liquid.h:3473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3473) · [LMX adapter: audio.lm2:25993](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25993)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_bf7fe847cef79710).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3473 (liquid_dsp: firfilt_cccf_create_kaiser)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3473) · [LMX adapter: audio.lm2:25993](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25993)

- [`audio\dsp\firfilt_cccf_create_notch`](../../docs/core_catalog/bindings/audio.lm2#L25895)

  Create notch filter from prototype

  **Call shape [`firfilt_cccf_create_notch`](../../docs/core_catalog/bindings/audio.lm2#L25895):**

  ```lm2
  audio\dsp\liquid_dsp\firfilt_cccf_create_notch(input__m input__as input__f0)
  ```

  **C implementation:** [firfilt.proto.c:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=en#line-215)

  Source: [liquid.h:3355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3355) · [LMX adapter: audio.lm2:25886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25886) · [liquid.h:3473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3473) · [LMX adapter: audio.lm2:25886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25886)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f0eebb01da1c9dd5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3473 (liquid_dsp: firfilt_cccf_create_notch)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3473) · [LMX adapter: audio.lm2:25886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25886)

- [`audio\dsp\firfilt_cccf_create_rect`](../../docs/core_catalog/bindings/audio.lm2#L33051)

  Create rectangular filter prototype; that is \( \vec{h} = \{ 1, 1, 1, \ldots 1 \} \)

  **Call shape [`firfilt_cccf_create_rect`](../../docs/core_catalog/bindings/audio.lm2#L33051):**

  ```lm2
  audio\dsp\liquid_dsp\firfilt_cccf_create_rect(input__n)
  ```

  **C implementation:** [firfilt.proto.c:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=en#line-173)

  Source: [liquid.h:3344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3344) · [LMX adapter: audio.lm2:33045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-33045) · [liquid.h:3473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3473) · [LMX adapter: audio.lm2:33045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-33045)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b4d95f29ee17cbbb).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3473 (liquid_dsp: firfilt_cccf_create_rect)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3473) · [LMX adapter: audio.lm2:33045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-33045)

- [`audio\dsp\firfilt_cccf_create_rnyquist`](../../docs/core_catalog/bindings/audio.lm2#L17401)

  Create object from square-root Nyquist prototype. The filter length will be \(2 k m + 1 \) samples long with a delay of \( k m + 1 \) samples.

  **Call shape [`firfilt_cccf_create_rnyquist`](../../docs/core_catalog/bindings/audio.lm2#L17401):**

  ```lm2
  audio\dsp\liquid_dsp\firfilt_cccf_create_rnyquist(input__type input__k input__m input__beta input__mu)
  ```

  **C implementation:** [firfilt.proto.c:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=en#line-126)

  Source: [liquid.h:3322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3322) · [LMX adapter: audio.lm2:17388](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17388) · [liquid.h:3473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3473) · [LMX adapter: audio.lm2:17388](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17388)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_24e55ad0d0a433cb).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3473 (liquid_dsp: firfilt_cccf_create_rnyquist)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3473) · [LMX adapter: audio.lm2:17388](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17388)

- [`audio\dsp\firfilt_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L7868)

  Destroy filter object and free all internal memory

  **Call shape [`firfilt_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L7868):**

  ```lm2
  audio\dsp\liquid_dsp\firfilt_cccf_destroy(input__q)
  ```

  **C implementation:** [firfilt.proto.c:311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=en#line-311)

  Source: [liquid.h:3376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3376) · [LMX adapter: audio.lm2:7861](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7861) · [liquid.h:3473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3473) · [LMX adapter: audio.lm2:7861](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7861)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0c234e4b53887a73).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3473 (liquid_dsp: firfilt_cccf_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3473) · [LMX adapter: audio.lm2:7861](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7861)

- [`audio\dsp\firfilt_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L14279)

  Execute vector dot product on the filter's internal buffer and coefficients

  **Call shape [`firfilt_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L14279):**

  ```lm2
  audio\dsp\liquid_dsp\firfilt_cccf_execute(input__q input__y)
  ```

  **C implementation:** [firfilt.proto.c:415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=en#line-415)

  Source: [liquid.h:3411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3411) · [LMX adapter: audio.lm2:14271](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14271) · [liquid.h:3473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3473) · [LMX adapter: audio.lm2:14271](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14271)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c1f6dc8bae898c91).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3473 (liquid_dsp: firfilt_cccf_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3473) · [LMX adapter: audio.lm2:14271](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14271)

- [`audio\dsp\firfilt_cccf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L14327)

  Execute the filter on a block of input samples; in-place operation is permitted (_x and _y may point to the same place in memory)

  **Call shape [`firfilt_cccf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L14327):**

  ```lm2
  audio\dsp\liquid_dsp\firfilt_cccf_execute_block(input__q input__x input__n input__y)
  ```

  **C implementation:** [firfilt.proto.c:449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=en#line-449)

  Source: [liquid.h:3426](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3426) · [LMX adapter: audio.lm2:14314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14314) · [liquid.h:3473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3473) · [LMX adapter: audio.lm2:14314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14314)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e840c319d8316739).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3473 (liquid_dsp: firfilt_cccf_execute_block)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3473) · [LMX adapter: audio.lm2:14314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14314)

- [`audio\dsp\firfilt_cccf_execute_one`](../../docs/core_catalog/bindings/audio.lm2#L14242)

  Execute filter on one sample, equivalent to push() and execute()

  **Call shape [`firfilt_cccf_execute_one`](../../docs/core_catalog/bindings/audio.lm2#L14242):**

  ```lm2
  audio\dsp\liquid_dsp\firfilt_cccf_execute_one(input__q input__x input__y)
  ```

  **C implementation:** [firfilt.proto.c:435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=en#line-435)

  Source: [liquid.h:3418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3418) · [LMX adapter: audio.lm2:14232](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14232) · [liquid.h:3473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3473) · [LMX adapter: audio.lm2:14232](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14232)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0391e2c12e86940e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3473 (liquid_dsp: firfilt_cccf_execute_one)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3473) · [LMX adapter: audio.lm2:14232](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14232)

- [`audio\dsp\firfilt_cccf_freqresponse`](../../docs/core_catalog/bindings/audio.lm2#L14202)

  Compute complex frequency response of filter object

  **Call shape [`firfilt_cccf_freqresponse`](../../docs/core_catalog/bindings/audio.lm2#L14202):**

  ```lm2
  audio\dsp\liquid_dsp\firfilt_cccf_freqresponse(input__q input__fc input__H)
  ```

  **C implementation:** [firfilt.proto.c:490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=en#line-490)

  Source: [liquid.h:3449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3449) · [LMX adapter: audio.lm2:14192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14192) · [liquid.h:3473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3473) · [LMX adapter: audio.lm2:14192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14192)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2e60f59b6fc89bf8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3473 (liquid_dsp: firfilt_cccf_freqresponse)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3473) · [LMX adapter: audio.lm2:14192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14192)

- [`audio\dsp\firfilt_cccf_get_coefficients`](../../docs/core_catalog/bindings/audio.lm2#L7893)

  Get pointer to coefficients array

  **Call shape [`firfilt_cccf_get_coefficients`](../../docs/core_catalog/bindings/audio.lm2#L7893):**

  ```lm2
  audio\dsp\liquid_dsp\firfilt_cccf_get_coefficients(input__q)
  ```

  **C implementation:** [firfilt.proto.c:472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=en#line-472)

  Source: [liquid.h:3440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3440) · [LMX adapter: audio.lm2:7886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7886) · [liquid.h:3473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3473) · [LMX adapter: audio.lm2:7886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7886)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4ab598981a6fb9d9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3473 (liquid_dsp: firfilt_cccf_get_coefficients)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3473) · [LMX adapter: audio.lm2:7886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7886)

- [`audio\dsp\firfilt_cccf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L7904)

  Get length of filter object (number of internal coefficients)

  **Call shape [`firfilt_cccf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L7904):**

  ```lm2
  audio\dsp\liquid_dsp\firfilt_cccf_get_length(input__q)
  ```

  <a id="worked-capi_406a3d31a2fed39b"></a>
  **LMX example · `firfilt_cccf_get_length`**

  Compare the result of `firfilt_cccf_get_length` with a threshold of 16, including the boundary.

  ```lm2
  uint: measured := audio\dsp\liquid_dsp\firfilt_cccf_get_length(_q)
  int: atLeast16 := measured >= 16
  ```

  The test is false for 15 and true for 16. The measured value remains available.

  **C implementation:** [firfilt.proto.c:466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=en#line-466)

  Source: [liquid.h:3437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3437) · [LMX adapter: audio.lm2:7897](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7897) · [liquid.h:3473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3473) · [LMX adapter: audio.lm2:7897](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7897)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_406a3d31a2fed39b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3473 (liquid_dsp: firfilt_cccf_get_length)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3473) · [LMX adapter: audio.lm2:7897](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7897)

- [`audio\dsp\firfilt_cccf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L14267)

  Get output scaling for filter

  **Call shape [`firfilt_cccf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L14267):**

  ```lm2
  audio\dsp\liquid_dsp\firfilt_cccf_get_scale(input__q input__scale)
  ```

  **C implementation:** [firfilt.proto.c:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=en#line-357)

  Source: [liquid.h:3391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3391) · [LMX adapter: audio.lm2:14259](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14259) · [liquid.h:3473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3473) · [LMX adapter: audio.lm2:14259](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14259)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1061ad668a4548e4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3473 (liquid_dsp: firfilt_cccf_get_scale)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3473) · [LMX adapter: audio.lm2:14259](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14259)

- [`audio\dsp\firfilt_cccf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L14187)

  Compute and return group delay of filter object

  **Call shape [`firfilt_cccf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L14187):**

  ```lm2
  audio\dsp\liquid_dsp\firfilt_cccf_groupdelay(input__q input__fc)
  ```

  **C implementation:** [firfilt.proto.c:510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=en#line-510)

  Source: [liquid.h:3457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3457) · [LMX adapter: audio.lm2:14179](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14179) · [liquid.h:3473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3473) · [LMX adapter: audio.lm2:14179](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14179)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_518bc69e261d81ba).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3473 (liquid_dsp: firfilt_cccf_groupdelay)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3473) · [LMX adapter: audio.lm2:14179](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14179)

- [`audio\dsp\firfilt_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L7875)

  Print filter object information to stdout

  **Call shape [`firfilt_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L7875):**

  ```lm2
  audio\dsp\liquid_dsp\firfilt_cccf_print(input__q)
  ```

  **C implementation:** [firfilt.proto.c:339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=en#line-339)

  Source: [liquid.h:3382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3382) · [LMX adapter: audio.lm2:7861](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7861) · [liquid.h:3473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3473) · [LMX adapter: audio.lm2:7861](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7861)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e1e2df25b9fd499f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3473 (liquid_dsp: firfilt_cccf_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3473) · [LMX adapter: audio.lm2:7861](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7861)

- [`audio\dsp\firfilt_cccf_push`](../../docs/core_catalog/bindings/audio.lm2#L14227)

  Push sample into filter object's internal buffer

  **Call shape [`firfilt_cccf_push`](../../docs/core_catalog/bindings/audio.lm2#L14227):**

  ```lm2
  audio\dsp\liquid_dsp\firfilt_cccf_push(input__q input__x)
  ```

  **C implementation:** [firfilt.proto.c:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=en#line-367)

  Source: [liquid.h:3397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3397) · [LMX adapter: audio.lm2:14219](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14219) · [liquid.h:3473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3473) · [LMX adapter: audio.lm2:14219](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14219)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_75bf5fffd2fbd93e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3473 (liquid_dsp: firfilt_cccf_push)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3473) · [LMX adapter: audio.lm2:14219](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14219)

- [`audio\dsp\firfilt_cccf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L14295)

  Re-create filter object of potentially a different length with different coefficients. If the length of the filter does not change, not memory reallocation is invoked.

  **Call shape [`firfilt_cccf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L14295):**

  ```lm2
  audio\dsp\liquid_dsp\firfilt_cccf_recreate(input__q input__h input__n)
  ```

  **C implementation:** [firfilt.proto.c:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=en#line-248)

  Source: [liquid.h:3363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3363) · [LMX adapter: audio.lm2:14284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14284) · [liquid.h:3473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3473) · [LMX adapter: audio.lm2:14284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14284)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_92090f3d92762943).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3473 (liquid_dsp: firfilt_cccf_recreate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3473) · [LMX adapter: audio.lm2:14284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14284)

- [`audio\dsp\firfilt_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L7882)

  Reset filter object's internal buffer

  **Call shape [`firfilt_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L7882):**

  ```lm2
  audio\dsp\liquid_dsp\firfilt_cccf_reset(input__q)
  ```

  **C implementation:** [firfilt.proto.c:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=en#line-325)

  Source: [liquid.h:3379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3379) · [LMX adapter: audio.lm2:7861](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7861) · [liquid.h:3473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3473) · [LMX adapter: audio.lm2:7861](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7861)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_646ae38a063ad8e3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3473 (liquid_dsp: firfilt_cccf_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3473) · [LMX adapter: audio.lm2:7861](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7861)

- [`audio\dsp\firfilt_cccf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L14215)

  Set output scaling for filter

  **Call shape [`firfilt_cccf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L14215):**

  ```lm2
  audio\dsp\liquid_dsp\firfilt_cccf_set_scale(input__q input__scale)
  ```

  **C implementation:** [firfilt.proto.c:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=en#line-349)

  Source: [liquid.h:3385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3385) · [LMX adapter: audio.lm2:14207](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14207) · [liquid.h:3473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3473) · [LMX adapter: audio.lm2:14207](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14207)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_30f5d9294278c7b2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3473 (liquid_dsp: firfilt_cccf_set_scale)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3473) · [LMX adapter: audio.lm2:14207](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14207)

- [`audio\dsp\firfilt_cccf_write`](../../docs/core_catalog/bindings/audio.lm2#L14309)

  Write block of samples into filter object's internal buffer

  **Call shape [`firfilt_cccf_write`](../../docs/core_catalog/bindings/audio.lm2#L14309):**

  ```lm2
  audio\dsp\liquid_dsp\firfilt_cccf_write(input__q input__x input__n)
  ```

  **C implementation:** [firfilt.proto.c:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=en#line-393)

  Source: [liquid.h:3403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3403) · [LMX adapter: audio.lm2:14299](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14299) · [liquid.h:3473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3473) · [LMX adapter: audio.lm2:14299](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14299)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_21894b6b14f8b9f6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3473 (liquid_dsp: firfilt_cccf_write)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3473) · [LMX adapter: audio.lm2:14299](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14299)

- [`audio\dsp\firfilt_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L7928)

  Copy object including all internal objects and state

  **Call shape [`firfilt_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L7928):**

  ```lm2
  audio\dsp\liquid_dsp\firfilt_crcf_copy(input__q)
  ```

  **C implementation:** [firfilt.proto.c:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=en#line-284)

  Source: [liquid.h:3373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3373) · [LMX adapter: audio.lm2:7921](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7921) · [liquid.h:3468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3468) · [LMX adapter: audio.lm2:7921](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7921)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f003102556828db6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3468 (liquid_dsp: firfilt_crcf_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3468) · [LMX adapter: audio.lm2:7921](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7921)

- [`audio\dsp\firfilt_crcf_copy_coefficients`](../../docs/core_catalog/bindings/audio.lm2#L14408)

  Copy internal coefficients to external buffer

  **Call shape [`firfilt_crcf_copy_coefficients`](../../docs/core_catalog/bindings/audio.lm2#L14408):**

  ```lm2
  audio\dsp\liquid_dsp\firfilt_crcf_copy_coefficients(input__q input__h)
  ```

  **C implementation:** [firfilt.proto.c:478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=en#line-478)

  Source: [liquid.h:3443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3443) · [LMX adapter: audio.lm2:14400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14400) · [liquid.h:3468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3468) · [LMX adapter: audio.lm2:14400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14400)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9952daa5ec852319).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3468 (liquid_dsp: firfilt_crcf_copy_coefficients)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3468) · [LMX adapter: audio.lm2:14400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14400)

- [`audio\dsp\firfilt_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L20776)

  Create a finite impulse response filter (firfilt) object by directly specifying the filter coefficients in an array

  **Call shape [`firfilt_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L20776):**

  ```lm2
  audio\dsp\liquid_dsp\firfilt_crcf_create(input__h input__n)
  ```

  **C implementation:** [firfilt.proto.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=en#line-56)

  Source: [liquid.h:3305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3305) · [LMX adapter: audio.lm2:20767](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20767) · [liquid.h:3468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3468) · [LMX adapter: audio.lm2:20767](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20767)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e25883dda930b068).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3468 (liquid_dsp: firfilt_crcf_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3468) · [LMX adapter: audio.lm2:20767](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20767)

- [`audio\dsp\firfilt_crcf_create_dc_blocker`](../../docs/core_catalog/bindings/audio.lm2#L25756)

  Create DC blocking filter from prototype

  **Call shape [`firfilt_crcf_create_dc_blocker`](../../docs/core_catalog/bindings/audio.lm2#L25756):**

  ```lm2
  audio\dsp\liquid_dsp\firfilt_crcf_create_dc_blocker(input__m input__as)
  ```

  **C implementation:** [firfilt.proto.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=en#line-195)

  Source: [liquid.h:3349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3349) · [LMX adapter: audio.lm2:25748](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25748) · [liquid.h:3468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3468) · [LMX adapter: audio.lm2:25748](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25748)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_8bae86e3160a5c3d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3468 (liquid_dsp: firfilt_crcf_create_dc_blocker)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3468) · [LMX adapter: audio.lm2:25748](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25748)

- [`audio\dsp\firfilt_crcf_create_firdespm`](../../docs/core_catalog/bindings/audio.lm2#L25869)

  Create object from Parks-McClellan algorithm prototype

  **Call shape [`firfilt_crcf_create_firdespm`](../../docs/core_catalog/bindings/audio.lm2#L25869):**

  ```lm2
  audio\dsp\liquid_dsp\firfilt_crcf_create_firdespm(input__h_len input__fc input__as)
  ```

  **C implementation:** [firfilt.proto.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=en#line-152)

  Source: [liquid.h:3336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3336) · [LMX adapter: audio.lm2:25860](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25860) · [liquid.h:3468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3468) · [LMX adapter: audio.lm2:25860](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25860)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d9aa76f3d96a233a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3468 (liquid_dsp: firfilt_crcf_create_firdespm)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3468) · [LMX adapter: audio.lm2:25860](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25860)

- [`audio\dsp\firfilt_crcf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L26017)

  Create object using Kaiser-Bessel windowed sinc method

  **Call shape [`firfilt_crcf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L26017):**

  ```lm2
  audio\dsp\liquid_dsp\firfilt_crcf_create_kaiser(input__n input__fc input__as input__mu)
  ```

  **C implementation:** [firfilt.proto.c:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=en#line-99)

  Source: [liquid.h:3312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3312) · [LMX adapter: audio.lm2:26007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26007) · [liquid.h:3468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3468) · [LMX adapter: audio.lm2:26007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26007)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a7bb27cdb5509faa).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3468 (liquid_dsp: firfilt_crcf_create_kaiser)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3468) · [LMX adapter: audio.lm2:26007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26007)

- [`audio\dsp\firfilt_crcf_create_notch`](../../docs/core_catalog/bindings/audio.lm2#L25908)

  Create notch filter from prototype

  **Call shape [`firfilt_crcf_create_notch`](../../docs/core_catalog/bindings/audio.lm2#L25908):**

  ```lm2
  audio\dsp\liquid_dsp\firfilt_crcf_create_notch(input__m input__as input__f0)
  ```

  **C implementation:** [firfilt.proto.c:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=en#line-215)

  Source: [liquid.h:3355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3355) · [LMX adapter: audio.lm2:25899](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25899) · [liquid.h:3468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3468) · [LMX adapter: audio.lm2:25899](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25899)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9e83546470d374f1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3468 (liquid_dsp: firfilt_crcf_create_notch)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3468) · [LMX adapter: audio.lm2:25899](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25899)

- [`audio\dsp\firfilt_crcf_create_rect`](../../docs/core_catalog/bindings/audio.lm2#L33061)

  Create rectangular filter prototype; that is \( \vec{h} = \{ 1, 1, 1, \ldots 1 \} \)

  **Call shape [`firfilt_crcf_create_rect`](../../docs/core_catalog/bindings/audio.lm2#L33061):**

  ```lm2
  audio\dsp\liquid_dsp\firfilt_crcf_create_rect(input__n)
  ```

  **C implementation:** [firfilt.proto.c:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=en#line-173)

  Source: [liquid.h:3344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3344) · [LMX adapter: audio.lm2:33055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-33055) · [liquid.h:3468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3468) · [LMX adapter: audio.lm2:33055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-33055)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ae87c57234ee91b5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3468 (liquid_dsp: firfilt_crcf_create_rect)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3468) · [LMX adapter: audio.lm2:33055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-33055)

- [`audio\dsp\firfilt_crcf_create_rnyquist`](../../docs/core_catalog/bindings/audio.lm2#L17418)

  Create object from square-root Nyquist prototype. The filter length will be \(2 k m + 1 \) samples long with a delay of \( k m + 1 \) samples.

  **Call shape [`firfilt_crcf_create_rnyquist`](../../docs/core_catalog/bindings/audio.lm2#L17418):**

  ```lm2
  audio\dsp\liquid_dsp\firfilt_crcf_create_rnyquist(input__type input__k input__m input__beta input__mu)
  ```

  **C implementation:** [firfilt.proto.c:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=en#line-126)

  Source: [liquid.h:3322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3322) · [LMX adapter: audio.lm2:17405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17405) · [liquid.h:3468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3468) · [LMX adapter: audio.lm2:17405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17405)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_abcb71cb845ccf26).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3468 (liquid_dsp: firfilt_crcf_create_rnyquist)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3468) · [LMX adapter: audio.lm2:17405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17405)

- [`audio\dsp\firfilt_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L7950)

  Destroy filter object and free all internal memory

  **Call shape [`firfilt_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L7950):**

  ```lm2
  audio\dsp\liquid_dsp\firfilt_crcf_destroy(input__q)
  ```

  **C implementation:** [firfilt.proto.c:311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=en#line-311)

  Source: [liquid.h:3376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3376) · [LMX adapter: audio.lm2:7943](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7943) · [liquid.h:3468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3468) · [LMX adapter: audio.lm2:7943](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7943)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d4b89a6e9b752fb2).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3468 (liquid_dsp: firfilt_crcf_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3468) · [LMX adapter: audio.lm2:7943](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7943)

- [`audio\dsp\firfilt_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L14449)

  Execute vector dot product on the filter's internal buffer and coefficients

  **Call shape [`firfilt_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L14449):**

  ```lm2
  audio\dsp\liquid_dsp\firfilt_crcf_execute(input__q input__y)
  ```

  **C implementation:** [firfilt.proto.c:415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=en#line-415)

  Source: [liquid.h:3411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3411) · [LMX adapter: audio.lm2:14441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14441) · [liquid.h:3468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3468) · [LMX adapter: audio.lm2:14441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14441)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_31f1f37736bf1f6e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3468 (liquid_dsp: firfilt_crcf_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3468) · [LMX adapter: audio.lm2:14441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14441)

- [`audio\dsp\firfilt_crcf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L14482)

  Execute the filter on a block of input samples; in-place operation is permitted (_x and _y may point to the same place in memory)

  **Call shape [`firfilt_crcf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L14482):**

  ```lm2
  audio\dsp\liquid_dsp\firfilt_crcf_execute_block(input__q input__x input__n input__y)
  ```

  **C implementation:** [firfilt.proto.c:449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=en#line-449)

  Source: [liquid.h:3426](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3426) · [LMX adapter: audio.lm2:14469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14469) · [liquid.h:3468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3468) · [LMX adapter: audio.lm2:14469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14469)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f8af1a36a435b6af).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3468 (liquid_dsp: firfilt_crcf_execute_block)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3468) · [LMX adapter: audio.lm2:14469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14469)

- [`audio\dsp\firfilt_crcf_execute_one`](../../docs/core_catalog/bindings/audio.lm2#L14395)

  Execute filter on one sample, equivalent to push() and execute()

  **Call shape [`firfilt_crcf_execute_one`](../../docs/core_catalog/bindings/audio.lm2#L14395):**

  ```lm2
  audio\dsp\liquid_dsp\firfilt_crcf_execute_one(input__q input__x input__y)
  ```

  **C implementation:** [firfilt.proto.c:435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=en#line-435)

  Source: [liquid.h:3418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3418) · [LMX adapter: audio.lm2:14385](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14385) · [liquid.h:3468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3468) · [LMX adapter: audio.lm2:14385](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14385)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1deb7920e29ae084).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3468 (liquid_dsp: firfilt_crcf_execute_one)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3468) · [LMX adapter: audio.lm2:14385](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14385)

- [`audio\dsp\firfilt_crcf_freqresponse`](../../docs/core_catalog/bindings/audio.lm2#L14367)

  Compute complex frequency response of filter object

  **Call shape [`firfilt_crcf_freqresponse`](../../docs/core_catalog/bindings/audio.lm2#L14367):**

  ```lm2
  audio\dsp\liquid_dsp\firfilt_crcf_freqresponse(input__q input__fc input__H)
  ```

  **C implementation:** [firfilt.proto.c:490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=en#line-490)

  Source: [liquid.h:3449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3449) · [LMX adapter: audio.lm2:14357](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14357) · [liquid.h:3468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3468) · [LMX adapter: audio.lm2:14357](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14357)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e705ea77b46756e4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3468 (liquid_dsp: firfilt_crcf_freqresponse)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3468) · [LMX adapter: audio.lm2:14357](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14357)

- [`audio\dsp\firfilt_crcf_get_coefficients`](../../docs/core_catalog/bindings/audio.lm2#L7939)

  Get pointer to coefficients array

  **Call shape [`firfilt_crcf_get_coefficients`](../../docs/core_catalog/bindings/audio.lm2#L7939):**

  ```lm2
  audio\dsp\liquid_dsp\firfilt_crcf_get_coefficients(input__q)
  ```

  **C implementation:** [firfilt.proto.c:472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=en#line-472)

  Source: [liquid.h:3440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3440) · [LMX adapter: audio.lm2:7932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7932) · [liquid.h:3468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3468) · [LMX adapter: audio.lm2:7932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7932)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1ca6e867ed96a5e5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3468 (liquid_dsp: firfilt_crcf_get_coefficients)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3468) · [LMX adapter: audio.lm2:7932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7932)

- [`audio\dsp\firfilt_crcf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L7975)

  Get length of filter object (number of internal coefficients)

  **Call shape [`firfilt_crcf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L7975):**

  ```lm2
  audio\dsp\liquid_dsp\firfilt_crcf_get_length(input__q)
  ```

  **C implementation:** [firfilt.proto.c:466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=en#line-466)

  Source: [liquid.h:3437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3437) · [LMX adapter: audio.lm2:7968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7968) · [liquid.h:3468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3468) · [LMX adapter: audio.lm2:7968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7968)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6969a3709afef45f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3468 (liquid_dsp: firfilt_crcf_get_length)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3468) · [LMX adapter: audio.lm2:7968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7968)

- [`audio\dsp\firfilt_crcf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L14420)

  Get output scaling for filter

  **Call shape [`firfilt_crcf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L14420):**

  ```lm2
  audio\dsp\liquid_dsp\firfilt_crcf_get_scale(input__q input__scale)
  ```

  **C implementation:** [firfilt.proto.c:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=en#line-357)

  Source: [liquid.h:3391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3391) · [LMX adapter: audio.lm2:14412](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14412) · [liquid.h:3468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3468) · [LMX adapter: audio.lm2:14412](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14412)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6b81b7b5ad8a15da).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3468 (liquid_dsp: firfilt_crcf_get_scale)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3468) · [LMX adapter: audio.lm2:14412](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14412)

- [`audio\dsp\firfilt_crcf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L14340)

  Compute and return group delay of filter object

  **Call shape [`firfilt_crcf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L14340):**

  ```lm2
  audio\dsp\liquid_dsp\firfilt_crcf_groupdelay(input__q input__fc)
  ```

  **C implementation:** [firfilt.proto.c:510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=en#line-510)

  Source: [liquid.h:3457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3457) · [LMX adapter: audio.lm2:14332](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14332) · [liquid.h:3468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3468) · [LMX adapter: audio.lm2:14332](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14332)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5f680e9d9232a6da).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3468 (liquid_dsp: firfilt_crcf_groupdelay)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3468) · [LMX adapter: audio.lm2:14332](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14332)

- [`audio\dsp\firfilt_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L7957)

  Print filter object information to stdout

  **Call shape [`firfilt_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L7957):**

  ```lm2
  audio\dsp\liquid_dsp\firfilt_crcf_print(input__q)
  ```

  **C implementation:** [firfilt.proto.c:339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=en#line-339)

  Source: [liquid.h:3382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3382) · [LMX adapter: audio.lm2:7943](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7943) · [liquid.h:3468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3468) · [LMX adapter: audio.lm2:7943](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7943)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d5c78b4d87f06e44).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3468 (liquid_dsp: firfilt_crcf_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3468) · [LMX adapter: audio.lm2:7943](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7943)

- [`audio\dsp\firfilt_crcf_push`](../../docs/core_catalog/bindings/audio.lm2#L14380)

  Push sample into filter object's internal buffer

  **Call shape [`firfilt_crcf_push`](../../docs/core_catalog/bindings/audio.lm2#L14380):**

  ```lm2
  audio\dsp\liquid_dsp\firfilt_crcf_push(input__q input__x)
  ```

  **C implementation:** [firfilt.proto.c:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=en#line-367)

  Source: [liquid.h:3397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3397) · [LMX adapter: audio.lm2:14372](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14372) · [liquid.h:3468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3468) · [LMX adapter: audio.lm2:14372](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14372)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_54da3da42d22b1c2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3468 (liquid_dsp: firfilt_crcf_push)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3468) · [LMX adapter: audio.lm2:14372](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14372)

- [`audio\dsp\firfilt_crcf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L14436)

  Re-create filter object of potentially a different length with different coefficients. If the length of the filter does not change, not memory reallocation is invoked.

  **Call shape [`firfilt_crcf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L14436):**

  ```lm2
  audio\dsp\liquid_dsp\firfilt_crcf_recreate(input__q input__h input__n)
  ```

  **C implementation:** [firfilt.proto.c:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=en#line-248)

  Source: [liquid.h:3363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3363) · [LMX adapter: audio.lm2:14425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14425) · [liquid.h:3468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3468) · [LMX adapter: audio.lm2:14425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14425)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6c273045bd2362a6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3468 (liquid_dsp: firfilt_crcf_recreate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3468) · [LMX adapter: audio.lm2:14425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14425)

- [`audio\dsp\firfilt_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L7964)

  Reset filter object's internal buffer

  **Call shape [`firfilt_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L7964):**

  ```lm2
  audio\dsp\liquid_dsp\firfilt_crcf_reset(input__q)
  ```

  **C implementation:** [firfilt.proto.c:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=en#line-325)

  Source: [liquid.h:3379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3379) · [LMX adapter: audio.lm2:7943](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7943) · [liquid.h:3468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3468) · [LMX adapter: audio.lm2:7943](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7943)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f99497e310d1372b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3468 (liquid_dsp: firfilt_crcf_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3468) · [LMX adapter: audio.lm2:7943](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7943)

- [`audio\dsp\firfilt_crcf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L14352)

  Set output scaling for filter

  **Call shape [`firfilt_crcf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L14352):**

  ```lm2
  audio\dsp\liquid_dsp\firfilt_crcf_set_scale(input__q input__scale)
  ```

  **C implementation:** [firfilt.proto.c:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=en#line-349)

  Source: [liquid.h:3385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3385) · [LMX adapter: audio.lm2:14344](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14344) · [liquid.h:3468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3468) · [LMX adapter: audio.lm2:14344](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14344)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a77e8071899e0edb).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3468 (liquid_dsp: firfilt_crcf_set_scale)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3468) · [LMX adapter: audio.lm2:14344](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14344)

- [`audio\dsp\firfilt_crcf_write`](../../docs/core_catalog/bindings/audio.lm2#L14464)

  Write block of samples into filter object's internal buffer

  **Call shape [`firfilt_crcf_write`](../../docs/core_catalog/bindings/audio.lm2#L14464):**

  ```lm2
  audio\dsp\liquid_dsp\firfilt_crcf_write(input__q input__x input__n)
  ```

  **C implementation:** [firfilt.proto.c:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=en#line-393)

  Source: [liquid.h:3403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3403) · [LMX adapter: audio.lm2:14454](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14454) · [liquid.h:3468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3468) · [LMX adapter: audio.lm2:14454](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14454)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ed947e657e30d5fd).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3468 (liquid_dsp: firfilt_crcf_write)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3468) · [LMX adapter: audio.lm2:14454](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14454)

- [`audio\dsp\firfilt_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L7999)

  Copy object including all internal objects and state

  **Call shape [`firfilt_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L7999):**

  ```lm2
  audio\dsp\liquid_dsp\firfilt_rrrf_copy(input__q)
  ```

  **C implementation:** [firfilt.proto.c:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=en#line-284)

  Source: [liquid.h:3373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3373) · [LMX adapter: audio.lm2:7992](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7992) · [liquid.h:3463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3463) · [LMX adapter: audio.lm2:7992](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7992)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_62f0e846efce7d40).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3463 (liquid_dsp: firfilt_rrrf_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3463) · [LMX adapter: audio.lm2:7992](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7992)

- [`audio\dsp\firfilt_rrrf_copy_coefficients`](../../docs/core_catalog/bindings/audio.lm2#L14562)

  Copy internal coefficients to external buffer

  **Call shape [`firfilt_rrrf_copy_coefficients`](../../docs/core_catalog/bindings/audio.lm2#L14562):**

  ```lm2
  audio\dsp\liquid_dsp\firfilt_rrrf_copy_coefficients(input__q input__h)
  ```

  **C implementation:** [firfilt.proto.c:478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=en#line-478)

  Source: [liquid.h:3443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3443) · [LMX adapter: audio.lm2:14554](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14554) · [liquid.h:3463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3463) · [LMX adapter: audio.lm2:14554](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14554)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a0f48a7ee31fa9e0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3463 (liquid_dsp: firfilt_rrrf_copy_coefficients)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3463) · [LMX adapter: audio.lm2:14554](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14554)

- [`audio\dsp\firfilt_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L20789)

  Create a finite impulse response filter (firfilt) object by directly specifying the filter coefficients in an array

  **Call shape [`firfilt_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L20789):**

  ```lm2
  audio\dsp\liquid_dsp\firfilt_rrrf_create(input__h input__n)
  ```

  **C implementation:** [firfilt.proto.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=en#line-56)

  Source: [liquid.h:3305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3305) · [LMX adapter: audio.lm2:20780](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20780) · [liquid.h:3463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3463) · [LMX adapter: audio.lm2:20780](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20780)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_79e3273d25fb9595).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3463 (liquid_dsp: firfilt_rrrf_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3463) · [LMX adapter: audio.lm2:20780](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20780)

- [`audio\dsp\firfilt_rrrf_create_dc_blocker`](../../docs/core_catalog/bindings/audio.lm2#L25768)

  Create DC blocking filter from prototype

  **Call shape [`firfilt_rrrf_create_dc_blocker`](../../docs/core_catalog/bindings/audio.lm2#L25768):**

  ```lm2
  audio\dsp\liquid_dsp\firfilt_rrrf_create_dc_blocker(input__m input__as)
  ```

  **C implementation:** [firfilt.proto.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=en#line-195)

  Source: [liquid.h:3349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3349) · [LMX adapter: audio.lm2:25760](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25760) · [liquid.h:3463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3463) · [LMX adapter: audio.lm2:25760](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25760)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6c4bde4e57ed8872).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3463 (liquid_dsp: firfilt_rrrf_create_dc_blocker)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3463) · [LMX adapter: audio.lm2:25760](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25760)

- [`audio\dsp\firfilt_rrrf_create_firdespm`](../../docs/core_catalog/bindings/audio.lm2#L25882)

  Create object from Parks-McClellan algorithm prototype

  **Call shape [`firfilt_rrrf_create_firdespm`](../../docs/core_catalog/bindings/audio.lm2#L25882):**

  ```lm2
  audio\dsp\liquid_dsp\firfilt_rrrf_create_firdespm(input__h_len input__fc input__as)
  ```

  **C implementation:** [firfilt.proto.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=en#line-152)

  Source: [liquid.h:3336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3336) · [LMX adapter: audio.lm2:25873](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25873) · [liquid.h:3463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3463) · [LMX adapter: audio.lm2:25873](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25873)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_29188dff2e06c2ea).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3463 (liquid_dsp: firfilt_rrrf_create_firdespm)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3463) · [LMX adapter: audio.lm2:25873](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25873)

- [`audio\dsp\firfilt_rrrf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L26031)

  Create object using Kaiser-Bessel windowed sinc method

  **Call shape [`firfilt_rrrf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L26031):**

  ```lm2
  audio\dsp\liquid_dsp\firfilt_rrrf_create_kaiser(input__n input__fc input__as input__mu)
  ```

  **C implementation:** [firfilt.proto.c:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=en#line-99)

  Source: [liquid.h:3312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3312) · [LMX adapter: audio.lm2:26021](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26021) · [liquid.h:3463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3463) · [LMX adapter: audio.lm2:26021](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26021)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_55e43ed222a5fc0a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3463 (liquid_dsp: firfilt_rrrf_create_kaiser)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3463) · [LMX adapter: audio.lm2:26021](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26021)

- [`audio\dsp\firfilt_rrrf_create_notch`](../../docs/core_catalog/bindings/audio.lm2#L25921)

  Create notch filter from prototype

  **Call shape [`firfilt_rrrf_create_notch`](../../docs/core_catalog/bindings/audio.lm2#L25921):**

  ```lm2
  audio\dsp\liquid_dsp\firfilt_rrrf_create_notch(input__m input__as input__f0)
  ```

  **C implementation:** [firfilt.proto.c:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=en#line-215)

  Source: [liquid.h:3355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3355) · [LMX adapter: audio.lm2:25912](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25912) · [liquid.h:3463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3463) · [LMX adapter: audio.lm2:25912](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25912)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_bd56c51ea8f6a13a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3463 (liquid_dsp: firfilt_rrrf_create_notch)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3463) · [LMX adapter: audio.lm2:25912](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25912)

- [`audio\dsp\firfilt_rrrf_create_rect`](../../docs/core_catalog/bindings/audio.lm2#L33071)

  Create rectangular filter prototype; that is \( \vec{h} = \{ 1, 1, 1, \ldots 1 \} \)

  **Call shape [`firfilt_rrrf_create_rect`](../../docs/core_catalog/bindings/audio.lm2#L33071):**

  ```lm2
  audio\dsp\liquid_dsp\firfilt_rrrf_create_rect(input__n)
  ```

  **C implementation:** [firfilt.proto.c:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=en#line-173)

  Source: [liquid.h:3344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3344) · [LMX adapter: audio.lm2:33065](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-33065) · [liquid.h:3463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3463) · [LMX adapter: audio.lm2:33065](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-33065)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b5bcc27b6f4ca435).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3463 (liquid_dsp: firfilt_rrrf_create_rect)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3463) · [LMX adapter: audio.lm2:33065](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-33065)

- [`audio\dsp\firfilt_rrrf_create_rnyquist`](../../docs/core_catalog/bindings/audio.lm2#L17435)

  Create object from square-root Nyquist prototype. The filter length will be \(2 k m + 1 \) samples long with a delay of \( k m + 1 \) samples.

  **Call shape [`firfilt_rrrf_create_rnyquist`](../../docs/core_catalog/bindings/audio.lm2#L17435):**

  ```lm2
  audio\dsp\liquid_dsp\firfilt_rrrf_create_rnyquist(input__type input__k input__m input__beta input__mu)
  ```

  **C implementation:** [firfilt.proto.c:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=en#line-126)

  Source: [liquid.h:3322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3322) · [LMX adapter: audio.lm2:17422](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17422) · [liquid.h:3463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3463) · [LMX adapter: audio.lm2:17422](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17422)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_82f130d75afe61ee).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3463 (liquid_dsp: firfilt_rrrf_create_rnyquist)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3463) · [LMX adapter: audio.lm2:17422](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17422)

- [`audio\dsp\firfilt_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L8021)

  Destroy filter object and free all internal memory

  **Call shape [`firfilt_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L8021):**

  ```lm2
  audio\dsp\liquid_dsp\firfilt_rrrf_destroy(input__q)
  ```

  **C implementation:** [firfilt.proto.c:311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=en#line-311)

  Source: [liquid.h:3376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3376) · [LMX adapter: audio.lm2:8014](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8014) · [liquid.h:3463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3463) · [LMX adapter: audio.lm2:8014](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8014)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_df1de0992401c170).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3463 (liquid_dsp: firfilt_rrrf_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3463) · [LMX adapter: audio.lm2:8014](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8014)

- [`audio\dsp\firfilt_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L14586)

  Execute vector dot product on the filter's internal buffer and coefficients

  **Call shape [`firfilt_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L14586):**

  ```lm2
  audio\dsp\liquid_dsp\firfilt_rrrf_execute(input__q input__y)
  ```

  **C implementation:** [firfilt.proto.c:415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=en#line-415)

  Source: [liquid.h:3411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3411) · [LMX adapter: audio.lm2:14578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14578) · [liquid.h:3463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3463) · [LMX adapter: audio.lm2:14578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14578)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c6e5e8be771fc922).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3463 (liquid_dsp: firfilt_rrrf_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3463) · [LMX adapter: audio.lm2:14578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14578)

- [`audio\dsp\firfilt_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L14634)

  Execute the filter on a block of input samples; in-place operation is permitted (_x and _y may point to the same place in memory)

  **Call shape [`firfilt_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L14634):**

  ```lm2
  audio\dsp\liquid_dsp\firfilt_rrrf_execute_block(input__q input__x input__n input__y)
  ```

  **C implementation:** [firfilt.proto.c:449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=en#line-449)

  Source: [liquid.h:3426](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3426) · [LMX adapter: audio.lm2:14621](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14621) · [liquid.h:3463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3463) · [LMX adapter: audio.lm2:14621](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14621)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_905bbbde8d50c675).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3463 (liquid_dsp: firfilt_rrrf_execute_block)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3463) · [LMX adapter: audio.lm2:14621](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14621)

- [`audio\dsp\firfilt_rrrf_execute_one`](../../docs/core_catalog/bindings/audio.lm2#L14534)

  Execute filter on one sample, equivalent to push() and execute()

  **Call shape [`firfilt_rrrf_execute_one`](../../docs/core_catalog/bindings/audio.lm2#L14534):**

  ```lm2
  audio\dsp\liquid_dsp\firfilt_rrrf_execute_one(input__q input__x input__y)
  ```

  **C implementation:** [firfilt.proto.c:435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=en#line-435)

  Source: [liquid.h:3418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3418) · [LMX adapter: audio.lm2:14524](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14524) · [liquid.h:3463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3463) · [LMX adapter: audio.lm2:14524](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14524)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_fe9eed2abab2740b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3463 (liquid_dsp: firfilt_rrrf_execute_one)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3463) · [LMX adapter: audio.lm2:14524](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14524)

- [`audio\dsp\firfilt_rrrf_freqresponse`](../../docs/core_catalog/bindings/audio.lm2#L14549)

  Compute complex frequency response of filter object

  **Call shape [`firfilt_rrrf_freqresponse`](../../docs/core_catalog/bindings/audio.lm2#L14549):**

  ```lm2
  audio\dsp\liquid_dsp\firfilt_rrrf_freqresponse(input__q input__fc input__H)
  ```

  **C implementation:** [firfilt.proto.c:490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=en#line-490)

  Source: [liquid.h:3449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3449) · [LMX adapter: audio.lm2:14539](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14539) · [liquid.h:3463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3463) · [LMX adapter: audio.lm2:14539](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14539)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3e4d5eb91ae33efa).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3463 (liquid_dsp: firfilt_rrrf_freqresponse)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3463) · [LMX adapter: audio.lm2:14539](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14539)

- [`audio\dsp\firfilt_rrrf_get_coefficients`](../../docs/core_catalog/bindings/audio.lm2#L8010)

  Get pointer to coefficients array

  **Call shape [`firfilt_rrrf_get_coefficients`](../../docs/core_catalog/bindings/audio.lm2#L8010):**

  ```lm2
  audio\dsp\liquid_dsp\firfilt_rrrf_get_coefficients(input__q)
  ```

  **C implementation:** [firfilt.proto.c:472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=en#line-472)

  Source: [liquid.h:3440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3440) · [LMX adapter: audio.lm2:8003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8003) · [liquid.h:3463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3463) · [LMX adapter: audio.lm2:8003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8003)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2d2ce0cd69abe897).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3463 (liquid_dsp: firfilt_rrrf_get_coefficients)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3463) · [LMX adapter: audio.lm2:8003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8003)

- [`audio\dsp\firfilt_rrrf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L8046)

  Get length of filter object (number of internal coefficients)

  **Call shape [`firfilt_rrrf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L8046):**

  ```lm2
  audio\dsp\liquid_dsp\firfilt_rrrf_get_length(input__q)
  ```

  **C implementation:** [firfilt.proto.c:466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=en#line-466)

  Source: [liquid.h:3437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3437) · [LMX adapter: audio.lm2:8039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8039) · [liquid.h:3463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3463) · [LMX adapter: audio.lm2:8039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8039)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f7a5a2e135e5b594).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3463 (liquid_dsp: firfilt_rrrf_get_length)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3463) · [LMX adapter: audio.lm2:8039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8039)

- [`audio\dsp\firfilt_rrrf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L14574)

  Get output scaling for filter

  **Call shape [`firfilt_rrrf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L14574):**

  ```lm2
  audio\dsp\liquid_dsp\firfilt_rrrf_get_scale(input__q input__scale)
  ```

  **C implementation:** [firfilt.proto.c:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=en#line-357)

  Source: [liquid.h:3391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3391) · [LMX adapter: audio.lm2:14566](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14566) · [liquid.h:3463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3463) · [LMX adapter: audio.lm2:14566](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14566)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_565ec4a5f25a8d3f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3463 (liquid_dsp: firfilt_rrrf_get_scale)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3463) · [LMX adapter: audio.lm2:14566](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14566)

- [`audio\dsp\firfilt_rrrf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L14495)

  Compute and return group delay of filter object

  **Call shape [`firfilt_rrrf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L14495):**

  ```lm2
  audio\dsp\liquid_dsp\firfilt_rrrf_groupdelay(input__q input__fc)
  ```

  **C implementation:** [firfilt.proto.c:510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=en#line-510)

  Source: [liquid.h:3457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3457) · [LMX adapter: audio.lm2:14487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14487) · [liquid.h:3463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3463) · [LMX adapter: audio.lm2:14487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14487)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_cf11060da82d4ad9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3463 (liquid_dsp: firfilt_rrrf_groupdelay)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3463) · [LMX adapter: audio.lm2:14487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14487)

- [`audio\dsp\firfilt_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L8028)

  Print filter object information to stdout

  **Call shape [`firfilt_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L8028):**

  ```lm2
  audio\dsp\liquid_dsp\firfilt_rrrf_print(input__q)
  ```

  **C implementation:** [firfilt.proto.c:339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=en#line-339)

  Source: [liquid.h:3382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3382) · [LMX adapter: audio.lm2:8014](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8014) · [liquid.h:3463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3463) · [LMX adapter: audio.lm2:8014](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8014)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_85c029c83ecba1ab).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3463 (liquid_dsp: firfilt_rrrf_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3463) · [LMX adapter: audio.lm2:8014](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8014)

- [`audio\dsp\firfilt_rrrf_push`](../../docs/core_catalog/bindings/audio.lm2#L14519)

  Push sample into filter object's internal buffer

  **Call shape [`firfilt_rrrf_push`](../../docs/core_catalog/bindings/audio.lm2#L14519):**

  ```lm2
  audio\dsp\liquid_dsp\firfilt_rrrf_push(input__q input__x)
  ```

  **C implementation:** [firfilt.proto.c:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=en#line-367)

  Source: [liquid.h:3397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3397) · [LMX adapter: audio.lm2:14511](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14511) · [liquid.h:3463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3463) · [LMX adapter: audio.lm2:14511](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14511)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0f32362c67332295).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3463 (liquid_dsp: firfilt_rrrf_push)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3463) · [LMX adapter: audio.lm2:14511](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14511)

- [`audio\dsp\firfilt_rrrf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L14602)

  Re-create filter object of potentially a different length with different coefficients. If the length of the filter does not change, not memory reallocation is invoked.

  **Call shape [`firfilt_rrrf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L14602):**

  ```lm2
  audio\dsp\liquid_dsp\firfilt_rrrf_recreate(input__q input__h input__n)
  ```

  **C implementation:** [firfilt.proto.c:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=en#line-248)

  Source: [liquid.h:3363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3363) · [LMX adapter: audio.lm2:14591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14591) · [liquid.h:3463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3463) · [LMX adapter: audio.lm2:14591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14591)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_8ab9c3a980fb247b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3463 (liquid_dsp: firfilt_rrrf_recreate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3463) · [LMX adapter: audio.lm2:14591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14591)

- [`audio\dsp\firfilt_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L8035)

  Reset filter object's internal buffer

  **Call shape [`firfilt_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L8035):**

  ```lm2
  audio\dsp\liquid_dsp\firfilt_rrrf_reset(input__q)
  ```

  **C implementation:** [firfilt.proto.c:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=en#line-325)

  Source: [liquid.h:3379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3379) · [LMX adapter: audio.lm2:8014](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8014) · [liquid.h:3463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3463) · [LMX adapter: audio.lm2:8014](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8014)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_8a58b4d614be3f7b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3463 (liquid_dsp: firfilt_rrrf_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3463) · [LMX adapter: audio.lm2:8014](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8014)

- [`audio\dsp\firfilt_rrrf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L14507)

  Set output scaling for filter

  **Call shape [`firfilt_rrrf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L14507):**

  ```lm2
  audio\dsp\liquid_dsp\firfilt_rrrf_set_scale(input__q input__scale)
  ```

  **C implementation:** [firfilt.proto.c:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=en#line-349)

  Source: [liquid.h:3385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3385) · [LMX adapter: audio.lm2:14499](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14499) · [liquid.h:3463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3463) · [LMX adapter: audio.lm2:14499](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14499)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_cd88b47facc6916f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3463 (liquid_dsp: firfilt_rrrf_set_scale)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3463) · [LMX adapter: audio.lm2:14499](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14499)

- [`audio\dsp\firfilt_rrrf_write`](../../docs/core_catalog/bindings/audio.lm2#L14616)

  Write block of samples into filter object's internal buffer

  **Call shape [`firfilt_rrrf_write`](../../docs/core_catalog/bindings/audio.lm2#L14616):**

  ```lm2
  audio\dsp\liquid_dsp\firfilt_rrrf_write(input__q input__x input__n)
  ```

  **C implementation:** [firfilt.proto.c:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirfilt.proto.c&lang=en#line-393)

  Source: [liquid.h:3403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3403) · [LMX adapter: audio.lm2:14606](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14606) · [liquid.h:3463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3463) · [LMX adapter: audio.lm2:14606](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14606)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5f1fe5c42e0e0367).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3463 (liquid_dsp: firfilt_rrrf_write)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3463) · [LMX adapter: audio.lm2:14606](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14606)

<a id="family-dsp-hilbert"></a>
### Hilbert transforms

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_x`, `_y`, `_n` | Hilbert decimator: `2×_n` real input samples → `_n` complex outputs. Interpolator: `_n` complex inputs → `2×_n` real outputs. |
| `_y0`, `_y1` | Two real `c2r` outputs retaining the lower and upper sidebands. |
| `_m`, `_as` | FIR semi-length or IIR prototype type; attenuation/ripple are in dB. |

- [`audio\dsp\firhilbf_c2r_execute`](../../docs/core_catalog/bindings/audio.lm2#L14680)

  Execute Hilbert transform (complex to real)

  **Call shape [`firhilbf_c2r_execute`](../../docs/core_catalog/bindings/audio.lm2#L14680):**

  ```lm2
  audio\dsp\liquid_dsp\firhilbf_c2r_execute(input__q input__x input__y0 input__y1)
  ```

  **C implementation:** [firhilb.proto.c:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirhilb.proto.c&lang=en#line-229)

  Source: [liquid.h:3629](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3629) · [LMX adapter: audio.lm2:14669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14669) · [liquid.h:3677](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3677) · [LMX adapter: audio.lm2:14669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14669)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ee124e5905b73827).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3677 (liquid_dsp: firhilbf_c2r_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3677) · [LMX adapter: audio.lm2:14669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14669)

- [`audio\dsp\firhilbf_copy`](../../docs/core_catalog/bindings/audio.lm2#L8069)

  Copy object including all internal objects and state

  **Call shape [`firhilbf_copy`](../../docs/core_catalog/bindings/audio.lm2#L8069):**

  ```lm2
  audio\dsp\liquid_dsp\firhilbf_copy(input__q)
  ```

  <a id="worked-capi_557ff2f26e303421"></a>
  **LMX example · `firhilbf_copy`**

  Collect the inputs of `firhilbf_copy` in one method description.

  ```lm2
  ReadFirhilbfCopy:
      audio\dsp\liquid_dsp\firhilbf: _q
      return: audio\dsp\liquid_dsp\firhilbf
      run:
          return: audio\dsp\liquid_dsp\firhilbf_copy(_q)
  ```

  Calling `run` yields a `firhilbf` value that another method of the same input type can receive.

  **C implementation:** [firhilb.proto.c:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirhilb.proto.c&lang=en#line-111)

  Source: [liquid.h:3608](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3608) · [LMX adapter: audio.lm2:8063](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8063) · [liquid.h:3677](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3677) · [LMX adapter: audio.lm2:8063](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8063)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_557ff2f26e303421).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3677 (liquid_dsp: firhilbf_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3677) · [LMX adapter: audio.lm2:8063](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8063)

- [`audio\dsp\firhilbf_create`](../../docs/core_catalog/bindings/audio.lm2#L25782)

  Create a firhilb object with a particular filter semi-length and desired stop-band attenuation. Internally the object designs a half-band filter based on applying a Kaiser-Bessel window to a sinc function to guarantee zeros at all off-center odd indexed samples.

  **Call shape [`firhilbf_create`](../../docs/core_catalog/bindings/audio.lm2#L25782):**

  ```lm2
  audio\dsp\liquid_dsp\firhilbf_create(input__m input__as)
  ```

  **C implementation:** [firhilb.proto.c:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirhilb.proto.c&lang=en#line-60)

  Source: [liquid.h:3598](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3598) · [LMX adapter: audio.lm2:25772](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25772) · [liquid.h:3677](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3677) · [LMX adapter: audio.lm2:25772](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25772)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_85437751c9e1d940).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3677 (liquid_dsp: firhilbf_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3677) · [LMX adapter: audio.lm2:25772](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25772)

- [`audio\dsp\firhilbf_decim_execute`](../../docs/core_catalog/bindings/audio.lm2#L14695)

  Execute Hilbert transform decimator (real to complex)

  **Call shape [`firhilbf_decim_execute`](../../docs/core_catalog/bindings/audio.lm2#L14695):**

  ```lm2
  audio\dsp\liquid_dsp\firhilbf_decim_execute(input__q input__x input__y)
  ```

  **C implementation:** [firhilb.proto.c:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirhilb.proto.c&lang=en#line-275)

  Source: [liquid.h:3639](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3639) · [LMX adapter: audio.lm2:14685](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14685) · [liquid.h:3677](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3677) · [LMX adapter: audio.lm2:14685](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14685)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1ebf094e6f062891).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3677 (liquid_dsp: firhilbf_decim_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3677) · [LMX adapter: audio.lm2:14685](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14685)

- [`audio\dsp\firhilbf_decim_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L14712)

  Execute Hilbert transform decimator (real to complex) on a block of samples

  **Call shape [`firhilbf_decim_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L14712):**

  ```lm2
  audio\dsp\liquid_dsp\firhilbf_decim_execute_block(input__q input__x input__n input__y)
  ```

  **C implementation:** [firhilb.proto.c:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirhilb.proto.c&lang=en#line-307)

  Source: [liquid.h:3647](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3647) · [LMX adapter: audio.lm2:14700](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14700) · [liquid.h:3677](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3677) · [LMX adapter: audio.lm2:14700](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14700)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0bc22e1637b78f87).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3677 (liquid_dsp: firhilbf_decim_execute_block)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3677) · [LMX adapter: audio.lm2:14700](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14700)

- [`audio\dsp\firhilbf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L8079)

  Destroy finite impulse response Hilbert transform, freeing all internally-allocated memory and objects.

  **Call shape [`firhilbf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L8079):**

  ```lm2
  audio\dsp\liquid_dsp\firhilbf_destroy(input__q)
  ```

  **C implementation:** [firhilb.proto.c:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirhilb.proto.c&lang=en#line-136)

  Source: [liquid.h:3611](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3611) · [LMX adapter: audio.lm2:8073](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8073) · [liquid.h:3677](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3677) · [LMX adapter: audio.lm2:8073](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8073)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d557ad81326f707a).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3677 (liquid_dsp: firhilbf_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3677) · [LMX adapter: audio.lm2:8073](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8073)

- [`audio\dsp\firhilbf_interp_execute`](../../docs/core_catalog/bindings/audio.lm2#L14664)

  Execute Hilbert transform interpolator (real to complex)

  **Call shape [`firhilbf_interp_execute`](../../docs/core_catalog/bindings/audio.lm2#L14664):**

  ```lm2
  audio\dsp\liquid_dsp\firhilbf_interp_execute(input__q input__x input__y)
  ```

  **C implementation:** [firhilb.proto.c:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirhilb.proto.c&lang=en#line-324)

  Source: [liquid.h:3658](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3658) · [LMX adapter: audio.lm2:14654](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14654) · [liquid.h:3677](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3677) · [LMX adapter: audio.lm2:14654](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14654)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_03136347b6782b82).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3677 (liquid_dsp: firhilbf_interp_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3677) · [LMX adapter: audio.lm2:14654](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14654)

- [`audio\dsp\firhilbf_interp_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L14729)

  Execute Hilbert transform interpolator (complex to real) on a block of samples

  **Call shape [`firhilbf_interp_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L14729):**

  ```lm2
  audio\dsp\liquid_dsp\firhilbf_interp_execute_block(input__q input__x input__n input__y)
  ```

  **C implementation:** [firhilb.proto.c:354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirhilb.proto.c&lang=en#line-354)

  Source: [liquid.h:3666](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3666) · [LMX adapter: audio.lm2:14717](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14717) · [liquid.h:3677](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3677) · [LMX adapter: audio.lm2:14717](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14717)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_13b82574f0e2a6b2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3677 (liquid_dsp: firhilbf_interp_execute_block)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3677) · [LMX adapter: audio.lm2:14717](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14717)

- [`audio\dsp\firhilbf_print`](../../docs/core_catalog/bindings/audio.lm2#L8085)

  Print firhilb object internals to stdout

  **Call shape [`firhilbf_print`](../../docs/core_catalog/bindings/audio.lm2#L8085):**

  ```lm2
  audio\dsp\liquid_dsp\firhilbf_print(input__q)
  ```

  **C implementation:** [firhilb.proto.c:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirhilb.proto.c&lang=en#line-158)

  Source: [liquid.h:3615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3615) · [LMX adapter: audio.lm2:8073](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8073) · [liquid.h:3677](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3677) · [LMX adapter: audio.lm2:8073](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8073)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_8f4b14574955bfd0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3677 (liquid_dsp: firhilbf_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3677) · [LMX adapter: audio.lm2:8073](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8073)

- [`audio\dsp\firhilbf_r2c_execute`](../../docs/core_catalog/bindings/audio.lm2#L14649)

  Execute Hilbert transform (real to complex)

  **Call shape [`firhilbf_r2c_execute`](../../docs/core_catalog/bindings/audio.lm2#L14649):**

  ```lm2
  audio\dsp\liquid_dsp\firhilbf_r2c_execute(input__q input__x input__y)
  ```

  **C implementation:** [firhilb.proto.c:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirhilb.proto.c&lang=en#line-182)

  Source: [liquid.h:3621](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3621) · [LMX adapter: audio.lm2:14639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14639) · [liquid.h:3677](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3677) · [LMX adapter: audio.lm2:14639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14639)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f78b6dc218f278a3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3677 (liquid_dsp: firhilbf_r2c_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3677) · [LMX adapter: audio.lm2:14639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14639)

- [`audio\dsp\firhilbf_reset`](../../docs/core_catalog/bindings/audio.lm2#L8091)

  Reset firhilb object internal state

  **Call shape [`firhilbf_reset`](../../docs/core_catalog/bindings/audio.lm2#L8091):**

  ```lm2
  audio\dsp\liquid_dsp\firhilbf_reset(input__q)
  ```

  **C implementation:** [firhilb.proto.c:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirhilb.proto.c&lang=en#line-165)

  Source: [liquid.h:3618](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3618) · [LMX adapter: audio.lm2:8073](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8073) · [liquid.h:3677](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3677) · [LMX adapter: audio.lm2:8073](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8073)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1e5f85a4b7c3471e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3677 (liquid_dsp: firhilbf_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3677) · [LMX adapter: audio.lm2:8073](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8073)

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

- [`audio\dsp\firinterp_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L8114)

  Copy object including all internal objects and state

  **Call shape [`firinterp_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L8114):**

  ```lm2
  audio\dsp\liquid_dsp\firinterp_cccf_copy(input__q)
  ```

  **C implementation:** [firinterp.proto.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirinterp.proto.c&lang=en#line-187)

  Source: [liquid.h:4353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4353) · [LMX adapter: audio.lm2:8108](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8108) · [liquid.h:4420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4420) · [LMX adapter: audio.lm2:8108](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8108)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_50ca09588bce9136).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4420 (liquid_dsp: firinterp_cccf_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4420) · [LMX adapter: audio.lm2:8108](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8108)

- [`audio\dsp\firinterp_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L26921)

  Create interpolator from external coefficients. Internally the interpolator creates a polyphase filter bank to efficiently realize resampling of the input signal. If the input filter length is not a multiple of the interpolation factor \(M\), the object internally pads the coefficients with zeros to compensate.

  **Call shape [`firinterp_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L26921):**

  ```lm2
  audio\dsp\liquid_dsp\firinterp_cccf_create(input__interp input__h input__h_len)
  ```

  **C implementation:** [firinterp.proto.c:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirinterp.proto.c&lang=en#line-41)

  Source: [liquid.h:4309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4309) · [LMX adapter: audio.lm2:26909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26909) · [liquid.h:4420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4420) · [LMX adapter: audio.lm2:26909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26909)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_cfd7129cd59d4d0c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4420 (liquid_dsp: firinterp_cccf_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4420) · [LMX adapter: audio.lm2:26909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26909)

- [`audio\dsp\firinterp_cccf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L27125)

  Create interpolator from filter prototype prototype (Kaiser-Bessel windowed-sinc function)

  **Call shape [`firinterp_cccf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L27125):**

  ```lm2
  audio\dsp\liquid_dsp\firinterp_cccf_create_kaiser(input__interp input__m input__as)
  ```

  **C implementation:** [firinterp.proto.c:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirinterp.proto.c&lang=en#line-81)

  Source: [liquid.h:4322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4322) · [LMX adapter: audio.lm2:27116](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27116) · [liquid.h:4420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4420) · [LMX adapter: audio.lm2:27116](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27116)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ae0f9f3b5e3e8a9a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4420 (liquid_dsp: firinterp_cccf_create_kaiser)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4420) · [LMX adapter: audio.lm2:27116](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27116)

- [`audio\dsp\firinterp_cccf_create_linear`](../../docs/core_catalog/bindings/audio.lm2#L32846)

  Create linear interpolator object

  **Call shape [`firinterp_cccf_create_linear`](../../docs/core_catalog/bindings/audio.lm2#L32846):**

  ```lm2
  audio\dsp\liquid_dsp\firinterp_cccf_create_linear(input__interp)
  ```

  **C implementation:** [firinterp.proto.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirinterp.proto.c&lang=en#line-148)

  Source: [liquid.h:4343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4343) · [LMX adapter: audio.lm2:32840](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32840) · [liquid.h:4420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4420) · [LMX adapter: audio.lm2:32840](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32840)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_12e44c5b8e43cdf8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4420 (liquid_dsp: firinterp_cccf_create_linear)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4420) · [LMX adapter: audio.lm2:32840](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32840)

- [`audio\dsp\firinterp_cccf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L17316)

  Create interpolator object from filter prototype

  **Call shape [`firinterp_cccf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L17316):**

  ```lm2
  audio\dsp\liquid_dsp\firinterp_cccf_create_prototype(input__type input__interp input__m input__beta input__dt)
  ```

  **C implementation:** [firinterp.proto.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirinterp.proto.c&lang=en#line-115)

  Source: [liquid.h:4331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4331) · [LMX adapter: audio.lm2:17304](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17304) · [liquid.h:4420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4420) · [LMX adapter: audio.lm2:17304](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17304)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_fddc6f096bdc4001).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4420 (liquid_dsp: firinterp_cccf_create_prototype)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4420) · [LMX adapter: audio.lm2:17304](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17304)

- [`audio\dsp\firinterp_cccf_create_window`](../../docs/core_catalog/bindings/audio.lm2#L32814)

  Create window interpolator object

  **Call shape [`firinterp_cccf_create_window`](../../docs/core_catalog/bindings/audio.lm2#L32814):**

  ```lm2
  audio\dsp\liquid_dsp\firinterp_cccf_create_window(input__interp input__m)
  ```

  **C implementation:** [firinterp.proto.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirinterp.proto.c&lang=en#line-167)

  Source: [liquid.h:4347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4347) · [LMX adapter: audio.lm2:32807](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32807) · [liquid.h:4420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4420) · [LMX adapter: audio.lm2:32807](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32807)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2d45f92030c3c384).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4420 (liquid_dsp: firinterp_cccf_create_window)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4420) · [LMX adapter: audio.lm2:32807](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32807)

- [`audio\dsp\firinterp_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L8124)

  Destroy firinterp object, freeing all internal memory

  **Call shape [`firinterp_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L8124):**

  ```lm2
  audio\dsp\liquid_dsp\firinterp_cccf_destroy(input__q)
  ```

  **C implementation:** [firinterp.proto.c:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirinterp.proto.c&lang=en#line-204)

  Source: [liquid.h:4356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4356) · [LMX adapter: audio.lm2:8118](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8118) · [liquid.h:4420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4420) · [LMX adapter: audio.lm2:8118](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8118)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a71f66c757a302ee).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4420 (liquid_dsp: firinterp_cccf_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4420) · [LMX adapter: audio.lm2:8118](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8118)

- [`audio\dsp\firinterp_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L14757)

  Execute interpolation on single input sample and write \(M\) output samples (\(M\) is the interpolation factor)

  **Call shape [`firinterp_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L14757):**

  ```lm2
  audio\dsp\liquid_dsp\firinterp_cccf_execute(input__q input__x input__y)
  ```

  **C implementation:** [firinterp.proto.c:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirinterp.proto.c&lang=en#line-259)

  Source: [liquid.h:4383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4383) · [LMX adapter: audio.lm2:14747](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14747) · [liquid.h:4420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4420) · [LMX adapter: audio.lm2:14747](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14747)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1ef9bb839ab1d3e2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4420 (liquid_dsp: firinterp_cccf_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4420) · [LMX adapter: audio.lm2:14747](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14747)

- [`audio\dsp\firinterp_cccf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L14800)

  Execute interpolation on block of input samples, increasing the sample rate of the input by the interpolation factor \(M\).

  **Call shape [`firinterp_cccf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L14800):**

  ```lm2
  audio\dsp\liquid_dsp\firinterp_cccf_execute_block(input__q input__x input__n input__y)
  ```

  **C implementation:** [firinterp.proto.c:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirinterp.proto.c&lang=en#line-279)

  Source: [liquid.h:4392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4392) · [LMX adapter: audio.lm2:14787](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14787) · [liquid.h:4420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4420) · [LMX adapter: audio.lm2:14787](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14787)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_bbd8526b6f8be331).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4420 (liquid_dsp: firinterp_cccf_execute_block)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4420) · [LMX adapter: audio.lm2:14787](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14787)

- [`audio\dsp\firinterp_cccf_flush`](../../docs/core_catalog/bindings/audio.lm2#L14782)

  Execute interpolation with zero-valued input (e.g. flush internal state)

  **Call shape [`firinterp_cccf_flush`](../../docs/core_catalog/bindings/audio.lm2#L14782):**

  ```lm2
  audio\dsp\liquid_dsp\firinterp_cccf_flush(input__q input__y)
  ```

  **C implementation:** [firinterp.proto.c:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirinterp.proto.c&lang=en#line-295)

  Source: [liquid.h:4403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4403) · [LMX adapter: audio.lm2:14774](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14774) · [liquid.h:4420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4420) · [LMX adapter: audio.lm2:14774](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14774)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_bf6a0bf12fa9a44a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4420 (liquid_dsp: firinterp_cccf_flush)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4420) · [LMX adapter: audio.lm2:14774](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14774)

- [`audio\dsp\firinterp_cccf_get_interp_rate`](../../docs/core_catalog/bindings/audio.lm2#L8146)

  Get interpolation rate

  **Call shape [`firinterp_cccf_get_interp_rate`](../../docs/core_catalog/bindings/audio.lm2#L8146):**

  ```lm2
  audio\dsp\liquid_dsp\firinterp_cccf_get_interp_rate(input__q)
  ```

  **C implementation:** [firinterp.proto.c:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirinterp.proto.c&lang=en#line-226)

  Source: [liquid.h:4365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4365) · [LMX adapter: audio.lm2:8140](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8140) · [liquid.h:4420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4420) · [LMX adapter: audio.lm2:8140](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8140)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_95b952ca94d77f7c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4420 (liquid_dsp: firinterp_cccf_get_interp_rate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4420) · [LMX adapter: audio.lm2:8140](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8140)

- [`audio\dsp\firinterp_cccf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L14770)

  Get output scaling for interpolator

  **Call shape [`firinterp_cccf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L14770):**

  ```lm2
  audio\dsp\liquid_dsp\firinterp_cccf_get_scale(input__q input__scale)
  ```

  **C implementation:** [firinterp.proto.c:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirinterp.proto.c&lang=en#line-249)

  Source: [liquid.h:4377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4377) · [LMX adapter: audio.lm2:14762](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14762) · [liquid.h:4420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4420) · [LMX adapter: audio.lm2:14762](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14762)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_737fb14432c6f5bf).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4420 (liquid_dsp: firinterp_cccf_get_scale)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4420) · [LMX adapter: audio.lm2:14762](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14762)

- [`audio\dsp\firinterp_cccf_get_sub_len`](../../docs/core_catalog/bindings/audio.lm2#L8152)

  Get sub-filter length (length of each poly-phase filter)

  **Call shape [`firinterp_cccf_get_sub_len`](../../docs/core_catalog/bindings/audio.lm2#L8152):**

  ```lm2
  audio\dsp\liquid_dsp\firinterp_cccf_get_sub_len(input__q)
  ```

  <a id="worked-capi_2b7657612e8cd0a9"></a>
  **LMX example · `firinterp_cccf_get_sub_len`**

  Compare the result of `firinterp_cccf_get_sub_len` with a threshold of 16, including the boundary.

  ```lm2
  uint: measured := audio\dsp\liquid_dsp\firinterp_cccf_get_sub_len(_q)
  int: atLeast16 := measured >= 16
  ```

  The test is false for 15 and true for 16. The measured value remains available.

  **C implementation:** [firinterp.proto.c:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirinterp.proto.c&lang=en#line-232)

  Source: [liquid.h:4368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4368) · [LMX adapter: audio.lm2:8140](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8140) · [liquid.h:4420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4420) · [LMX adapter: audio.lm2:8140](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8140)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2b7657612e8cd0a9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4420 (liquid_dsp: firinterp_cccf_get_sub_len)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4420) · [LMX adapter: audio.lm2:8140](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8140)

- [`audio\dsp\firinterp_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L8130)

  Print firinterp object's internal properties to stdout

  **Call shape [`firinterp_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L8130):**

  ```lm2
  audio\dsp\liquid_dsp\firinterp_cccf_print(input__q)
  ```

  **C implementation:** [firinterp.proto.c:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirinterp.proto.c&lang=en#line-213)

  Source: [liquid.h:4359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4359) · [LMX adapter: audio.lm2:8118](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8118) · [liquid.h:4420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4420) · [LMX adapter: audio.lm2:8118](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8118)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_010087db6e093286).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4420 (liquid_dsp: firinterp_cccf_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4420) · [LMX adapter: audio.lm2:8118](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8118)

- [`audio\dsp\firinterp_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L8136)

  Reset internal state

  **Call shape [`firinterp_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L8136):**

  ```lm2
  audio\dsp\liquid_dsp\firinterp_cccf_reset(input__q)
  ```

  **C implementation:** [firinterp.proto.c:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirinterp.proto.c&lang=en#line-220)

  Source: [liquid.h:4362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4362) · [LMX adapter: audio.lm2:8118](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8118) · [liquid.h:4420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4420) · [LMX adapter: audio.lm2:8118](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8118)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_430db40c921e2edc).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4420 (liquid_dsp: firinterp_cccf_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4420) · [LMX adapter: audio.lm2:8118](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8118)

- [`audio\dsp\firinterp_cccf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L14742)

  Set output scaling for interpolator

  **Call shape [`firinterp_cccf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L14742):**

  ```lm2
  audio\dsp\liquid_dsp\firinterp_cccf_set_scale(input__q input__scale)
  ```

  **C implementation:** [firinterp.proto.c:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirinterp.proto.c&lang=en#line-240)

  Source: [liquid.h:4371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4371) · [LMX adapter: audio.lm2:14734](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14734) · [liquid.h:4420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4420) · [LMX adapter: audio.lm2:14734](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14734)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d279c60515a5799e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4420 (liquid_dsp: firinterp_cccf_set_scale)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4420) · [LMX adapter: audio.lm2:14734](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14734)

- [`audio\dsp\firinterp_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L8175)

  Copy object including all internal objects and state

  **Call shape [`firinterp_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L8175):**

  ```lm2
  audio\dsp\liquid_dsp\firinterp_crcf_copy(input__q)
  ```

  **C implementation:** [firinterp.proto.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirinterp.proto.c&lang=en#line-187)

  Source: [liquid.h:4353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4353) · [LMX adapter: audio.lm2:8169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8169) · [liquid.h:4415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4415) · [LMX adapter: audio.lm2:8169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8169)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0d2e4560dbc4b29b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4415 (liquid_dsp: firinterp_crcf_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4415) · [LMX adapter: audio.lm2:8169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8169)

- [`audio\dsp\firinterp_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L26640)

  Create interpolator from external coefficients. Internally the interpolator creates a polyphase filter bank to efficiently realize resampling of the input signal. If the input filter length is not a multiple of the interpolation factor \(M\), the object internally pads the coefficients with zeros to compensate.

  **Call shape [`firinterp_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L26640):**

  ```lm2
  audio\dsp\liquid_dsp\firinterp_crcf_create(input__interp input__h input__h_len)
  ```

  **C implementation:** [firinterp.proto.c:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirinterp.proto.c&lang=en#line-41)

  Source: [liquid.h:4309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4309) · [LMX adapter: audio.lm2:26628](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26628) · [liquid.h:4415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4415) · [LMX adapter: audio.lm2:26628](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26628)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_83c4027163ea08ad).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4415 (liquid_dsp: firinterp_crcf_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4415) · [LMX adapter: audio.lm2:26628](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26628)

- [`audio\dsp\firinterp_crcf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L27138)

  Create interpolator from filter prototype prototype (Kaiser-Bessel windowed-sinc function)

  **Call shape [`firinterp_crcf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L27138):**

  ```lm2
  audio\dsp\liquid_dsp\firinterp_crcf_create_kaiser(input__interp input__m input__as)
  ```

  **C implementation:** [firinterp.proto.c:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirinterp.proto.c&lang=en#line-81)

  Source: [liquid.h:4322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4322) · [LMX adapter: audio.lm2:27129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27129) · [liquid.h:4415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4415) · [LMX adapter: audio.lm2:27129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27129)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2dd9c1ec518e09cd).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4415 (liquid_dsp: firinterp_crcf_create_kaiser)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4415) · [LMX adapter: audio.lm2:27129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27129)

- [`audio\dsp\firinterp_crcf_create_linear`](../../docs/core_catalog/bindings/audio.lm2#L32856)

  Create linear interpolator object

  **Call shape [`firinterp_crcf_create_linear`](../../docs/core_catalog/bindings/audio.lm2#L32856):**

  ```lm2
  audio\dsp\liquid_dsp\firinterp_crcf_create_linear(input__interp)
  ```

  **C implementation:** [firinterp.proto.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirinterp.proto.c&lang=en#line-148)

  Source: [liquid.h:4343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4343) · [LMX adapter: audio.lm2:32850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32850) · [liquid.h:4415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4415) · [LMX adapter: audio.lm2:32850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32850)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a3348b36b1dc7ec6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4415 (liquid_dsp: firinterp_crcf_create_linear)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4415) · [LMX adapter: audio.lm2:32850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32850)

- [`audio\dsp\firinterp_crcf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L17332)

  Create interpolator object from filter prototype

  **Call shape [`firinterp_crcf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L17332):**

  ```lm2
  audio\dsp\liquid_dsp\firinterp_crcf_create_prototype(input__type input__interp input__m input__beta input__dt)
  ```

  **C implementation:** [firinterp.proto.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirinterp.proto.c&lang=en#line-115)

  Source: [liquid.h:4331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4331) · [LMX adapter: audio.lm2:17320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17320) · [liquid.h:4415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4415) · [LMX adapter: audio.lm2:17320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17320)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_abac0b34b7173333).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4415 (liquid_dsp: firinterp_crcf_create_prototype)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4415) · [LMX adapter: audio.lm2:17320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17320)

- [`audio\dsp\firinterp_crcf_create_window`](../../docs/core_catalog/bindings/audio.lm2#L32825)

  Create window interpolator object

  **Call shape [`firinterp_crcf_create_window`](../../docs/core_catalog/bindings/audio.lm2#L32825):**

  ```lm2
  audio\dsp\liquid_dsp\firinterp_crcf_create_window(input__interp input__m)
  ```

  **C implementation:** [firinterp.proto.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirinterp.proto.c&lang=en#line-167)

  Source: [liquid.h:4347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4347) · [LMX adapter: audio.lm2:32818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32818) · [liquid.h:4415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4415) · [LMX adapter: audio.lm2:32818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32818)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_eac7316b4f2185ee).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4415 (liquid_dsp: firinterp_crcf_create_window)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4415) · [LMX adapter: audio.lm2:32818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32818)

- [`audio\dsp\firinterp_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L8185)

  Destroy firinterp object, freeing all internal memory

  **Call shape [`firinterp_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L8185):**

  ```lm2
  audio\dsp\liquid_dsp\firinterp_crcf_destroy(input__q)
  ```

  **C implementation:** [firinterp.proto.c:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirinterp.proto.c&lang=en#line-204)

  Source: [liquid.h:4356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4356) · [LMX adapter: audio.lm2:8179](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8179) · [liquid.h:4415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4415) · [LMX adapter: audio.lm2:8179](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8179)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_264c4edcd67950e2).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4415 (liquid_dsp: firinterp_crcf_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4415) · [LMX adapter: audio.lm2:8179](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8179)

- [`audio\dsp\firinterp_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L14828)

  Execute interpolation on single input sample and write \(M\) output samples (\(M\) is the interpolation factor)

  **Call shape [`firinterp_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L14828):**

  ```lm2
  audio\dsp\liquid_dsp\firinterp_crcf_execute(input__q input__x input__y)
  ```

  **C implementation:** [firinterp.proto.c:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirinterp.proto.c&lang=en#line-259)

  Source: [liquid.h:4383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4383) · [LMX adapter: audio.lm2:14818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14818) · [liquid.h:4415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4415) · [LMX adapter: audio.lm2:14818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14818)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0ce6fe80a8303c43).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4415 (liquid_dsp: firinterp_crcf_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4415) · [LMX adapter: audio.lm2:14818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14818)

- [`audio\dsp\firinterp_crcf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L14872)

  Execute interpolation on block of input samples, increasing the sample rate of the input by the interpolation factor \(M\).

  **Call shape [`firinterp_crcf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L14872):**

  ```lm2
  audio\dsp\liquid_dsp\firinterp_crcf_execute_block(input__q input__x input__n input__y)
  ```

  **C implementation:** [firinterp.proto.c:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirinterp.proto.c&lang=en#line-279)

  Source: [liquid.h:4392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4392) · [LMX adapter: audio.lm2:14859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14859) · [liquid.h:4415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4415) · [LMX adapter: audio.lm2:14859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14859)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_23efcb9ee42e7069).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4415 (liquid_dsp: firinterp_crcf_execute_block)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4415) · [LMX adapter: audio.lm2:14859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14859)

- [`audio\dsp\firinterp_crcf_flush`](../../docs/core_catalog/bindings/audio.lm2#L14854)

  Execute interpolation with zero-valued input (e.g. flush internal state)

  **Call shape [`firinterp_crcf_flush`](../../docs/core_catalog/bindings/audio.lm2#L14854):**

  ```lm2
  audio\dsp\liquid_dsp\firinterp_crcf_flush(input__q input__y)
  ```

  **C implementation:** [firinterp.proto.c:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirinterp.proto.c&lang=en#line-295)

  Source: [liquid.h:4403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4403) · [LMX adapter: audio.lm2:14846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14846) · [liquid.h:4415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4415) · [LMX adapter: audio.lm2:14846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14846)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_bb715d7c84af20fc).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4415 (liquid_dsp: firinterp_crcf_flush)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4415) · [LMX adapter: audio.lm2:14846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14846)

- [`audio\dsp\firinterp_crcf_get_interp_rate`](../../docs/core_catalog/bindings/audio.lm2#L8207)

  Get interpolation rate

  **Call shape [`firinterp_crcf_get_interp_rate`](../../docs/core_catalog/bindings/audio.lm2#L8207):**

  ```lm2
  audio\dsp\liquid_dsp\firinterp_crcf_get_interp_rate(input__q)
  ```

  **C implementation:** [firinterp.proto.c:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirinterp.proto.c&lang=en#line-226)

  Source: [liquid.h:4365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4365) · [LMX adapter: audio.lm2:8201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8201) · [liquid.h:4415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4415) · [LMX adapter: audio.lm2:8201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8201)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9afd2391dc46da3f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4415 (liquid_dsp: firinterp_crcf_get_interp_rate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4415) · [LMX adapter: audio.lm2:8201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8201)

- [`audio\dsp\firinterp_crcf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L14841)

  Get output scaling for interpolator

  **Call shape [`firinterp_crcf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L14841):**

  ```lm2
  audio\dsp\liquid_dsp\firinterp_crcf_get_scale(input__q input__scale)
  ```

  **C implementation:** [firinterp.proto.c:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirinterp.proto.c&lang=en#line-249)

  Source: [liquid.h:4377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4377) · [LMX adapter: audio.lm2:14833](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14833) · [liquid.h:4415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4415) · [LMX adapter: audio.lm2:14833](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14833)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_8687bbf477f01ef8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4415 (liquid_dsp: firinterp_crcf_get_scale)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4415) · [LMX adapter: audio.lm2:14833](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14833)

- [`audio\dsp\firinterp_crcf_get_sub_len`](../../docs/core_catalog/bindings/audio.lm2#L8213)

  Get sub-filter length (length of each poly-phase filter)

  **Call shape [`firinterp_crcf_get_sub_len`](../../docs/core_catalog/bindings/audio.lm2#L8213):**

  ```lm2
  audio\dsp\liquid_dsp\firinterp_crcf_get_sub_len(input__q)
  ```

  **C implementation:** [firinterp.proto.c:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirinterp.proto.c&lang=en#line-232)

  Source: [liquid.h:4368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4368) · [LMX adapter: audio.lm2:8201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8201) · [liquid.h:4415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4415) · [LMX adapter: audio.lm2:8201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8201)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9c9dd221bd342458).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4415 (liquid_dsp: firinterp_crcf_get_sub_len)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4415) · [LMX adapter: audio.lm2:8201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8201)

- [`audio\dsp\firinterp_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L8191)

  Print firinterp object's internal properties to stdout

  **Call shape [`firinterp_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L8191):**

  ```lm2
  audio\dsp\liquid_dsp\firinterp_crcf_print(input__q)
  ```

  **C implementation:** [firinterp.proto.c:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirinterp.proto.c&lang=en#line-213)

  Source: [liquid.h:4359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4359) · [LMX adapter: audio.lm2:8179](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8179) · [liquid.h:4415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4415) · [LMX adapter: audio.lm2:8179](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8179)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_751d178a94e6c86f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4415 (liquid_dsp: firinterp_crcf_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4415) · [LMX adapter: audio.lm2:8179](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8179)

- [`audio\dsp\firinterp_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L8197)

  Reset internal state

  **Call shape [`firinterp_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L8197):**

  ```lm2
  audio\dsp\liquid_dsp\firinterp_crcf_reset(input__q)
  ```

  **C implementation:** [firinterp.proto.c:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirinterp.proto.c&lang=en#line-220)

  Source: [liquid.h:4362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4362) · [LMX adapter: audio.lm2:8179](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8179) · [liquid.h:4415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4415) · [LMX adapter: audio.lm2:8179](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8179)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_8340754c95731392).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4415 (liquid_dsp: firinterp_crcf_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4415) · [LMX adapter: audio.lm2:8179](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8179)

- [`audio\dsp\firinterp_crcf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L14813)

  Set output scaling for interpolator

  **Call shape [`firinterp_crcf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L14813):**

  ```lm2
  audio\dsp\liquid_dsp\firinterp_crcf_set_scale(input__q input__scale)
  ```

  **C implementation:** [firinterp.proto.c:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirinterp.proto.c&lang=en#line-240)

  Source: [liquid.h:4371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4371) · [LMX adapter: audio.lm2:14805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14805) · [liquid.h:4415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4415) · [LMX adapter: audio.lm2:14805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14805)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4337277aacb941be).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4415 (liquid_dsp: firinterp_crcf_set_scale)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4415) · [LMX adapter: audio.lm2:14805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14805)

- [`audio\dsp\firinterp_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L8236)

  Copy object including all internal objects and state

  **Call shape [`firinterp_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L8236):**

  ```lm2
  audio\dsp\liquid_dsp\firinterp_rrrf_copy(input__q)
  ```

  **C implementation:** [firinterp.proto.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirinterp.proto.c&lang=en#line-187)

  Source: [liquid.h:4353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4353) · [LMX adapter: audio.lm2:8230](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8230) · [liquid.h:4410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4410) · [LMX adapter: audio.lm2:8230](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8230)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1737ebb6ed896acf).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4410 (liquid_dsp: firinterp_rrrf_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4410) · [LMX adapter: audio.lm2:8230](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8230)

- [`audio\dsp\firinterp_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L26656)

  Create interpolator from external coefficients. Internally the interpolator creates a polyphase filter bank to efficiently realize resampling of the input signal. If the input filter length is not a multiple of the interpolation factor \(M\), the object internally pads the coefficients with zeros to compensate.

  **Call shape [`firinterp_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L26656):**

  ```lm2
  audio\dsp\liquid_dsp\firinterp_rrrf_create(input__interp input__h input__h_len)
  ```

  **C implementation:** [firinterp.proto.c:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirinterp.proto.c&lang=en#line-41)

  Source: [liquid.h:4309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4309) · [LMX adapter: audio.lm2:26644](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26644) · [liquid.h:4410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4410) · [LMX adapter: audio.lm2:26644](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26644)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_24c9e7eead3c3a39).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4410 (liquid_dsp: firinterp_rrrf_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4410) · [LMX adapter: audio.lm2:26644](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26644)

- [`audio\dsp\firinterp_rrrf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L27151)

  Create interpolator from filter prototype prototype (Kaiser-Bessel windowed-sinc function)

  **Call shape [`firinterp_rrrf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L27151):**

  ```lm2
  audio\dsp\liquid_dsp\firinterp_rrrf_create_kaiser(input__interp input__m input__as)
  ```

  **C implementation:** [firinterp.proto.c:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirinterp.proto.c&lang=en#line-81)

  Source: [liquid.h:4322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4322) · [LMX adapter: audio.lm2:27142](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27142) · [liquid.h:4410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4410) · [LMX adapter: audio.lm2:27142](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27142)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d5d6d24c43fccc4e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4410 (liquid_dsp: firinterp_rrrf_create_kaiser)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4410) · [LMX adapter: audio.lm2:27142](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27142)

- [`audio\dsp\firinterp_rrrf_create_linear`](../../docs/core_catalog/bindings/audio.lm2#L32866)

  Create linear interpolator object

  **Call shape [`firinterp_rrrf_create_linear`](../../docs/core_catalog/bindings/audio.lm2#L32866):**

  ```lm2
  audio\dsp\liquid_dsp\firinterp_rrrf_create_linear(input__interp)
  ```

  **C implementation:** [firinterp.proto.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirinterp.proto.c&lang=en#line-148)

  Source: [liquid.h:4343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4343) · [LMX adapter: audio.lm2:32860](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32860) · [liquid.h:4410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4410) · [LMX adapter: audio.lm2:32860](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32860)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_7bfe88ae7fd333aa).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4410 (liquid_dsp: firinterp_rrrf_create_linear)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4410) · [LMX adapter: audio.lm2:32860](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32860)

- [`audio\dsp\firinterp_rrrf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L17348)

  Create interpolator object from filter prototype

  **Call shape [`firinterp_rrrf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L17348):**

  ```lm2
  audio\dsp\liquid_dsp\firinterp_rrrf_create_prototype(input__type input__interp input__m input__beta input__dt)
  ```

  **C implementation:** [firinterp.proto.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirinterp.proto.c&lang=en#line-115)

  Source: [liquid.h:4331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4331) · [LMX adapter: audio.lm2:17336](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17336) · [liquid.h:4410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4410) · [LMX adapter: audio.lm2:17336](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17336)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2dfb6ec7333d18c7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4410 (liquid_dsp: firinterp_rrrf_create_prototype)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4410) · [LMX adapter: audio.lm2:17336](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17336)

- [`audio\dsp\firinterp_rrrf_create_window`](../../docs/core_catalog/bindings/audio.lm2#L32836)

  Create window interpolator object

  **Call shape [`firinterp_rrrf_create_window`](../../docs/core_catalog/bindings/audio.lm2#L32836):**

  ```lm2
  audio\dsp\liquid_dsp\firinterp_rrrf_create_window(input__interp input__m)
  ```

  **C implementation:** [firinterp.proto.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirinterp.proto.c&lang=en#line-167)

  Source: [liquid.h:4347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4347) · [LMX adapter: audio.lm2:32829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32829) · [liquid.h:4410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4410) · [LMX adapter: audio.lm2:32829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32829)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_de35a8a6ff1babcd).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4410 (liquid_dsp: firinterp_rrrf_create_window)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4410) · [LMX adapter: audio.lm2:32829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32829)

- [`audio\dsp\firinterp_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L8246)

  Destroy firinterp object, freeing all internal memory

  **Call shape [`firinterp_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L8246):**

  ```lm2
  audio\dsp\liquid_dsp\firinterp_rrrf_destroy(input__q)
  ```

  **C implementation:** [firinterp.proto.c:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirinterp.proto.c&lang=en#line-204)

  Source: [liquid.h:4356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4356) · [LMX adapter: audio.lm2:8240](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8240) · [liquid.h:4410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4410) · [LMX adapter: audio.lm2:8240](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8240)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_58b399811ffc8cb1).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4410 (liquid_dsp: firinterp_rrrf_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4410) · [LMX adapter: audio.lm2:8240](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8240)

- [`audio\dsp\firinterp_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L14900)

  Execute interpolation on single input sample and write \(M\) output samples (\(M\) is the interpolation factor)

  **Call shape [`firinterp_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L14900):**

  ```lm2
  audio\dsp\liquid_dsp\firinterp_rrrf_execute(input__q input__x input__y)
  ```

  **C implementation:** [firinterp.proto.c:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirinterp.proto.c&lang=en#line-259)

  Source: [liquid.h:4383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4383) · [LMX adapter: audio.lm2:14890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14890) · [liquid.h:4410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4410) · [LMX adapter: audio.lm2:14890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14890)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b20c6d67334234ea).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4410 (liquid_dsp: firinterp_rrrf_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4410) · [LMX adapter: audio.lm2:14890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14890)

- [`audio\dsp\firinterp_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L14943)

  Execute interpolation on block of input samples, increasing the sample rate of the input by the interpolation factor \(M\).

  **Call shape [`firinterp_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L14943):**

  ```lm2
  audio\dsp\liquid_dsp\firinterp_rrrf_execute_block(input__q input__x input__n input__y)
  ```

  **C implementation:** [firinterp.proto.c:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirinterp.proto.c&lang=en#line-279)

  Source: [liquid.h:4392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4392) · [LMX adapter: audio.lm2:14930](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14930) · [liquid.h:4410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4410) · [LMX adapter: audio.lm2:14930](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14930)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_38a8bc6c91c76e4e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4410 (liquid_dsp: firinterp_rrrf_execute_block)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4410) · [LMX adapter: audio.lm2:14930](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14930)

- [`audio\dsp\firinterp_rrrf_flush`](../../docs/core_catalog/bindings/audio.lm2#L14925)

  Execute interpolation with zero-valued input (e.g. flush internal state)

  **Call shape [`firinterp_rrrf_flush`](../../docs/core_catalog/bindings/audio.lm2#L14925):**

  ```lm2
  audio\dsp\liquid_dsp\firinterp_rrrf_flush(input__q input__y)
  ```

  **C implementation:** [firinterp.proto.c:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirinterp.proto.c&lang=en#line-295)

  Source: [liquid.h:4403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4403) · [LMX adapter: audio.lm2:14917](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14917) · [liquid.h:4410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4410) · [LMX adapter: audio.lm2:14917](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14917)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2f772bba6c7fd0ae).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4410 (liquid_dsp: firinterp_rrrf_flush)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4410) · [LMX adapter: audio.lm2:14917](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14917)

- [`audio\dsp\firinterp_rrrf_get_interp_rate`](../../docs/core_catalog/bindings/audio.lm2#L8268)

  Get interpolation rate

  **Call shape [`firinterp_rrrf_get_interp_rate`](../../docs/core_catalog/bindings/audio.lm2#L8268):**

  ```lm2
  audio\dsp\liquid_dsp\firinterp_rrrf_get_interp_rate(input__q)
  ```

  **C implementation:** [firinterp.proto.c:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirinterp.proto.c&lang=en#line-226)

  Source: [liquid.h:4365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4365) · [LMX adapter: audio.lm2:8262](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8262) · [liquid.h:4410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4410) · [LMX adapter: audio.lm2:8262](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8262)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_68448050cf543af3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4410 (liquid_dsp: firinterp_rrrf_get_interp_rate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4410) · [LMX adapter: audio.lm2:8262](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8262)

- [`audio\dsp\firinterp_rrrf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L14913)

  Get output scaling for interpolator

  **Call shape [`firinterp_rrrf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L14913):**

  ```lm2
  audio\dsp\liquid_dsp\firinterp_rrrf_get_scale(input__q input__scale)
  ```

  **C implementation:** [firinterp.proto.c:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirinterp.proto.c&lang=en#line-249)

  Source: [liquid.h:4377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4377) · [LMX adapter: audio.lm2:14905](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14905) · [liquid.h:4410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4410) · [LMX adapter: audio.lm2:14905](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14905)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b2fb1f77f1b344ed).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4410 (liquid_dsp: firinterp_rrrf_get_scale)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4410) · [LMX adapter: audio.lm2:14905](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14905)

- [`audio\dsp\firinterp_rrrf_get_sub_len`](../../docs/core_catalog/bindings/audio.lm2#L8274)

  Get sub-filter length (length of each poly-phase filter)

  **Call shape [`firinterp_rrrf_get_sub_len`](../../docs/core_catalog/bindings/audio.lm2#L8274):**

  ```lm2
  audio\dsp\liquid_dsp\firinterp_rrrf_get_sub_len(input__q)
  ```

  **C implementation:** [firinterp.proto.c:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirinterp.proto.c&lang=en#line-232)

  Source: [liquid.h:4368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4368) · [LMX adapter: audio.lm2:8262](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8262) · [liquid.h:4410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4410) · [LMX adapter: audio.lm2:8262](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8262)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_8d77e9272cf68166).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4410 (liquid_dsp: firinterp_rrrf_get_sub_len)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4410) · [LMX adapter: audio.lm2:8262](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8262)

- [`audio\dsp\firinterp_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L8252)

  Print firinterp object's internal properties to stdout

  **Call shape [`firinterp_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L8252):**

  ```lm2
  audio\dsp\liquid_dsp\firinterp_rrrf_print(input__q)
  ```

  **C implementation:** [firinterp.proto.c:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirinterp.proto.c&lang=en#line-213)

  Source: [liquid.h:4359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4359) · [LMX adapter: audio.lm2:8240](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8240) · [liquid.h:4410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4410) · [LMX adapter: audio.lm2:8240](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8240)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e134f21b2a7a76c9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4410 (liquid_dsp: firinterp_rrrf_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4410) · [LMX adapter: audio.lm2:8240](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8240)

- [`audio\dsp\firinterp_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L8258)

  Reset internal state

  **Call shape [`firinterp_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L8258):**

  ```lm2
  audio\dsp\liquid_dsp\firinterp_rrrf_reset(input__q)
  ```

  **C implementation:** [firinterp.proto.c:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirinterp.proto.c&lang=en#line-220)

  Source: [liquid.h:4362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4362) · [LMX adapter: audio.lm2:8240](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8240) · [liquid.h:4410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4410) · [LMX adapter: audio.lm2:8240](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8240)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_177877a5e8b86521).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4410 (liquid_dsp: firinterp_rrrf_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4410) · [LMX adapter: audio.lm2:8240](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8240)

- [`audio\dsp\firinterp_rrrf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L14885)

  Set output scaling for interpolator

  **Call shape [`firinterp_rrrf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L14885):**

  ```lm2
  audio\dsp\liquid_dsp\firinterp_rrrf_set_scale(input__q input__scale)
  ```

  **C implementation:** [firinterp.proto.c:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirinterp.proto.c&lang=en#line-240)

  Source: [liquid.h:4371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4371) · [LMX adapter: audio.lm2:14877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14877) · [liquid.h:4410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4410) · [LMX adapter: audio.lm2:14877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14877)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ef3b120b1066e0cd).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4410 (liquid_dsp: firinterp_rrrf_set_scale)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4410) · [LMX adapter: audio.lm2:14877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14877)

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

- [`audio\dsp\firpfb_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L8297)

  Copy object including all internal objects and state

  **Call shape [`firpfb_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L8297):**

  ```lm2
  audio\dsp\liquid_dsp\firpfb_cccf_copy(input__q)
  ```

  <a id="worked-capi_374a4b65fc94500a"></a>
  **LMX example · `firpfb_cccf_copy`**

  Collect the inputs of `firpfb_cccf_copy` in one method description.

  ```lm2
  ReadFirpfbCccfCopy:
      audio\dsp\liquid_dsp\firpfb_cccf: _q
      return: audio\dsp\liquid_dsp\firpfb_cccf
      run:
          return: audio\dsp\liquid_dsp\firpfb_cccf_copy(_q)
  ```

  Calling `run` yields a `firpfb_cccf` value that another method of the same input type can receive.

  **C implementation:** [firpfb.proto.c:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirpfb.proto.c&lang=en#line-262)

  Source: [liquid.h:4219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4219) · [LMX adapter: audio.lm2:8291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8291) · [liquid.h:4290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4290) · [LMX adapter: audio.lm2:8291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8291)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_374a4b65fc94500a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4290 (liquid_dsp: firpfb_cccf_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4290) · [LMX adapter: audio.lm2:8291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8291)

- [`audio\dsp\firpfb_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L26936)

  Create firpfb object with _num_filters sub-filters each having exactly _h_len/_num_filters coefficients from an external array of coefficients multiple of _num_filters), _h_len >= _num_filters

  **Call shape [`firpfb_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L26936):**

  ```lm2
  audio\dsp\liquid_dsp\firpfb_cccf_create(input__num_filters input__h input__h_len)
  ```

  **C implementation:** [firpfb.proto.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirpfb.proto.c&lang=en#line-45)

  Source: [liquid.h:4150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4150) · [LMX adapter: audio.lm2:26925](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26925) · [liquid.h:4290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4290) · [LMX adapter: audio.lm2:26925](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26925)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_7d3856b0a947b61a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4290 (liquid_dsp: firpfb_cccf_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4290) · [LMX adapter: audio.lm2:26925](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26925)

- [`audio\dsp\firpfb_cccf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L33266)

  Create firpfb object using Kaiser-Bessel windowed sinc filter design method, using default values for cut-off frequency and stop-band attenuation. This is equivalent to: FIRPFB(_create_kaiser)(_M, _m, 0.5, 60.0) which creates a Nyquist filter at the appropriate cut-off frequency.

  **Call shape [`firpfb_cccf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L33266):**

  ```lm2
  audio\dsp\liquid_dsp\firpfb_cccf_create_default(input__num_filters input__m)
  ```

  **C implementation:** [firpfb.proto.c:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirpfb.proto.c&lang=en#line-95)

  Source: [liquid.h:4161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4161) · [LMX adapter: audio.lm2:33257](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-33257) · [liquid.h:4290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4290) · [LMX adapter: audio.lm2:33257](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-33257)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_535cb470b49d579f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4290 (liquid_dsp: firpfb_cccf_create_default)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4290) · [LMX adapter: audio.lm2:33257](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-33257)

- [`audio\dsp\firpfb_cccf_create_drnyquist`](../../docs/core_catalog/bindings/audio.lm2#L17657)

  Create from square-root derivative Nyquist prototype

  **Call shape [`firpfb_cccf_create_drnyquist`](../../docs/core_catalog/bindings/audio.lm2#L17657):**

  ```lm2
  audio\dsp\liquid_dsp\firpfb_cccf_create_drnyquist(input__type input__num_filters input__k input__m input__beta)
  ```

  **C implementation:** [firpfb.proto.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirpfb.proto.c&lang=en#line-179)

  Source: [liquid.h:4194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4194) · [LMX adapter: audio.lm2:17645](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17645) · [liquid.h:4290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4290) · [LMX adapter: audio.lm2:17645](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17645)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1923bab3a7aca921).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4290 (liquid_dsp: firpfb_cccf_create_drnyquist)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4290) · [LMX adapter: audio.lm2:17645](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17645)

- [`audio\dsp\firpfb_cccf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L27300)

  Create firpfb object using Kaiser-Bessel windowed sinc filter design method

  **Call shape [`firpfb_cccf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L27300):**

  ```lm2
  audio\dsp\liquid_dsp\firpfb_cccf_create_kaiser(input__num_filters input__m input__fc input__as)
  ```

  **C implementation:** [firpfb.proto.c:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirpfb.proto.c&lang=en#line-106)

  Source: [liquid.h:4171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4171) · [LMX adapter: audio.lm2:27290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27290) · [liquid.h:4290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4290) · [LMX adapter: audio.lm2:27290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27290)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_47b007beec7593e5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4290 (liquid_dsp: firpfb_cccf_create_kaiser)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4290) · [LMX adapter: audio.lm2:27290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27290)

- [`audio\dsp\firpfb_cccf_create_rnyquist`](../../docs/core_catalog/bindings/audio.lm2#L17667)

  Create firpfb from square-root Nyquist prototype

  **Call shape [`firpfb_cccf_create_rnyquist`](../../docs/core_catalog/bindings/audio.lm2#L17667):**

  ```lm2
  audio\dsp\liquid_dsp\firpfb_cccf_create_rnyquist(input__type input__num_filters input__k input__m input__beta)
  ```

  **C implementation:** [firpfb.proto.c:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirpfb.proto.c&lang=en#line-142)

  Source: [liquid.h:4182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4182) · [LMX adapter: audio.lm2:17645](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17645) · [liquid.h:4290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4290) · [LMX adapter: audio.lm2:17645](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17645)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_505793b252ff18db).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4290 (liquid_dsp: firpfb_cccf_create_rnyquist)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4290) · [LMX adapter: audio.lm2:17645](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17645)

- [`audio\dsp\firpfb_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L8307)

  Destroy firpfb object, freeing all internal memory and destroying all internal objects

  **Call shape [`firpfb_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L8307):**

  ```lm2
  audio\dsp\liquid_dsp\firpfb_cccf_destroy(input__q)
  ```

  **C implementation:** [firpfb.proto.c:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirpfb.proto.c&lang=en#line-286)

  Source: [liquid.h:4222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4222) · [LMX adapter: audio.lm2:8301](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8301) · [liquid.h:4290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4290) · [LMX adapter: audio.lm2:8301](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8301)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4f8e034e7e9d0223).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4290 (liquid_dsp: firpfb_cccf_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4290) · [LMX adapter: audio.lm2:8301](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8301)

- [`audio\dsp\firpfb_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L15012)

  Execute vector dot product on the filter's internal buffer and coefficients using the coefficients from sub-filter at index _i

  **Call shape [`firpfb_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L15012):**

  ```lm2
  audio\dsp\liquid_dsp\firpfb_cccf_execute(input__q input__i input__y)
  ```

  **C implementation:** [firpfb.proto.c:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirpfb.proto.c&lang=en#line-349)

  Source: [liquid.h:4257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4257) · [LMX adapter: audio.lm2:15001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15001) · [liquid.h:4290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4290) · [LMX adapter: audio.lm2:15001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15001)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e2455bee2519c6d5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4290 (liquid_dsp: firpfb_cccf_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4290) · [LMX adapter: audio.lm2:15001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15001)

- [`audio\dsp\firpfb_cccf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L15050)

  Execute the filter on a block of input samples, all using index _i. In-place operation is permitted (_x and _y may point to the same place in memory)

  **Call shape [`firpfb_cccf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L15050):**

  ```lm2
  audio\dsp\liquid_dsp\firpfb_cccf_execute_block(input__q input__i input__x input__n input__y)
  ```

  **C implementation:** [firpfb.proto.c:377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirpfb.proto.c&lang=en#line-377)

  Source: [liquid.h:4266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4266) · [LMX adapter: audio.lm2:15035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15035) · [liquid.h:4290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4290) · [LMX adapter: audio.lm2:15035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15035)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_54bcea6d84edb771).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4290 (liquid_dsp: firpfb_cccf_execute_block)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4290) · [LMX adapter: audio.lm2:15035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15035)

- [`audio\dsp\firpfb_cccf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L14981)

  Get output scaling for filter

  **Call shape [`firpfb_cccf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L14981):**

  ```lm2
  audio\dsp\liquid_dsp\firpfb_cccf_get_scale(input__q input__scale)
  ```

  **C implementation:** [firpfb.proto.c:323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirpfb.proto.c&lang=en#line-323)

  Source: [liquid.h:4235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4235) · [LMX adapter: audio.lm2:14973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14973) · [liquid.h:4290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4290) · [LMX adapter: audio.lm2:14973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14973)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5c06ba471c00569e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4290 (liquid_dsp: firpfb_cccf_get_scale)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4290) · [LMX adapter: audio.lm2:14973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14973)

- [`audio\dsp\firpfb_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L8313)

  Print firpfb object's parameters to stdout

  **Call shape [`firpfb_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L8313):**

  ```lm2
  audio\dsp\liquid_dsp\firpfb_cccf_print(input__q)
  ```

  **C implementation:** [firpfb.proto.c:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirpfb.proto.c&lang=en#line-298)

  Source: [liquid.h:4226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4226) · [LMX adapter: audio.lm2:8301](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8301) · [liquid.h:4290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4290) · [LMX adapter: audio.lm2:8301](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8301)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4ce8b2ff3c9d8483).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4290 (liquid_dsp: firpfb_cccf_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4290) · [LMX adapter: audio.lm2:8301](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8301)

- [`audio\dsp\firpfb_cccf_push`](../../docs/core_catalog/bindings/audio.lm2#L14968)

  Push sample into filter object's internal buffer

  **Call shape [`firpfb_cccf_push`](../../docs/core_catalog/bindings/audio.lm2#L14968):**

  ```lm2
  audio\dsp\liquid_dsp\firpfb_cccf_push(input__q input__x)
  ```

  **C implementation:** [firpfb.proto.c:331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirpfb.proto.c&lang=en#line-331)

  Source: [liquid.h:4244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4244) · [LMX adapter: audio.lm2:14960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14960) · [liquid.h:4290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4290) · [LMX adapter: audio.lm2:14960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14960)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_8e973f82d6662333).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4290 (liquid_dsp: firpfb_cccf_push)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4290) · [LMX adapter: audio.lm2:14960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14960)

- [`audio\dsp\firpfb_cccf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L15030)

  Re-create firpfb object of potentially a different length with different coefficients. If the length of the filter does not change, not memory reallocation is invoked. multiple of _num_filters), _h_len >= _num_filters

  **Call shape [`firpfb_cccf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L15030):**

  ```lm2
  audio\dsp\liquid_dsp\firpfb_cccf_recreate(input__q input__num_filters input__h input__h_len)
  ```

  **C implementation:** [firpfb.proto.c:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirpfb.proto.c&lang=en#line-234)

  Source: [liquid.h:4206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4206) · [LMX adapter: audio.lm2:15017](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15017) · [liquid.h:4290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4290) · [LMX adapter: audio.lm2:15017](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15017)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_418b491c4bea6abc).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4290 (liquid_dsp: firpfb_cccf_recreate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4290) · [LMX adapter: audio.lm2:15017](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15017)

- [`audio\dsp\firpfb_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L8319)

  Reset firpfb object's internal buffer

  **Call shape [`firpfb_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L8319):**

  ```lm2
  audio\dsp\liquid_dsp\firpfb_cccf_reset(input__q)
  ```

  **C implementation:** [firpfb.proto.c:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirpfb.proto.c&lang=en#line-309)

  Source: [liquid.h:4241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4241) · [LMX adapter: audio.lm2:8301](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8301) · [liquid.h:4290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4290) · [LMX adapter: audio.lm2:8301](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8301)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ebf1def19901aeac).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4290 (liquid_dsp: firpfb_cccf_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4290) · [LMX adapter: audio.lm2:8301](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8301)

- [`audio\dsp\firpfb_cccf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L14956)

  Set output scaling for filter

  **Call shape [`firpfb_cccf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L14956):**

  ```lm2
  audio\dsp\liquid_dsp\firpfb_cccf_set_scale(input__q input__scale)
  ```

  **C implementation:** [firpfb.proto.c:315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirpfb.proto.c&lang=en#line-315)

  Source: [liquid.h:4229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4229) · [LMX adapter: audio.lm2:14948](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14948) · [liquid.h:4290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4290) · [LMX adapter: audio.lm2:14948](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14948)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_73f87dad0686a222).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4290 (liquid_dsp: firpfb_cccf_set_scale)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4290) · [LMX adapter: audio.lm2:14948](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14948)

- [`audio\dsp\firpfb_cccf_write`](../../docs/core_catalog/bindings/audio.lm2#L14996)

  Write a block of samples into object's internal buffer

  **Call shape [`firpfb_cccf_write`](../../docs/core_catalog/bindings/audio.lm2#L14996):**

  ```lm2
  audio\dsp\liquid_dsp\firpfb_cccf_write(input__q input__x input__n)
  ```

  **C implementation:** [firpfb.proto.c:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirpfb.proto.c&lang=en#line-338)

  Source: [liquid.h:4250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4250) · [LMX adapter: audio.lm2:14986](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14986) · [liquid.h:4290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4290) · [LMX adapter: audio.lm2:14986](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14986)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_532e1d7216cd36dc).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4290 (liquid_dsp: firpfb_cccf_write)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4290) · [LMX adapter: audio.lm2:14986](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14986)

- [`audio\dsp\firpfb_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L8342)

  Copy object including all internal objects and state

  **Call shape [`firpfb_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L8342):**

  ```lm2
  audio\dsp\liquid_dsp\firpfb_crcf_copy(input__q)
  ```

  **C implementation:** [firpfb.proto.c:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirpfb.proto.c&lang=en#line-262)

  Source: [liquid.h:4219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4219) · [LMX adapter: audio.lm2:8336](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8336) · [liquid.h:4285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4285) · [LMX adapter: audio.lm2:8336](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8336)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d7aef14c56452593).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4285 (liquid_dsp: firpfb_crcf_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4285) · [LMX adapter: audio.lm2:8336](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8336)

- [`audio\dsp\firpfb_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L26671)

  Create firpfb object with _num_filters sub-filters each having exactly _h_len/_num_filters coefficients from an external array of coefficients multiple of _num_filters), _h_len >= _num_filters

  **Call shape [`firpfb_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L26671):**

  ```lm2
  audio\dsp\liquid_dsp\firpfb_crcf_create(input__num_filters input__h input__h_len)
  ```

  **C implementation:** [firpfb.proto.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirpfb.proto.c&lang=en#line-45)

  Source: [liquid.h:4150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4150) · [LMX adapter: audio.lm2:26660](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26660) · [liquid.h:4285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4285) · [LMX adapter: audio.lm2:26660](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26660)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_22bdeffd9b23e92e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4285 (liquid_dsp: firpfb_crcf_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4285) · [LMX adapter: audio.lm2:26660](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26660)

- [`audio\dsp\firpfb_crcf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L33279)

  Create firpfb object using Kaiser-Bessel windowed sinc filter design method, using default values for cut-off frequency and stop-band attenuation. This is equivalent to: FIRPFB(_create_kaiser)(_M, _m, 0.5, 60.0) which creates a Nyquist filter at the appropriate cut-off frequency.

  **Call shape [`firpfb_crcf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L33279):**

  ```lm2
  audio\dsp\liquid_dsp\firpfb_crcf_create_default(input__num_filters input__m)
  ```

  **C implementation:** [firpfb.proto.c:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirpfb.proto.c&lang=en#line-95)

  Source: [liquid.h:4161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4161) · [LMX adapter: audio.lm2:33270](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-33270) · [liquid.h:4285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4285) · [LMX adapter: audio.lm2:33270](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-33270)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2cafc23b3c8668fa).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4285 (liquid_dsp: firpfb_crcf_create_default)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4285) · [LMX adapter: audio.lm2:33270](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-33270)

- [`audio\dsp\firpfb_crcf_create_drnyquist`](../../docs/core_catalog/bindings/audio.lm2#L17683)

  Create from square-root derivative Nyquist prototype

  **Call shape [`firpfb_crcf_create_drnyquist`](../../docs/core_catalog/bindings/audio.lm2#L17683):**

  ```lm2
  audio\dsp\liquid_dsp\firpfb_crcf_create_drnyquist(input__type input__num_filters input__k input__m input__beta)
  ```

  **C implementation:** [firpfb.proto.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirpfb.proto.c&lang=en#line-179)

  Source: [liquid.h:4194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4194) · [LMX adapter: audio.lm2:17671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17671) · [liquid.h:4285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4285) · [LMX adapter: audio.lm2:17671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17671)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3028adf02712ea18).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4285 (liquid_dsp: firpfb_crcf_create_drnyquist)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4285) · [LMX adapter: audio.lm2:17671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17671)

- [`audio\dsp\firpfb_crcf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L27314)

  Create firpfb object using Kaiser-Bessel windowed sinc filter design method

  **Call shape [`firpfb_crcf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L27314):**

  ```lm2
  audio\dsp\liquid_dsp\firpfb_crcf_create_kaiser(input__num_filters input__m input__fc input__as)
  ```

  **C implementation:** [firpfb.proto.c:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirpfb.proto.c&lang=en#line-106)

  Source: [liquid.h:4171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4171) · [LMX adapter: audio.lm2:27304](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27304) · [liquid.h:4285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4285) · [LMX adapter: audio.lm2:27304](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27304)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e7dd8c45ae569d78).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4285 (liquid_dsp: firpfb_crcf_create_kaiser)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4285) · [LMX adapter: audio.lm2:27304](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27304)

- [`audio\dsp\firpfb_crcf_create_rnyquist`](../../docs/core_catalog/bindings/audio.lm2#L17693)

  Create firpfb from square-root Nyquist prototype

  **Call shape [`firpfb_crcf_create_rnyquist`](../../docs/core_catalog/bindings/audio.lm2#L17693):**

  ```lm2
  audio\dsp\liquid_dsp\firpfb_crcf_create_rnyquist(input__type input__num_filters input__k input__m input__beta)
  ```

  **C implementation:** [firpfb.proto.c:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirpfb.proto.c&lang=en#line-142)

  Source: [liquid.h:4182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4182) · [LMX adapter: audio.lm2:17671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17671) · [liquid.h:4285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4285) · [LMX adapter: audio.lm2:17671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17671)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_576d9ab4ac2225fd).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4285 (liquid_dsp: firpfb_crcf_create_rnyquist)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4285) · [LMX adapter: audio.lm2:17671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17671)

- [`audio\dsp\firpfb_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L8352)

  Destroy firpfb object, freeing all internal memory and destroying all internal objects

  **Call shape [`firpfb_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L8352):**

  ```lm2
  audio\dsp\liquid_dsp\firpfb_crcf_destroy(input__q)
  ```

  **C implementation:** [firpfb.proto.c:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirpfb.proto.c&lang=en#line-286)

  Source: [liquid.h:4222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4222) · [LMX adapter: audio.lm2:8346](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8346) · [liquid.h:4285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4285) · [LMX adapter: audio.lm2:8346](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8346)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1d111f51651ebda4).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4285 (liquid_dsp: firpfb_crcf_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4285) · [LMX adapter: audio.lm2:8346](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8346)

- [`audio\dsp\firpfb_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L15138)

  Execute vector dot product on the filter's internal buffer and coefficients using the coefficients from sub-filter at index _i

  **Call shape [`firpfb_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L15138):**

  ```lm2
  audio\dsp\liquid_dsp\firpfb_crcf_execute(input__q input__i input__y)
  ```

  **C implementation:** [firpfb.proto.c:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirpfb.proto.c&lang=en#line-349)

  Source: [liquid.h:4257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4257) · [LMX adapter: audio.lm2:15127](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15127) · [liquid.h:4285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4285) · [LMX adapter: audio.lm2:15127](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15127)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f68e634de2620bf0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4285 (liquid_dsp: firpfb_crcf_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4285) · [LMX adapter: audio.lm2:15127](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15127)

- [`audio\dsp\firpfb_crcf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L15158)

  Execute the filter on a block of input samples, all using index _i. In-place operation is permitted (_x and _y may point to the same place in memory)

  **Call shape [`firpfb_crcf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L15158):**

  ```lm2
  audio\dsp\liquid_dsp\firpfb_crcf_execute_block(input__q input__i input__x input__n input__y)
  ```

  **C implementation:** [firpfb.proto.c:377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirpfb.proto.c&lang=en#line-377)

  Source: [liquid.h:4266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4266) · [LMX adapter: audio.lm2:15143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15143) · [liquid.h:4285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4285) · [LMX adapter: audio.lm2:15143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15143)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e5cc65f424871cbb).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4285 (liquid_dsp: firpfb_crcf_execute_block)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4285) · [LMX adapter: audio.lm2:15143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15143)

- [`audio\dsp\firpfb_crcf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L15089)

  Get output scaling for filter

  **Call shape [`firpfb_crcf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L15089):**

  ```lm2
  audio\dsp\liquid_dsp\firpfb_crcf_get_scale(input__q input__scale)
  ```

  **C implementation:** [firpfb.proto.c:323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirpfb.proto.c&lang=en#line-323)

  Source: [liquid.h:4235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4235) · [LMX adapter: audio.lm2:15081](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15081) · [liquid.h:4285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4285) · [LMX adapter: audio.lm2:15081](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15081)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_53e398951b41991e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4285 (liquid_dsp: firpfb_crcf_get_scale)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4285) · [LMX adapter: audio.lm2:15081](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15081)

- [`audio\dsp\firpfb_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L8358)

  Print firpfb object's parameters to stdout

  **Call shape [`firpfb_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L8358):**

  ```lm2
  audio\dsp\liquid_dsp\firpfb_crcf_print(input__q)
  ```

  **C implementation:** [firpfb.proto.c:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirpfb.proto.c&lang=en#line-298)

  Source: [liquid.h:4226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4226) · [LMX adapter: audio.lm2:8346](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8346) · [liquid.h:4285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4285) · [LMX adapter: audio.lm2:8346](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8346)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_718ffa200b8a6a8e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4285 (liquid_dsp: firpfb_crcf_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4285) · [LMX adapter: audio.lm2:8346](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8346)

- [`audio\dsp\firpfb_crcf_push`](../../docs/core_catalog/bindings/audio.lm2#L15076)

  Push sample into filter object's internal buffer

  **Call shape [`firpfb_crcf_push`](../../docs/core_catalog/bindings/audio.lm2#L15076):**

  ```lm2
  audio\dsp\liquid_dsp\firpfb_crcf_push(input__q input__x)
  ```

  **C implementation:** [firpfb.proto.c:331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirpfb.proto.c&lang=en#line-331)

  Source: [liquid.h:4244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4244) · [LMX adapter: audio.lm2:15068](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15068) · [liquid.h:4285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4285) · [LMX adapter: audio.lm2:15068](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15068)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_eddc8d3d888120f7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4285 (liquid_dsp: firpfb_crcf_push)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4285) · [LMX adapter: audio.lm2:15068](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15068)

- [`audio\dsp\firpfb_crcf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L15122)

  Re-create firpfb object of potentially a different length with different coefficients. If the length of the filter does not change, not memory reallocation is invoked. multiple of _num_filters), _h_len >= _num_filters

  **Call shape [`firpfb_crcf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L15122):**

  ```lm2
  audio\dsp\liquid_dsp\firpfb_crcf_recreate(input__q input__num_filters input__h input__h_len)
  ```

  **C implementation:** [firpfb.proto.c:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirpfb.proto.c&lang=en#line-234)

  Source: [liquid.h:4206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4206) · [LMX adapter: audio.lm2:15109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15109) · [liquid.h:4285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4285) · [LMX adapter: audio.lm2:15109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15109)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_46f9477ba7f6d0d9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4285 (liquid_dsp: firpfb_crcf_recreate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4285) · [LMX adapter: audio.lm2:15109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15109)

- [`audio\dsp\firpfb_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L8364)

  Reset firpfb object's internal buffer

  **Call shape [`firpfb_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L8364):**

  ```lm2
  audio\dsp\liquid_dsp\firpfb_crcf_reset(input__q)
  ```

  **C implementation:** [firpfb.proto.c:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirpfb.proto.c&lang=en#line-309)

  Source: [liquid.h:4241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4241) · [LMX adapter: audio.lm2:8346](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8346) · [liquid.h:4285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4285) · [LMX adapter: audio.lm2:8346](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8346)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c14cc3e9b18f86e9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4285 (liquid_dsp: firpfb_crcf_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4285) · [LMX adapter: audio.lm2:8346](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8346)

- [`audio\dsp\firpfb_crcf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L15063)

  Set output scaling for filter

  **Call shape [`firpfb_crcf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L15063):**

  ```lm2
  audio\dsp\liquid_dsp\firpfb_crcf_set_scale(input__q input__scale)
  ```

  **C implementation:** [firpfb.proto.c:315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirpfb.proto.c&lang=en#line-315)

  Source: [liquid.h:4229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4229) · [LMX adapter: audio.lm2:15055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15055) · [liquid.h:4285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4285) · [LMX adapter: audio.lm2:15055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15055)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_88c1a67a65678ce1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4285 (liquid_dsp: firpfb_crcf_set_scale)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4285) · [LMX adapter: audio.lm2:15055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15055)

- [`audio\dsp\firpfb_crcf_write`](../../docs/core_catalog/bindings/audio.lm2#L15104)

  Write a block of samples into object's internal buffer

  **Call shape [`firpfb_crcf_write`](../../docs/core_catalog/bindings/audio.lm2#L15104):**

  ```lm2
  audio\dsp\liquid_dsp\firpfb_crcf_write(input__q input__x input__n)
  ```

  **C implementation:** [firpfb.proto.c:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirpfb.proto.c&lang=en#line-338)

  Source: [liquid.h:4250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4250) · [LMX adapter: audio.lm2:15094](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15094) · [liquid.h:4285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4285) · [LMX adapter: audio.lm2:15094](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15094)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_29caad42bcf98604).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4285 (liquid_dsp: firpfb_crcf_write)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4285) · [LMX adapter: audio.lm2:15094](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15094)

- [`audio\dsp\firpfb_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L8387)

  Copy object including all internal objects and state

  **Call shape [`firpfb_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L8387):**

  ```lm2
  audio\dsp\liquid_dsp\firpfb_rrrf_copy(input__q)
  ```

  **C implementation:** [firpfb.proto.c:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirpfb.proto.c&lang=en#line-262)

  Source: [liquid.h:4219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4219) · [LMX adapter: audio.lm2:8381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8381) · [liquid.h:4280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4280) · [LMX adapter: audio.lm2:8381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8381)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f4da3078c8f25cbc).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4280 (liquid_dsp: firpfb_rrrf_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4280) · [LMX adapter: audio.lm2:8381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8381)

- [`audio\dsp\firpfb_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L26686)

  Create firpfb object with _num_filters sub-filters each having exactly _h_len/_num_filters coefficients from an external array of coefficients multiple of _num_filters), _h_len >= _num_filters

  **Call shape [`firpfb_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L26686):**

  ```lm2
  audio\dsp\liquid_dsp\firpfb_rrrf_create(input__num_filters input__h input__h_len)
  ```

  **C implementation:** [firpfb.proto.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirpfb.proto.c&lang=en#line-45)

  Source: [liquid.h:4150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4150) · [LMX adapter: audio.lm2:26675](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26675) · [liquid.h:4280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4280) · [LMX adapter: audio.lm2:26675](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26675)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_df2f9e66c067926b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4280 (liquid_dsp: firpfb_rrrf_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4280) · [LMX adapter: audio.lm2:26675](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26675)

- [`audio\dsp\firpfb_rrrf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L33292)

  Create firpfb object using Kaiser-Bessel windowed sinc filter design method, using default values for cut-off frequency and stop-band attenuation. This is equivalent to: FIRPFB(_create_kaiser)(_M, _m, 0.5, 60.0) which creates a Nyquist filter at the appropriate cut-off frequency.

  **Call shape [`firpfb_rrrf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L33292):**

  ```lm2
  audio\dsp\liquid_dsp\firpfb_rrrf_create_default(input__num_filters input__m)
  ```

  **C implementation:** [firpfb.proto.c:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirpfb.proto.c&lang=en#line-95)

  Source: [liquid.h:4161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4161) · [LMX adapter: audio.lm2:33283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-33283) · [liquid.h:4280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4280) · [LMX adapter: audio.lm2:33283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-33283)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_7ebb5da4e690af2c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4280 (liquid_dsp: firpfb_rrrf_create_default)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4280) · [LMX adapter: audio.lm2:33283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-33283)

- [`audio\dsp\firpfb_rrrf_create_drnyquist`](../../docs/core_catalog/bindings/audio.lm2#L17709)

  Create from square-root derivative Nyquist prototype

  **Call shape [`firpfb_rrrf_create_drnyquist`](../../docs/core_catalog/bindings/audio.lm2#L17709):**

  ```lm2
  audio\dsp\liquid_dsp\firpfb_rrrf_create_drnyquist(input__type input__num_filters input__k input__m input__beta)
  ```

  **C implementation:** [firpfb.proto.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirpfb.proto.c&lang=en#line-179)

  Source: [liquid.h:4194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4194) · [LMX adapter: audio.lm2:17697](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17697) · [liquid.h:4280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4280) · [LMX adapter: audio.lm2:17697](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17697)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ae5772a97400c48a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4280 (liquid_dsp: firpfb_rrrf_create_drnyquist)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4280) · [LMX adapter: audio.lm2:17697](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17697)

- [`audio\dsp\firpfb_rrrf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L27328)

  Create firpfb object using Kaiser-Bessel windowed sinc filter design method

  **Call shape [`firpfb_rrrf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L27328):**

  ```lm2
  audio\dsp\liquid_dsp\firpfb_rrrf_create_kaiser(input__num_filters input__m input__fc input__as)
  ```

  **C implementation:** [firpfb.proto.c:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirpfb.proto.c&lang=en#line-106)

  Source: [liquid.h:4171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4171) · [LMX adapter: audio.lm2:27318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27318) · [liquid.h:4280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4280) · [LMX adapter: audio.lm2:27318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27318)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_87a9c9ee57ae69df).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4280 (liquid_dsp: firpfb_rrrf_create_kaiser)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4280) · [LMX adapter: audio.lm2:27318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27318)

- [`audio\dsp\firpfb_rrrf_create_rnyquist`](../../docs/core_catalog/bindings/audio.lm2#L17719)

  Create firpfb from square-root Nyquist prototype

  **Call shape [`firpfb_rrrf_create_rnyquist`](../../docs/core_catalog/bindings/audio.lm2#L17719):**

  ```lm2
  audio\dsp\liquid_dsp\firpfb_rrrf_create_rnyquist(input__type input__num_filters input__k input__m input__beta)
  ```

  **C implementation:** [firpfb.proto.c:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirpfb.proto.c&lang=en#line-142)

  Source: [liquid.h:4182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4182) · [LMX adapter: audio.lm2:17697](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17697) · [liquid.h:4280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4280) · [LMX adapter: audio.lm2:17697](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17697)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_887e3029a08522b9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4280 (liquid_dsp: firpfb_rrrf_create_rnyquist)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4280) · [LMX adapter: audio.lm2:17697](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17697)

- [`audio\dsp\firpfb_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L8397)

  Destroy firpfb object, freeing all internal memory and destroying all internal objects

  **Call shape [`firpfb_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L8397):**

  ```lm2
  audio\dsp\liquid_dsp\firpfb_rrrf_destroy(input__q)
  ```

  **C implementation:** [firpfb.proto.c:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirpfb.proto.c&lang=en#line-286)

  Source: [liquid.h:4222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4222) · [LMX adapter: audio.lm2:8391](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8391) · [liquid.h:4280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4280) · [LMX adapter: audio.lm2:8391](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8391)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6640c9b7716925c6).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4280 (liquid_dsp: firpfb_rrrf_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4280) · [LMX adapter: audio.lm2:8391](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8391)

- [`audio\dsp\firpfb_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L15227)

  Execute vector dot product on the filter's internal buffer and coefficients using the coefficients from sub-filter at index _i

  **Call shape [`firpfb_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L15227):**

  ```lm2
  audio\dsp\liquid_dsp\firpfb_rrrf_execute(input__q input__i input__y)
  ```

  **C implementation:** [firpfb.proto.c:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirpfb.proto.c&lang=en#line-349)

  Source: [liquid.h:4257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4257) · [LMX adapter: audio.lm2:15216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15216) · [liquid.h:4280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4280) · [LMX adapter: audio.lm2:15216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15216)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_745b5f3bacce4c62).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4280 (liquid_dsp: firpfb_rrrf_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4280) · [LMX adapter: audio.lm2:15216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15216)

- [`audio\dsp\firpfb_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L15265)

  Execute the filter on a block of input samples, all using index _i. In-place operation is permitted (_x and _y may point to the same place in memory)

  **Call shape [`firpfb_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L15265):**

  ```lm2
  audio\dsp\liquid_dsp\firpfb_rrrf_execute_block(input__q input__i input__x input__n input__y)
  ```

  **C implementation:** [firpfb.proto.c:377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirpfb.proto.c&lang=en#line-377)

  Source: [liquid.h:4266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4266) · [LMX adapter: audio.lm2:15250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15250) · [liquid.h:4280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4280) · [LMX adapter: audio.lm2:15250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15250)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2d089bc2cc62f95b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4280 (liquid_dsp: firpfb_rrrf_execute_block)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4280) · [LMX adapter: audio.lm2:15250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15250)

- [`audio\dsp\firpfb_rrrf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L15196)

  Get output scaling for filter

  **Call shape [`firpfb_rrrf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L15196):**

  ```lm2
  audio\dsp\liquid_dsp\firpfb_rrrf_get_scale(input__q input__scale)
  ```

  **C implementation:** [firpfb.proto.c:323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirpfb.proto.c&lang=en#line-323)

  Source: [liquid.h:4235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4235) · [LMX adapter: audio.lm2:15188](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15188) · [liquid.h:4280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4280) · [LMX adapter: audio.lm2:15188](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15188)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_852345377d1cab84).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4280 (liquid_dsp: firpfb_rrrf_get_scale)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4280) · [LMX adapter: audio.lm2:15188](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15188)

- [`audio\dsp\firpfb_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L8403)

  Print firpfb object's parameters to stdout

  **Call shape [`firpfb_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L8403):**

  ```lm2
  audio\dsp\liquid_dsp\firpfb_rrrf_print(input__q)
  ```

  **C implementation:** [firpfb.proto.c:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirpfb.proto.c&lang=en#line-298)

  Source: [liquid.h:4226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4226) · [LMX adapter: audio.lm2:8391](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8391) · [liquid.h:4280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4280) · [LMX adapter: audio.lm2:8391](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8391)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_85d0d641864da446).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4280 (liquid_dsp: firpfb_rrrf_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4280) · [LMX adapter: audio.lm2:8391](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8391)

- [`audio\dsp\firpfb_rrrf_push`](../../docs/core_catalog/bindings/audio.lm2#L15183)

  Push sample into filter object's internal buffer

  **Call shape [`firpfb_rrrf_push`](../../docs/core_catalog/bindings/audio.lm2#L15183):**

  ```lm2
  audio\dsp\liquid_dsp\firpfb_rrrf_push(input__q input__x)
  ```

  **C implementation:** [firpfb.proto.c:331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirpfb.proto.c&lang=en#line-331)

  Source: [liquid.h:4244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4244) · [LMX adapter: audio.lm2:15175](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15175) · [liquid.h:4280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4280) · [LMX adapter: audio.lm2:15175](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15175)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_301c8d3cd0d36450).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4280 (liquid_dsp: firpfb_rrrf_push)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4280) · [LMX adapter: audio.lm2:15175](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15175)

- [`audio\dsp\firpfb_rrrf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L15245)

  Re-create firpfb object of potentially a different length with different coefficients. If the length of the filter does not change, not memory reallocation is invoked. multiple of _num_filters), _h_len >= _num_filters

  **Call shape [`firpfb_rrrf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L15245):**

  ```lm2
  audio\dsp\liquid_dsp\firpfb_rrrf_recreate(input__q input__num_filters input__h input__h_len)
  ```

  **C implementation:** [firpfb.proto.c:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirpfb.proto.c&lang=en#line-234)

  Source: [liquid.h:4206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4206) · [LMX adapter: audio.lm2:15232](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15232) · [liquid.h:4280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4280) · [LMX adapter: audio.lm2:15232](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15232)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6f566bddf06bb44f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4280 (liquid_dsp: firpfb_rrrf_recreate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4280) · [LMX adapter: audio.lm2:15232](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15232)

- [`audio\dsp\firpfb_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L8409)

  Reset firpfb object's internal buffer

  **Call shape [`firpfb_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L8409):**

  ```lm2
  audio\dsp\liquid_dsp\firpfb_rrrf_reset(input__q)
  ```

  **C implementation:** [firpfb.proto.c:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirpfb.proto.c&lang=en#line-309)

  Source: [liquid.h:4241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4241) · [LMX adapter: audio.lm2:8391](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8391) · [liquid.h:4280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4280) · [LMX adapter: audio.lm2:8391](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8391)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_75100551d0ef1780).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4280 (liquid_dsp: firpfb_rrrf_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4280) · [LMX adapter: audio.lm2:8391](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8391)

- [`audio\dsp\firpfb_rrrf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L15171)

  Set output scaling for filter

  **Call shape [`firpfb_rrrf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L15171):**

  ```lm2
  audio\dsp\liquid_dsp\firpfb_rrrf_set_scale(input__q input__scale)
  ```

  **C implementation:** [firpfb.proto.c:315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirpfb.proto.c&lang=en#line-315)

  Source: [liquid.h:4229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4229) · [LMX adapter: audio.lm2:15163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15163) · [liquid.h:4280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4280) · [LMX adapter: audio.lm2:15163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15163)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_79bc27dd013805d1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4280 (liquid_dsp: firpfb_rrrf_set_scale)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4280) · [LMX adapter: audio.lm2:15163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15163)

- [`audio\dsp\firpfb_rrrf_write`](../../docs/core_catalog/bindings/audio.lm2#L15211)

  Write a block of samples into object's internal buffer

  **Call shape [`firpfb_rrrf_write`](../../docs/core_catalog/bindings/audio.lm2#L15211):**

  ```lm2
  audio\dsp\liquid_dsp\firpfb_rrrf_write(input__q input__x input__n)
  ```

  **C implementation:** [firpfb.proto.c:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirpfb.proto.c&lang=en#line-338)

  Source: [liquid.h:4250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4250) · [LMX adapter: audio.lm2:15201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15201) · [liquid.h:4280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4280) · [LMX adapter: audio.lm2:15201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15201)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_822a6e42c212bc57).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4280 (liquid_dsp: firpfb_rrrf_write)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4280) · [LMX adapter: audio.lm2:15201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15201)

<a id="family-dsp-firpfbch"></a>
### Channel analysis and synthesis

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_M`, `_m` | Channel count and filter-prototype semi-length. |
| `_x`, `_y` | Channel-analysis/synthesis buffers. `firpfbch` processes M-sample blocks; `firpfbch2` has M/2 samples on one side and M on the other. |
| `_h`, `_p` | `_p` is the coefficient count per channel; `_h` contains `_M × _p` prototype coefficients. |
| `_type`, `_ftype`, `_beta`, `_As` | Analysis/synthesis mode, prototype type, roll-off and attenuation in dB. |

- [`audio\dsp\firpfbch2_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L8432)

  Copy object recursively including all internal objects and state

  **Call shape [`firpfbch2_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L8432):**

  ```lm2
  audio\dsp\liquid_dsp\firpfbch2_crcf_copy(input__q)
  ```

  **C implementation:** [firpfbch2.proto.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Ffirpfbch2.proto.c&lang=en#line-179)

  Source: [liquid.h:9584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9584) · [LMX adapter: audio.lm2:8426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8426) · [liquid.h:9615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9615) · [LMX adapter: audio.lm2:8426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8426)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b6fa894d8b483d68).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:9615 (liquid_dsp: firpfbch2_crcf_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9615) · [LMX adapter: audio.lm2:8426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8426)

- [`audio\dsp\firpfbch2_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L17555)

  Create firpfbch2 object with prototype filter from external coefficients

  **Call shape [`firpfbch2_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L17555):**

  ```lm2
  audio\dsp\liquid_dsp\firpfbch2_crcf_create(input__type input__M input__m input__h)
  ```

  **C implementation:** [firpfbch2.proto.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Ffirpfbch2.proto.c&lang=en#line-68)

  Source: [liquid.h:9563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9563) · [LMX adapter: audio.lm2:17544](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17544) · [liquid.h:9615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9615) · [LMX adapter: audio.lm2:17544](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17544)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_dda3496480d32a7a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:9615 (liquid_dsp: firpfbch2_crcf_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9615) · [LMX adapter: audio.lm2:17544](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17544)

- [`audio\dsp\firpfbch2_crcf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L17221)

  Create firpfbch2 object using Kaiser window prototype

  **Call shape [`firpfbch2_crcf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L17221):**

  ```lm2
  audio\dsp\liquid_dsp\firpfbch2_crcf_create_kaiser(input__type input__M input__m input__As)
  ```

  **C implementation:** [firpfbch2.proto.c:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Ffirpfbch2.proto.c&lang=en#line-132)

  Source: [liquid.h:9574](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9574) · [LMX adapter: audio.lm2:17210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17210) · [liquid.h:9615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9615) · [LMX adapter: audio.lm2:17210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17210)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d3b397b9b888e1f7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:9615 (liquid_dsp: firpfbch2_crcf_create_kaiser)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9615) · [LMX adapter: audio.lm2:17210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17210)

- [`audio\dsp\firpfbch2_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L8442)

  Destroy firpfbch2 object, freeing internal memory

  **Call shape [`firpfbch2_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L8442):**

  ```lm2
  audio\dsp\liquid_dsp\firpfbch2_crcf_destroy(input__q)
  ```

  **C implementation:** [firpfbch2.proto.c:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Ffirpfbch2.proto.c&lang=en#line-212)

  Source: [liquid.h:9587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9587) · [LMX adapter: audio.lm2:8436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8436) · [liquid.h:9615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9615) · [LMX adapter: audio.lm2:8436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8436)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_83a75b4ff76f403f).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:9615 (liquid_dsp: firpfbch2_crcf_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9615) · [LMX adapter: audio.lm2:8436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8436)

- [`audio\dsp\firpfbch2_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L15279)

  Execute filterbank channelizer LIQUID_ANALYZER: input: M/2, output: M LIQUID_SYNTHESIZER: input: M, output: M/2

  **Call shape [`firpfbch2_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L15279):**

  ```lm2
  audio\dsp\liquid_dsp\firpfbch2_crcf_execute(input__q input__x input__y)
  ```

  **C implementation:** [firpfbch2.proto.c:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Ffirpfbch2.proto.c&lang=en#line-382)

  Source: [liquid.h:9605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9605) · [LMX adapter: audio.lm2:15270](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15270) · [liquid.h:9615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9615) · [LMX adapter: audio.lm2:15270](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15270)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_86de8c1f934bdb97).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:9615 (liquid_dsp: firpfbch2_crcf_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9615) · [LMX adapter: audio.lm2:15270](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15270)

- [`audio\dsp\firpfbch2_crcf_get_M`](../../docs/core_catalog/bindings/audio.lm2#L8470)

  Get number of channels, M

  **Call shape [`firpfbch2_crcf_get_M`](../../docs/core_catalog/bindings/audio.lm2#L8470):**

  ```lm2
  audio\dsp\liquid_dsp\firpfbch2_crcf_get_M(input__q)
  ```

  **C implementation:** [firpfbch2.proto.c:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Ffirpfbch2.proto.c&lang=en#line-271)

  Source: [liquid.h:9599](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9599) · [LMX adapter: audio.lm2:8464](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8464) · [liquid.h:9615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9615) · [LMX adapter: audio.lm2:8464](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8464)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5aa18c15ba00ddfd).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:9615 (liquid_dsp: firpfbch2_crcf_get_M)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9615) · [LMX adapter: audio.lm2:8464](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8464)

- [`audio\dsp\firpfbch2_crcf_get_m`](../../docs/core_catalog/bindings/audio.lm2#L8476)

  Get prototype filter semi-length, m

  **Call shape [`firpfbch2_crcf_get_m`](../../docs/core_catalog/bindings/audio.lm2#L8476):**

  ```lm2
  audio\dsp\liquid_dsp\firpfbch2_crcf_get_m(input__q)
  ```

  **C implementation:** [firpfbch2.proto.c:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Ffirpfbch2.proto.c&lang=en#line-277)

  Source: [liquid.h:9602](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9602) · [LMX adapter: audio.lm2:8464](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8464) · [liquid.h:9615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9615) · [LMX adapter: audio.lm2:8464](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8464)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3d2c4149566306d2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:9615 (liquid_dsp: firpfbch2_crcf_get_m)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9615) · [LMX adapter: audio.lm2:8464](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8464)

- [`audio\dsp\firpfbch2_crcf_get_type`](../../docs/core_catalog/bindings/audio.lm2#L8448)

  Get type, either LIQUID_ANALYZER or LIQUID_SYNTHESIZER

  **Call shape [`firpfbch2_crcf_get_type`](../../docs/core_catalog/bindings/audio.lm2#L8448):**

  ```lm2
  audio\dsp\liquid_dsp\firpfbch2_crcf_get_type(input__q)
  ```

  **C implementation:** [firpfbch2.proto.c:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Ffirpfbch2.proto.c&lang=en#line-265)

  Source: [liquid.h:9596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9596) · [LMX adapter: audio.lm2:8436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8436) · [liquid.h:9615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9615) · [LMX adapter: audio.lm2:8436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8436)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_919a5765ef357e4b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:9615 (liquid_dsp: firpfbch2_crcf_get_type)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9615) · [LMX adapter: audio.lm2:8436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8436)

- [`audio\dsp\firpfbch2_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L8454)

  Print firpfbch2 object internals

  **Call shape [`firpfbch2_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L8454):**

  ```lm2
  audio\dsp\liquid_dsp\firpfbch2_crcf_print(input__q)
  ```

  **C implementation:** [firpfbch2.proto.c:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Ffirpfbch2.proto.c&lang=en#line-256)

  Source: [liquid.h:9593](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9593) · [LMX adapter: audio.lm2:8436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8436) · [liquid.h:9615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9615) · [LMX adapter: audio.lm2:8436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8436)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6f25e83d0e85efb6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:9615 (liquid_dsp: firpfbch2_crcf_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9615) · [LMX adapter: audio.lm2:8436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8436)

- [`audio\dsp\firpfbch2_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L8460)

  Reset firpfbch2 object internals

  **Call shape [`firpfbch2_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L8460):**

  ```lm2
  audio\dsp\liquid_dsp\firpfbch2_crcf_reset(input__q)
  ```

  **C implementation:** [firpfbch2.proto.c:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Ffirpfbch2.proto.c&lang=en#line-240)

  Source: [liquid.h:9590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9590) · [LMX adapter: audio.lm2:8436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8436) · [liquid.h:9615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9615) · [LMX adapter: audio.lm2:8436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8436)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3304d2ce9163f17d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:9615 (liquid_dsp: firpfbch2_crcf_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9615) · [LMX adapter: audio.lm2:8436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8436)

- [`audio\dsp\firpfbch_cccf_analyzer_execute`](../../docs/core_catalog/bindings/audio.lm2#L15293)

  Execute filterbank as analyzer on block of samples

  **Call shape [`firpfbch_cccf_analyzer_execute`](../../docs/core_catalog/bindings/audio.lm2#L15293):**

  ```lm2
  audio\dsp\liquid_dsp\firpfbch_cccf_analyzer_execute(input__q input__x input__y)
  ```

  **C implementation:** [firpfbch.proto.c:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Ffirpfbch.proto.c&lang=en#line-313)

  Source: [liquid.h:9525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9525) · [LMX adapter: audio.lm2:15284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15284) · [liquid.h:9539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9539) · [LMX adapter: audio.lm2:15284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15284)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a033093e476fed81).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:9539 (liquid_dsp: firpfbch_cccf_analyzer_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9539) · [LMX adapter: audio.lm2:15284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15284)

- [`audio\dsp\firpfbch_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L17586)

  Create finite impulse response polyphase filter-bank channelizer object from external coefficients

  **Call shape [`firpfbch_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L17586):**

  ```lm2
  audio\dsp\liquid_dsp\firpfbch_cccf_create(input__type input__M input__p input__h)
  ```

  **C implementation:** [firpfbch.proto.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Ffirpfbch.proto.c&lang=en#line-69)

  Source: [liquid.h:9473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9473) · [LMX adapter: audio.lm2:17575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17575) · [liquid.h:9539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9539) · [LMX adapter: audio.lm2:17575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17575)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_7d78560a1c02c9bb).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:9539 (liquid_dsp: firpfbch_cccf_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9539) · [LMX adapter: audio.lm2:17575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17575)

- [`audio\dsp\firpfbch_cccf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L17236)

  Create FIR polyphase filterbank channelizer object with prototype filter based on windowed Kaiser design

  **Call shape [`firpfbch_cccf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L17236):**

  ```lm2
  audio\dsp\liquid_dsp\firpfbch_cccf_create_kaiser(input__type input__M input__m input__As)
  ```

  **C implementation:** [firpfbch.proto.c:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Ffirpfbch.proto.c&lang=en#line-141)

  Source: [liquid.h:9484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9484) · [LMX adapter: audio.lm2:17225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17225) · [liquid.h:9539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9539) · [LMX adapter: audio.lm2:17225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17225)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b45d70ec22528dcc).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:9539 (liquid_dsp: firpfbch_cccf_create_kaiser)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9539) · [LMX adapter: audio.lm2:17225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17225)

- [`audio\dsp\firpfbch_cccf_create_rnyquist`](../../docs/core_catalog/bindings/audio.lm2#L17487)

  Create FIR polyphase filterbank channelizer object with prototype root-Nyquist filter

  **Call shape [`firpfbch_cccf_create_rnyquist`](../../docs/core_catalog/bindings/audio.lm2#L17487):**

  ```lm2
  audio\dsp\liquid_dsp\firpfbch_cccf_create_rnyquist(input__type input__M input__m input__beta input__ftype)
  ```

  **C implementation:** [firpfbch.proto.c:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Ffirpfbch.proto.c&lang=en#line-183)

  Source: [liquid.h:9495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9495) · [LMX adapter: audio.lm2:17474](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17474) · [liquid.h:9539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9539) · [LMX adapter: audio.lm2:17474](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17474)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_de8dc143be16cc6f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:9539 (liquid_dsp: firpfbch_cccf_create_rnyquist)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9539) · [LMX adapter: audio.lm2:17474](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17474)

- [`audio\dsp\firpfbch_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L8499)

  Destroy firpfbch object

  **Call shape [`firpfbch_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L8499):**

  ```lm2
  audio\dsp\liquid_dsp\firpfbch_cccf_destroy(input__q)
  ```

  **C implementation:** [firpfbch.proto.c:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Ffirpfbch.proto.c&lang=en#line-225)

  Source: [liquid.h:9508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9508) · [LMX adapter: audio.lm2:8493](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8493) · [liquid.h:9539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9539) · [LMX adapter: audio.lm2:8493](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8493)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e993a4d58afa3d9c).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:9539 (liquid_dsp: firpfbch_cccf_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9539) · [LMX adapter: audio.lm2:8493](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8493)

- [`audio\dsp\firpfbch_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L8505)

  Print firpfbch internal parameters to stdout

  **Call shape [`firpfbch_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L8505):**

  ```lm2
  audio\dsp\liquid_dsp\firpfbch_cccf_print(input__q)
  ```

  **C implementation:** [firpfbch.proto.c:264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Ffirpfbch.proto.c&lang=en#line-264)

  Source: [liquid.h:9514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9514) · [LMX adapter: audio.lm2:8493](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8493) · [liquid.h:9539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9539) · [LMX adapter: audio.lm2:8493](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8493)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5737dda9e08ac93e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:9539 (liquid_dsp: firpfbch_cccf_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9539) · [LMX adapter: audio.lm2:8493](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8493)

- [`audio\dsp\firpfbch_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L8511)

  Clear/reset firpfbch internal state

  **Call shape [`firpfbch_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L8511):**

  ```lm2
  audio\dsp\liquid_dsp\firpfbch_cccf_reset(input__q)
  ```

  **C implementation:** [firpfbch.proto.c:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Ffirpfbch.proto.c&lang=en#line-251)

  Source: [liquid.h:9511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9511) · [LMX adapter: audio.lm2:8493](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8493) · [liquid.h:9539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9539) · [LMX adapter: audio.lm2:8493](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8493)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_821684fecf3cab3b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:9539 (liquid_dsp: firpfbch_cccf_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9539) · [LMX adapter: audio.lm2:8493](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8493)

- [`audio\dsp\firpfbch_cccf_synthesizer_execute`](../../docs/core_catalog/bindings/audio.lm2#L15301)

  Execute filterbank as synthesizer on block of samples

  **Call shape [`firpfbch_cccf_synthesizer_execute`](../../docs/core_catalog/bindings/audio.lm2#L15301):**

  ```lm2
  audio\dsp\liquid_dsp\firpfbch_cccf_synthesizer_execute(input__q input__x input__y)
  ```

  <a id="worked-capi_c9859e51e3df01aa"></a>
  **LMX example · `firpfbch_cccf_synthesizer_execute`**

  Feed one complex symbol from each channel into the filter bank. Reserve one output sample per channel in `outputSamples`.

  ```lm2
  int:
      status := audio\dsp\liquid_dsp\firpfbch_cccf_synthesizer_execute(bank channelSymbols outputSamples)
      ready := status = 0
  ```

  A zero status means `outputSamples` holds the next block of samples for the combined signal.

  **C implementation:** [firpfbch.proto.c:280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Ffirpfbch.proto.c&lang=en#line-280)

  Source: [liquid.h:9517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9517) · [LMX adapter: audio.lm2:15284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15284) · [liquid.h:9539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9539) · [LMX adapter: audio.lm2:15284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15284)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c9859e51e3df01aa).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:9539 (liquid_dsp: firpfbch_cccf_synthesizer_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9539) · [LMX adapter: audio.lm2:15284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15284)

- [`audio\dsp\firpfbch_crcf_analyzer_execute`](../../docs/core_catalog/bindings/audio.lm2#L15315)

  Execute filterbank as analyzer on block of samples

  **Call shape [`firpfbch_crcf_analyzer_execute`](../../docs/core_catalog/bindings/audio.lm2#L15315):**

  ```lm2
  audio\dsp\liquid_dsp\firpfbch_crcf_analyzer_execute(input__q input__x input__y)
  ```

  **C implementation:** [firpfbch.proto.c:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Ffirpfbch.proto.c&lang=en#line-313)

  Source: [liquid.h:9525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9525) · [LMX adapter: audio.lm2:15306](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15306) · [liquid.h:9534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9534) · [LMX adapter: audio.lm2:15306](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15306)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3494704b45ec0aa6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:9534 (liquid_dsp: firpfbch_crcf_analyzer_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9534) · [LMX adapter: audio.lm2:15306](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15306)

- [`audio\dsp\firpfbch_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L17570)

  Create finite impulse response polyphase filter-bank channelizer object from external coefficients

  **Call shape [`firpfbch_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L17570):**

  ```lm2
  audio\dsp\liquid_dsp\firpfbch_crcf_create(input__type input__M input__p input__h)
  ```

  **C implementation:** [firpfbch.proto.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Ffirpfbch.proto.c&lang=en#line-69)

  Source: [liquid.h:9473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9473) · [LMX adapter: audio.lm2:17559](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17559) · [liquid.h:9534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9534) · [LMX adapter: audio.lm2:17559](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17559)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c838dc848e42c8f0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:9534 (liquid_dsp: firpfbch_crcf_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9534) · [LMX adapter: audio.lm2:17559](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17559)

- [`audio\dsp\firpfbch_crcf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L17251)

  Create FIR polyphase filterbank channelizer object with prototype filter based on windowed Kaiser design

  **Call shape [`firpfbch_crcf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L17251):**

  ```lm2
  audio\dsp\liquid_dsp\firpfbch_crcf_create_kaiser(input__type input__M input__m input__As)
  ```

  **C implementation:** [firpfbch.proto.c:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Ffirpfbch.proto.c&lang=en#line-141)

  Source: [liquid.h:9484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9484) · [LMX adapter: audio.lm2:17240](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17240) · [liquid.h:9534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9534) · [LMX adapter: audio.lm2:17240](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17240)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_8d00a9492c657a5e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:9534 (liquid_dsp: firpfbch_crcf_create_kaiser)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9534) · [LMX adapter: audio.lm2:17240](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17240)

- [`audio\dsp\firpfbch_crcf_create_rnyquist`](../../docs/core_catalog/bindings/audio.lm2#L17504)

  Create FIR polyphase filterbank channelizer object with prototype root-Nyquist filter

  **Call shape [`firpfbch_crcf_create_rnyquist`](../../docs/core_catalog/bindings/audio.lm2#L17504):**

  ```lm2
  audio\dsp\liquid_dsp\firpfbch_crcf_create_rnyquist(input__type input__M input__m input__beta input__ftype)
  ```

  **C implementation:** [firpfbch.proto.c:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Ffirpfbch.proto.c&lang=en#line-183)

  Source: [liquid.h:9495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9495) · [LMX adapter: audio.lm2:17491](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17491) · [liquid.h:9534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9534) · [LMX adapter: audio.lm2:17491](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17491)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1255322d560564b9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:9534 (liquid_dsp: firpfbch_crcf_create_rnyquist)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9534) · [LMX adapter: audio.lm2:17491](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17491)

- [`audio\dsp\firpfbch_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L8534)

  Destroy firpfbch object

  **Call shape [`firpfbch_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L8534):**

  ```lm2
  audio\dsp\liquid_dsp\firpfbch_crcf_destroy(input__q)
  ```

  **C implementation:** [firpfbch.proto.c:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Ffirpfbch.proto.c&lang=en#line-225)

  Source: [liquid.h:9508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9508) · [LMX adapter: audio.lm2:8528](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8528) · [liquid.h:9534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9534) · [LMX adapter: audio.lm2:8528](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8528)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3418df1ccd5df5a5).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:9534 (liquid_dsp: firpfbch_crcf_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9534) · [LMX adapter: audio.lm2:8528](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8528)

- [`audio\dsp\firpfbch_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L8540)

  Print firpfbch internal parameters to stdout

  **Call shape [`firpfbch_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L8540):**

  ```lm2
  audio\dsp\liquid_dsp\firpfbch_crcf_print(input__q)
  ```

  **C implementation:** [firpfbch.proto.c:264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Ffirpfbch.proto.c&lang=en#line-264)

  Source: [liquid.h:9514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9514) · [LMX adapter: audio.lm2:8528](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8528) · [liquid.h:9534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9534) · [LMX adapter: audio.lm2:8528](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8528)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_cca54de91dd328ca).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:9534 (liquid_dsp: firpfbch_crcf_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9534) · [LMX adapter: audio.lm2:8528](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8528)

- [`audio\dsp\firpfbch_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L8546)

  Clear/reset firpfbch internal state

  **Call shape [`firpfbch_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L8546):**

  ```lm2
  audio\dsp\liquid_dsp\firpfbch_crcf_reset(input__q)
  ```

  **C implementation:** [firpfbch.proto.c:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Ffirpfbch.proto.c&lang=en#line-251)

  Source: [liquid.h:9511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9511) · [LMX adapter: audio.lm2:8528](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8528) · [liquid.h:9534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9534) · [LMX adapter: audio.lm2:8528](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8528)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_dcfea3bef9f0db94).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:9534 (liquid_dsp: firpfbch_crcf_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9534) · [LMX adapter: audio.lm2:8528](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8528)

- [`audio\dsp\firpfbch_crcf_synthesizer_execute`](../../docs/core_catalog/bindings/audio.lm2#L15323)

  Execute filterbank as synthesizer on block of samples

  **Call shape [`firpfbch_crcf_synthesizer_execute`](../../docs/core_catalog/bindings/audio.lm2#L15323):**

  ```lm2
  audio\dsp\liquid_dsp\firpfbch_crcf_synthesizer_execute(input__q input__x input__y)
  ```

  **C implementation:** [firpfbch.proto.c:280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Ffirpfbch.proto.c&lang=en#line-280)

  Source: [liquid.h:9517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9517) · [LMX adapter: audio.lm2:15306](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15306) · [liquid.h:9534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9534) · [LMX adapter: audio.lm2:15306](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15306)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5890fdaa517f0052).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:9534 (liquid_dsp: firpfbch_crcf_synthesizer_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9534) · [LMX adapter: audio.lm2:15306](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15306)

<a id="family-dsp-firpfbchr"></a>
### Rational-rate channel filter bank

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_chans`, `_decim` | Channel count P and decimation factor M: each step processes M input and P output samples. |
| `_x`, `_y` | Input buffer of M samples and output buffer of P samples. |
| `_m`, `_h`, `_as` | Prototype semi-length, coefficients or required attenuation in dB. |

- [`audio\dsp\firpfbchr_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L27782)

  Create rational rate resampling channelizer (firpfbchr) object by specifying filter coefficients directly

  **Call shape [`firpfbchr_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L27782):**

  ```lm2
  audio\dsp\liquid_dsp\firpfbchr_crcf_create(input__chans input__decim input__m input__h)
  ```

  **C implementation:** [firpfbchr.proto.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Ffirpfbchr.proto.c&lang=en#line-62)

  Source: [liquid.h:9633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9633) · [LMX adapter: audio.lm2:27772](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27772) · [liquid.h:9695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9695) · [LMX adapter: audio.lm2:27772](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27772)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f9f40cfaaa51cdaa).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:9695 (liquid_dsp: firpfbchr_crcf_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9695) · [LMX adapter: audio.lm2:27772](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27772)

- [`audio\dsp\firpfbchr_crcf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L27715)

  Create rational rate resampling channelizer (firpfbchr) object by specifying filter design parameters for Kaiser prototype

  **Call shape [`firpfbchr_crcf_create_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L27715):**

  ```lm2
  audio\dsp\liquid_dsp\firpfbchr_crcf_create_kaiser(input__chans input__decim input__m input__as)
  ```

  **C implementation:** [firpfbchr.proto.c:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Ffirpfbchr.proto.c&lang=en#line-125)

  Source: [liquid.h:9644](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9644) · [LMX adapter: audio.lm2:27704](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27704) · [liquid.h:9695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9695) · [LMX adapter: audio.lm2:27704](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27704)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_71aa99c2dcca7581).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:9695 (liquid_dsp: firpfbchr_crcf_create_kaiser)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9695) · [LMX adapter: audio.lm2:27704](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27704)

- [`audio\dsp\firpfbchr_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L8569)

  Destroy firpfbchr object, freeing internal memory

  **Call shape [`firpfbchr_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L8569):**

  ```lm2
  audio\dsp\liquid_dsp\firpfbchr_crcf_destroy(input__q)
  ```

  **C implementation:** [firpfbchr.proto.c:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Ffirpfbchr.proto.c&lang=en#line-173)

  Source: [liquid.h:9655](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9655) · [LMX adapter: audio.lm2:8563](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8563) · [liquid.h:9695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9695) · [LMX adapter: audio.lm2:8563](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8563)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5e6e951c4308b253).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:9695 (liquid_dsp: firpfbchr_crcf_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9695) · [LMX adapter: audio.lm2:8563](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8563)

- [`audio\dsp\firpfbchr_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L15348)

  Execute filterbank channelizer, writing complex baseband samples for each channel into output array

  **Call shape [`firpfbchr_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L15348):**

  ```lm2
  audio\dsp\liquid_dsp\firpfbchr_crcf_execute(input__q input__y)
  ```

  **C implementation:** [firpfbchr.proto.c:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Ffirpfbchr.proto.c&lang=en#line-270)

  Source: [liquid.h:9687](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9687) · [LMX adapter: audio.lm2:15340](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15340) · [liquid.h:9695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9695) · [LMX adapter: audio.lm2:15340](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15340)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1b3417ab3583f196).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:9695 (liquid_dsp: firpfbchr_crcf_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9695) · [LMX adapter: audio.lm2:15340](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15340)

- [`audio\dsp\firpfbchr_crcf_get_M`](../../docs/core_catalog/bindings/audio.lm2#L8590)

  **Call shape [`firpfbchr_crcf_get_M`](../../docs/core_catalog/bindings/audio.lm2#L8590):**

  ```lm2
  audio\dsp\liquid_dsp\firpfbchr_crcf_get_M(input__q)
  ```

  **C implementation:** [firpfbchr.proto.c:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Ffirpfbchr.proto.c&lang=en#line-220)

  Source: [liquid.h:9695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9695) · [LMX adapter: audio.lm2:8585](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8585)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_506eff188a99df02).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:9695 (liquid_dsp: firpfbchr_crcf_get_M)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9695) · [LMX adapter: audio.lm2:8585](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8585)

- [`audio\dsp\firpfbchr_crcf_get_P`](../../docs/core_catalog/bindings/audio.lm2#L8595)

  **Call shape [`firpfbchr_crcf_get_P`](../../docs/core_catalog/bindings/audio.lm2#L8595):**

  ```lm2
  audio\dsp\liquid_dsp\firpfbchr_crcf_get_P(input__q)
  ```

  **C implementation:** [firpfbchr.proto.c:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Ffirpfbchr.proto.c&lang=en#line-232)

  Source: [liquid.h:9695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9695) · [LMX adapter: audio.lm2:8585](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8585)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_29f0841e33490f72).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:9695 (liquid_dsp: firpfbchr_crcf_get_P)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9695) · [LMX adapter: audio.lm2:8585](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8585)

- [`audio\dsp\firpfbchr_crcf_get_decim_rate`](../../docs/core_catalog/bindings/audio.lm2#L8601)

  Get decimation factor for channelizer

  **Call shape [`firpfbchr_crcf_get_decim_rate`](../../docs/core_catalog/bindings/audio.lm2#L8601):**

  ```lm2
  audio\dsp\liquid_dsp\firpfbchr_crcf_get_decim_rate(input__q)
  ```

  <a id="worked-capi_f43c1c88e2a410bc"></a>
  **LMX example · `firpfbchr_crcf_get_decim_rate`**

  Compare the result of `firpfbchr_crcf_get_decim_rate` with a threshold of 16, including the boundary.

  ```lm2
  uint: measured := audio\dsp\liquid_dsp\firpfbchr_crcf_get_decim_rate(_q)
  int: atLeast16 := measured >= 16
  ```

  The test is false for 15 and true for 16. The measured value remains available.

  **C implementation:** [firpfbchr.proto.c:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Ffirpfbchr.proto.c&lang=en#line-238)

  Source: [liquid.h:9675](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9675) · [LMX adapter: audio.lm2:8585](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8585) · [liquid.h:9695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9695) · [LMX adapter: audio.lm2:8585](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8585)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f43c1c88e2a410bc).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:9695 (liquid_dsp: firpfbchr_crcf_get_decim_rate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9695) · [LMX adapter: audio.lm2:8585](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8585)

- [`audio\dsp\firpfbchr_crcf_get_m`](../../docs/core_catalog/bindings/audio.lm2#L8607)

  get semi-length to channelizer filter prototype

  **Call shape [`firpfbchr_crcf_get_m`](../../docs/core_catalog/bindings/audio.lm2#L8607):**

  ```lm2
  audio\dsp\liquid_dsp\firpfbchr_crcf_get_m(input__q)
  ```

  **C implementation:** [firpfbchr.proto.c:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Ffirpfbchr.proto.c&lang=en#line-244)

  Source: [liquid.h:9678](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9678) · [LMX adapter: audio.lm2:8585](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8585) · [liquid.h:9695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9695) · [LMX adapter: audio.lm2:8585](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8585)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_eaaaad35b1e55b72).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:9695 (liquid_dsp: firpfbchr_crcf_get_m)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9695) · [LMX adapter: audio.lm2:8585](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8585)

- [`audio\dsp\firpfbchr_crcf_get_num_channels`](../../docs/core_catalog/bindings/audio.lm2#L8613)

  Get number of output channels to channelizer

  **Call shape [`firpfbchr_crcf_get_num_channels`](../../docs/core_catalog/bindings/audio.lm2#L8613):**

  ```lm2
  audio\dsp\liquid_dsp\firpfbchr_crcf_get_num_channels(input__q)
  ```

  **C implementation:** [firpfbchr.proto.c:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Ffirpfbchr.proto.c&lang=en#line-226)

  Source: [liquid.h:9668](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9668) · [LMX adapter: audio.lm2:8585](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8585) · [liquid.h:9695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9695) · [LMX adapter: audio.lm2:8585](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8585)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c89a9276c3afaa62).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:9695 (liquid_dsp: firpfbchr_crcf_get_num_channels)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9695) · [LMX adapter: audio.lm2:8585](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8585)

- [`audio\dsp\firpfbchr_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L8575)

  Print firpfbchr object internals to stdout

  **Call shape [`firpfbchr_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L8575):**

  ```lm2
  audio\dsp\liquid_dsp\firpfbchr_crcf_print(input__q)
  ```

  **C implementation:** [firpfbchr.proto.c:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Ffirpfbchr.proto.c&lang=en#line-212)

  Source: [liquid.h:9661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9661) · [LMX adapter: audio.lm2:8563](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8563) · [liquid.h:9695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9695) · [LMX adapter: audio.lm2:8563](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8563)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_92ec3259b7c0c77b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:9695 (liquid_dsp: firpfbchr_crcf_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9695) · [LMX adapter: audio.lm2:8563](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8563)

- [`audio\dsp\firpfbchr_crcf_push`](../../docs/core_catalog/bindings/audio.lm2#L15336)

  Push buffer of samples into filter bank

  **Call shape [`firpfbchr_crcf_push`](../../docs/core_catalog/bindings/audio.lm2#L15336):**

  ```lm2
  audio\dsp\liquid_dsp\firpfbchr_crcf_push(input__q input__x)
  ```

  **C implementation:** [firpfbchr.proto.c:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Ffirpfbchr.proto.c&lang=en#line-252)

  Source: [liquid.h:9681](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9681) · [LMX adapter: audio.lm2:15328](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15328) · [liquid.h:9695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9695) · [LMX adapter: audio.lm2:15328](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15328)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_8641921198684b19).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:9695 (liquid_dsp: firpfbchr_crcf_push)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9695) · [LMX adapter: audio.lm2:15328](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15328)

- [`audio\dsp\firpfbchr_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L8581)

  Reset firpfbchr object internal state and buffers

  **Call shape [`firpfbchr_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L8581):**

  ```lm2
  audio\dsp\liquid_dsp\firpfbchr_crcf_reset(input__q)
  ```

  **C implementation:** [firpfbchr.proto.c:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmultichannel%2Fsrc%2Ffirpfbchr.proto.c&lang=en#line-198)

  Source: [liquid.h:9658](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9658) · [LMX adapter: audio.lm2:8563](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8563) · [liquid.h:9695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9695) · [LMX adapter: audio.lm2:8563](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8563)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_05b599698677029f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:9695 (liquid_dsp: firpfbchr_crcf_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9695) · [LMX adapter: audio.lm2:8563](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8563)

[All operator groups](../operators.en.md) · [Signal processing](audio-dsp.en.md)
