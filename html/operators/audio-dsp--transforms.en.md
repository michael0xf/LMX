# Spectral transforms

Spectral transforms — the liquid-dsp library.

[All operator groups](../operators.en.md) · [Signal processing](audio-dsp.en.md)

An **adapter** is an LMX method that passes arguments to an external library function. Tables use that function's parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `audio.dsp`.

FFT converts a block between time and frequency representations. Spectrum analyzers accumulate estimates across successive blocks; spectrogram and waterfall operations also relate the spectrum to time.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| liquid-dsp | [Help](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lm2) · [Example](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#example) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L4719) | Streaming filters, modulation, resampling and signal-processing primitives. |

<a id="purpose-transforms"></a>
## Spectral transforms

Transform signals and estimate their spectral characteristics.


<a id="family-dsp-asgram"></a>
### Text spectrum display

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_nfft` | Number of spectral bins and width of the ASCII line. |
| `_x`, `_n` | Input `_x` and output `_y` samples; block forms process `_n` elements. |
| `_ascii`, `_peakval`, `_peakfreq` | Output line and peak values: level in dB and normalized frequency. |
| `_ref`, `_div` | ASCII reference level and scale step in dB. |

- [`audio.dsp\asgramcf_autoscale_disable`](../../docs/core_catalog/bindings/audio.lm2#L5226)

  Disable automatic display scaling based on noise floor estimation

  **Call shape [`asgramcf_autoscale_disable`](../../docs/core_catalog/bindings/audio.lm2#L5226):**

  ```lm2
  audio.dsp\liquid_dsp\asgramcf_autoscale_disable(input__q)
  ```

  **C implementation:** [asgram.proto.c:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fasgram.proto.c&lang=en#line-137)

  Source: [liquid.h:2377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2377) · [LMX adapter: audio.lm2:5220](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5220) · [liquid.h:2428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2428) · [LMX adapter: audio.lm2:5220](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5220)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_428ca2c7d43b819d).

  <a id="reading-method-capi_428ca2c7d43b819d"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\asgramcf_autoscale_enable`](../../docs/core_catalog/bindings/audio.lm2#L5232)

  Enable automatic display scaling based on noise floor estimation

  **Call shape [`asgramcf_autoscale_enable`](../../docs/core_catalog/bindings/audio.lm2#L5232):**

  ```lm2
  audio.dsp\liquid_dsp\asgramcf_autoscale_enable(input__q)
  ```

  **C implementation:** [asgram.proto.c:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fasgram.proto.c&lang=en#line-130)

  Source: [liquid.h:2374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2374) · [LMX adapter: audio.lm2:5220](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5220) · [liquid.h:2428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2428) · [LMX adapter: audio.lm2:5220](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5220)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e87d8b230d85c91d).

  <a id="reading-method-capi_e87d8b230d85c91d"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\asgramcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L5216)

  Copy object including all internal objects and state

  **Call shape [`asgramcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L5216):**

  ```lm2
  audio.dsp\liquid_dsp\asgramcf_copy(input__q)
  ```

  **C implementation:** [asgram.proto.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fasgram.proto.c&lang=en#line-85)

  Source: [liquid.h:2365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2365) · [LMX adapter: audio.lm2:5210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5210) · [liquid.h:2428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2428) · [LMX adapter: audio.lm2:5210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5210)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b753a3c055cb6de2).

  <a id="reading-method-capi_b753a3c055cb6de2"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\asgramcf_create`](../../docs/core_catalog/bindings/audio.lm2#L31026)

  Create asgram object with size _nfft

  **Call shape [`asgramcf_create`](../../docs/core_catalog/bindings/audio.lm2#L31026):**

  ```lm2
  audio.dsp\liquid_dsp\asgramcf_create(input__nfft)
  ```

  **C implementation:** [asgram.proto.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fasgram.proto.c&lang=en#line-54)

  Source: [liquid.h:2361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2361) · [LMX adapter: audio.lm2:31020](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31020) · [liquid.h:2428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2428) · [LMX adapter: audio.lm2:31020](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31020)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f08c4af111f090c8).

  <a id="reading-method-capi_f08c4af111f090c8"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\asgramcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5238)

  Destroy asgram object, freeing all internally-allocated memory

  **Call shape [`asgramcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5238):**

  ```lm2
  audio.dsp\liquid_dsp\asgramcf_destroy(input__q)
  ```

  **C implementation:** [asgram.proto.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fasgram.proto.c&lang=en#line-109)

  Source: [liquid.h:2368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2368) · [LMX adapter: audio.lm2:5220](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5220) · [liquid.h:2428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2428) · [LMX adapter: audio.lm2:5220](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5220)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e80207c2cf98e1d9).

  <a id="reading-method-capi_e80207c2cf98e1d9"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\asgramcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L10065)

  Compute spectral periodogram output from current buffer contents and return the ascii character string to display along with the peak value and its frequency location

  **Call shape [`asgramcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L10065):**

  ```lm2
  audio.dsp\liquid_dsp\asgramcf_execute(input__q input__ascii input__peakval input__peakfreq)
  ```

  **C implementation:** [asgram.proto.c:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fasgram.proto.c&lang=en#line-209)

  Source: [liquid.h:2412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2412) · [LMX adapter: audio.lm2:10053](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10053) · [liquid.h:2428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2428) · [LMX adapter: audio.lm2:10053](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10053)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_7fb065d737ce9a81).

  <a id="reading-method-capi_7fb065d737ce9a81"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\asgramcf_print`](../../docs/core_catalog/bindings/audio.lm2#L5244)

  Compute spectral periodogram output from current buffer contents and print standard format to stdout

  **Call shape [`asgramcf_print`](../../docs/core_catalog/bindings/audio.lm2#L5244):**

  ```lm2
  audio.dsp\liquid_dsp\asgramcf_print(input__q)
  ```

  **C implementation:** [asgram.proto.c:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fasgram.proto.c&lang=en#line-279)

  Source: [liquid.h:2424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2424) · [LMX adapter: audio.lm2:5220](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5220) · [liquid.h:2428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2428) · [LMX adapter: audio.lm2:5220](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5220)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3eefc1b52e9dd21d).

  <a id="reading-method-capi_3eefc1b52e9dd21d"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\asgramcf_push`](../../docs/core_catalog/bindings/audio.lm2#L10048)

  Push a single sample into the asgram object, executing internal transform as necessary.

  **Call shape [`asgramcf_push`](../../docs/core_catalog/bindings/audio.lm2#L10048):**

  ```lm2
  audio.dsp\liquid_dsp\asgramcf_push(input__q input__x)
  ```

  **C implementation:** [asgram.proto.c:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fasgram.proto.c&lang=en#line-185)

  Source: [liquid.h:2396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2396) · [LMX adapter: audio.lm2:10040](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10040) · [liquid.h:2428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2428) · [LMX adapter: audio.lm2:10040](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10040)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5d98526aa7228682).

  <a id="reading-method-capi_5d98526aa7228682"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\asgramcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L5250)

  Reset the internal state of the asgram object

  **Call shape [`asgramcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L5250):**

  ```lm2
  audio.dsp\liquid_dsp\asgramcf_reset(input__q)
  ```

  **C implementation:** [asgram.proto.c:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fasgram.proto.c&lang=en#line-124)

  Source: [liquid.h:2371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2371) · [LMX adapter: audio.lm2:5220](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5220) · [liquid.h:2428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2428) · [LMX adapter: audio.lm2:5220](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5220)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2b7304ebb311c7b6).

  <a id="reading-method-capi_2b7304ebb311c7b6"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\asgramcf_set_display`](../../docs/core_catalog/bindings/audio.lm2#L10021)

  Set the display's 10 characters for output string starting from the weakest and ending with the strongest

  **Call shape [`asgramcf_set_display`](../../docs/core_catalog/bindings/audio.lm2#L10021):**

  ```lm2
  audio.dsp\liquid_dsp\asgramcf_set_display(input__q input__ascii)
  ```

  **C implementation:** [asgram.proto.c:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fasgram.proto.c&lang=en#line-166)

  Source: [liquid.h:2389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2389) · [LMX adapter: audio.lm2:10013](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10013) · [liquid.h:2428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2428) · [LMX adapter: audio.lm2:10013](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10013)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c5ea3bd5455f81e3).

  <a id="reading-method-capi_c5ea3bd5455f81e3"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\asgramcf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L10035)

  Set the scale and offset for spectrogram in terms of dB for display purposes

  **Call shape [`asgramcf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L10035):**

  ```lm2
  audio.dsp\liquid_dsp\asgramcf_set_scale(input__q input__ref input__div)
  ```

  **C implementation:** [asgram.proto.c:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fasgram.proto.c&lang=en#line-147)

  Source: [liquid.h:2380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2380) · [LMX adapter: audio.lm2:10026](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10026) · [liquid.h:2428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2428) · [LMX adapter: audio.lm2:10026](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10026)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f8fa44d6ad9781d3).

  <a id="reading-method-capi_f8fa44d6ad9781d3"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\asgramcf_write`](../../docs/core_catalog/bindings/audio.lm2#L10080)

  Write a block of samples to the asgram object, executing internal transforms as necessary.

  **Call shape [`asgramcf_write`](../../docs/core_catalog/bindings/audio.lm2#L10080):**

  ```lm2
  audio.dsp\liquid_dsp\asgramcf_write(input__q input__x input__n)
  ```

  **C implementation:** [asgram.proto.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fasgram.proto.c&lang=en#line-196)

  Source: [liquid.h:2403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2403) · [LMX adapter: audio.lm2:10070](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10070) · [liquid.h:2428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2428) · [LMX adapter: audio.lm2:10070](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10070)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0d6c880f55645ce2).

  <a id="reading-method-capi_0d6c880f55645ce2"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\asgramf_autoscale_disable`](../../docs/core_catalog/bindings/audio.lm2#L5271)

  Disable automatic display scaling based on noise floor estimation

  **Call shape [`asgramf_autoscale_disable`](../../docs/core_catalog/bindings/audio.lm2#L5271):**

  ```lm2
  audio.dsp\liquid_dsp\asgramf_autoscale_disable(input__q)
  ```

  **C implementation:** [asgram.proto.c:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fasgram.proto.c&lang=en#line-137)

  Source: [liquid.h:2377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2377) · [LMX adapter: audio.lm2:5265](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5265) · [liquid.h:2433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2433) · [LMX adapter: audio.lm2:5265](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5265)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1dbb708d3c61d4ad).

  <a id="reading-method-capi_1dbb708d3c61d4ad"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\asgramf_autoscale_enable`](../../docs/core_catalog/bindings/audio.lm2#L5277)

  Enable automatic display scaling based on noise floor estimation

  **Call shape [`asgramf_autoscale_enable`](../../docs/core_catalog/bindings/audio.lm2#L5277):**

  ```lm2
  audio.dsp\liquid_dsp\asgramf_autoscale_enable(input__q)
  ```

  **C implementation:** [asgram.proto.c:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fasgram.proto.c&lang=en#line-130)

  Source: [liquid.h:2374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2374) · [LMX adapter: audio.lm2:5265](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5265) · [liquid.h:2433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2433) · [LMX adapter: audio.lm2:5265](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5265)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_aa0ea775c6fbf8b8).

  <a id="reading-method-capi_aa0ea775c6fbf8b8"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\asgramf_copy`](../../docs/core_catalog/bindings/audio.lm2#L5261)

  Copy object including all internal objects and state

  **Call shape [`asgramf_copy`](../../docs/core_catalog/bindings/audio.lm2#L5261):**

  ```lm2
  audio.dsp\liquid_dsp\asgramf_copy(input__q)
  ```

  <a id="worked-capi_e7d30974669dabfa"></a>
  **LMX example · `asgramf_copy`**

  Collect the inputs of `asgramf_copy` in one method description.

  ```lm2
  ReadAsgramfCopy:
      _q :audio.dsp\liquid_dsp\asgramf
      return: audio.dsp\liquid_dsp\asgramf
      run:
          return: audio.dsp\liquid_dsp\asgramf_copy(_q)
  ```

  Calling `run` yields a `asgramf` value that another method of the same input type can receive.

  **C implementation:** [asgram.proto.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fasgram.proto.c&lang=en#line-85)

  Source: [liquid.h:2365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2365) · [LMX adapter: audio.lm2:5255](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5255) · [liquid.h:2433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2433) · [LMX adapter: audio.lm2:5255](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5255)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e7d30974669dabfa).

  <a id="reading-method-capi_e7d30974669dabfa"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\asgramf_create`](../../docs/core_catalog/bindings/audio.lm2#L31036)

  Create asgram object with size _nfft

  **Call shape [`asgramf_create`](../../docs/core_catalog/bindings/audio.lm2#L31036):**

  ```lm2
  audio.dsp\liquid_dsp\asgramf_create(input__nfft)
  ```

  **C implementation:** [asgram.proto.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fasgram.proto.c&lang=en#line-54)

  Source: [liquid.h:2361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2361) · [LMX adapter: audio.lm2:31030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31030) · [liquid.h:2433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2433) · [LMX adapter: audio.lm2:31030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31030)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_41d6a48860aaa795).

  <a id="reading-method-capi_41d6a48860aaa795"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\asgramf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5283)

  Destroy asgram object, freeing all internally-allocated memory

  **Call shape [`asgramf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5283):**

  ```lm2
  audio.dsp\liquid_dsp\asgramf_destroy(input__q)
  ```

  **C implementation:** [asgram.proto.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fasgram.proto.c&lang=en#line-109)

  Source: [liquid.h:2368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2368) · [LMX adapter: audio.lm2:5265](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5265) · [liquid.h:2433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2433) · [LMX adapter: audio.lm2:5265](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5265)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_33693d269813584e).

  <a id="reading-method-capi_33693d269813584e"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\asgramf_execute`](../../docs/core_catalog/bindings/audio.lm2#L10137)

  Compute spectral periodogram output from current buffer contents and return the ascii character string to display along with the peak value and its frequency location

  **Call shape [`asgramf_execute`](../../docs/core_catalog/bindings/audio.lm2#L10137):**

  ```lm2
  audio.dsp\liquid_dsp\asgramf_execute(input__q input__ascii input__peakval input__peakfreq)
  ```

  **C implementation:** [asgram.proto.c:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fasgram.proto.c&lang=en#line-209)

  Source: [liquid.h:2412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2412) · [LMX adapter: audio.lm2:10125](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10125) · [liquid.h:2433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2433) · [LMX adapter: audio.lm2:10125](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10125)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_71b362e6ab8bc7bf).

  <a id="reading-method-capi_71b362e6ab8bc7bf"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\asgramf_print`](../../docs/core_catalog/bindings/audio.lm2#L5289)

  Compute spectral periodogram output from current buffer contents and print standard format to stdout

  **Call shape [`asgramf_print`](../../docs/core_catalog/bindings/audio.lm2#L5289):**

  ```lm2
  audio.dsp\liquid_dsp\asgramf_print(input__q)
  ```

  **C implementation:** [asgram.proto.c:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fasgram.proto.c&lang=en#line-279)

  Source: [liquid.h:2424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2424) · [LMX adapter: audio.lm2:5265](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5265) · [liquid.h:2433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2433) · [LMX adapter: audio.lm2:5265](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5265)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_55d8a1a693c52e28).

  <a id="reading-method-capi_55d8a1a693c52e28"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\asgramf_push`](../../docs/core_catalog/bindings/audio.lm2#L10106)

  Push a single sample into the asgram object, executing internal transform as necessary.

  **Call shape [`asgramf_push`](../../docs/core_catalog/bindings/audio.lm2#L10106):**

  ```lm2
  audio.dsp\liquid_dsp\asgramf_push(input__q input__x)
  ```

  **C implementation:** [asgram.proto.c:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fasgram.proto.c&lang=en#line-185)

  Source: [liquid.h:2396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2396) · [LMX adapter: audio.lm2:10098](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10098) · [liquid.h:2433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2433) · [LMX adapter: audio.lm2:10098](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10098)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ac7ae770b40a648c).

  <a id="reading-method-capi_ac7ae770b40a648c"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\asgramf_reset`](../../docs/core_catalog/bindings/audio.lm2#L5295)

  Reset the internal state of the asgram object

  **Call shape [`asgramf_reset`](../../docs/core_catalog/bindings/audio.lm2#L5295):**

  ```lm2
  audio.dsp\liquid_dsp\asgramf_reset(input__q)
  ```

  **C implementation:** [asgram.proto.c:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fasgram.proto.c&lang=en#line-124)

  Source: [liquid.h:2371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2371) · [LMX adapter: audio.lm2:5265](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5265) · [liquid.h:2433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2433) · [LMX adapter: audio.lm2:5265](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5265)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9a0b89ff3962357b).

  <a id="reading-method-capi_9a0b89ff3962357b"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\asgramf_set_display`](../../docs/core_catalog/bindings/audio.lm2#L10093)

  Set the display's 10 characters for output string starting from the weakest and ending with the strongest

  **Call shape [`asgramf_set_display`](../../docs/core_catalog/bindings/audio.lm2#L10093):**

  ```lm2
  audio.dsp\liquid_dsp\asgramf_set_display(input__q input__ascii)
  ```

  **C implementation:** [asgram.proto.c:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fasgram.proto.c&lang=en#line-166)

  Source: [liquid.h:2389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2389) · [LMX adapter: audio.lm2:10085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10085) · [liquid.h:2433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2433) · [LMX adapter: audio.lm2:10085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10085)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_105a320a62faabf4).

  <a id="reading-method-capi_105a320a62faabf4"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\asgramf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L10120)

  Set the scale and offset for spectrogram in terms of dB for display purposes

  **Call shape [`asgramf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L10120):**

  ```lm2
  audio.dsp\liquid_dsp\asgramf_set_scale(input__q input__ref input__div)
  ```

  **C implementation:** [asgram.proto.c:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fasgram.proto.c&lang=en#line-147)

  Source: [liquid.h:2380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2380) · [LMX adapter: audio.lm2:10111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10111) · [liquid.h:2433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2433) · [LMX adapter: audio.lm2:10111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10111)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_7b565ca63f1608c0).

  <a id="reading-method-capi_7b565ca63f1608c0"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\asgramf_write`](../../docs/core_catalog/bindings/audio.lm2#L10152)

  Write a block of samples to the asgram object, executing internal transforms as necessary.

  **Call shape [`asgramf_write`](../../docs/core_catalog/bindings/audio.lm2#L10152):**

  ```lm2
  audio.dsp\liquid_dsp\asgramf_write(input__q input__x input__n)
  ```

  **C implementation:** [asgram.proto.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fasgram.proto.c&lang=en#line-196)

  Source: [liquid.h:2403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2403) · [LMX adapter: audio.lm2:10142](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10142) · [liquid.h:2433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2433) · [LMX adapter: audio.lm2:10142](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10142)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_50bb99f50c28e0e2).

  <a id="reading-method-capi_50bb99f50c28e0e2"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

<a id="family-dsp-fft"></a>
### Fourier transforms

| Arguments | Meaning and use |
| --- | --- |
| `_p` | Prepared FFT plan retained between executions. |
| `_n`, `_x`, `_y` | Transform length and input/output arrays of the appropriate type. |
| `_dir`, `_type`, `_flags` | FFT direction or real-transform type, and planning flags. |

- [`audio.dsp\fft_create_plan`](../../docs/core_catalog/bindings/audio.lm2#L25378)

  **Call shape [`fft_create_plan`](../../docs/core_catalog/bindings/audio.lm2#L25378):**

  ```lm2
  audio.dsp\liquid_dsp\fft_create_plan(input__n input__x input__y input__dir input__flags)
  ```

  **C implementation:** [fft_common.proto.c:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Ffft_common.proto.c&lang=en#line-123)

  Source: [liquid.h:2155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2155) · [LMX adapter: audio.lm2:25366](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25366)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2513b37350325117).

  <a id="reading-method-capi_2513b37350325117"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\fft_create_plan_r2r_1d`](../../docs/core_catalog/bindings/audio.lm2#L25112)

  **Call shape [`fft_create_plan_r2r_1d`](../../docs/core_catalog/bindings/audio.lm2#L25112):**

  ```lm2
  audio.dsp\liquid_dsp\fft_create_plan_r2r_1d(input__n input__x input__y input__type input__flags)
  ```

  **C implementation:** [fft_r2r_1d.proto.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Ffft_r2r_1d.proto.c&lang=en#line-38)

  Source: [liquid.h:2155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2155) · [LMX adapter: audio.lm2:25100](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25100)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_422888000bf8748f).

  <a id="reading-method-capi_422888000bf8748f"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\fft_destroy_plan`](../../docs/core_catalog/bindings/audio.lm2#L6971)

  Destroy transform and free all internally-allocated memory

  **Call shape [`fft_destroy_plan`](../../docs/core_catalog/bindings/audio.lm2#L6971):**

  ```lm2
  audio.dsp\liquid_dsp\fft_destroy_plan(input__p)
  ```

  **C implementation:** [fft_common.proto.c:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Ffft_common.proto.c&lang=en#line-162)

  Source: [liquid.h:2112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2112) · [LMX adapter: audio.lm2:6965](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6965) · [liquid.h:2155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2155) · [LMX adapter: audio.lm2:6965](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6965)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5bee5b53a0ec3e23).

  <a id="reading-method-capi_5bee5b53a0ec3e23"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\fft_execute`](../../docs/core_catalog/bindings/audio.lm2#L6977)

  Run the transform on the assigned input buffer and write the result to the assigned output buffer.

  **Call shape [`fft_execute`](../../docs/core_catalog/bindings/audio.lm2#L6977):**

  ```lm2
  audio.dsp\liquid_dsp\fft_execute(input__p)
  ```

  <a id="worked-capi_7f706b2572b7504a"></a>
  **LMX example · `fft_execute`**

  Compare the result of `fft_execute` with a reference value `expected` of the same type.

  ```lm2
  int:
      observed := audio.dsp\liquid_dsp\fft_execute(_p), matches := observed = expected
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  **C implementation:** [fft_common.proto.c:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Ffft_common.proto.c&lang=en#line-291)

  Source: [liquid.h:2120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2120) · [LMX adapter: audio.lm2:6965](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6965) · [liquid.h:2155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2155) · [LMX adapter: audio.lm2:6965](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6965)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_7f706b2572b7504a).

  <a id="reading-method-capi_7f706b2572b7504a"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\fft_free`](../../docs/core_catalog/bindings/audio.lm2#L28456)

  Free the one-dimensional array allocated by fft_malloc.

  **Call shape [`fft_free`](../../docs/core_catalog/bindings/audio.lm2#L28456):**

  ```lm2
  audio.dsp\liquid_dsp\fft_free(input__x)
  ```

  **C implementation:** [fft_common.proto.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Ffft_common.proto.c&lang=en#line-112)

  Source: [liquid.h:2084](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2084) · [LMX adapter: audio.lm2:28451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28451) · [liquid.h:2155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2155) · [LMX adapter: audio.lm2:28451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28451)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d0d630a56837f614).

  <a id="reading-method-capi_d0d630a56837f614"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\fft_malloc`](../../docs/core_catalog/bindings/audio.lm2#L30972)

  Allocate a one-dimensional array similar to the ordinary malloc. The implementation may internally align the allocated memory to support some optimizations. Use the result as the input or output array argument to one of the fft_create* methods. As with the ordinary malloc, the result must be typecast to the proper type. Memory allocated by this function must be deallocated by fft_free and not by the ordinary free.

  **Call shape [`fft_malloc`](../../docs/core_catalog/bindings/audio.lm2#L30972):**

  ```lm2
  audio.dsp\liquid_dsp\fft_malloc(input__n)
  ```

  **C implementation:** [fft_common.proto.c:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Ffft_common.proto.c&lang=en#line-105)

  Source: [liquid.h:2074](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2074) · [LMX adapter: audio.lm2:30964](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30964) · [liquid.h:2155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2155) · [LMX adapter: audio.lm2:30964](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30964)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5f7374fe37ea5957).

  <a id="reading-method-capi_5f7374fe37ea5957"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\fft_print_plan`](../../docs/core_catalog/bindings/audio.lm2#L6984)

  Print transform plan and internal strategy to stdout. This includes information on the strategy for computing large transforms with many prime factors or with large prime factors.

  **Call shape [`fft_print_plan`](../../docs/core_catalog/bindings/audio.lm2#L6984):**

  ```lm2
  audio.dsp\liquid_dsp\fft_print_plan(input__p)
  ```

  **C implementation:** [fft_common.proto.c:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Ffft_common.proto.c&lang=en#line-203)

  Source: [liquid.h:2115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2115) · [LMX adapter: audio.lm2:6965](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6965) · [liquid.h:2155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2155) · [LMX adapter: audio.lm2:6965](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6965)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0035b709d6aa36fb).

  <a id="reading-method-capi_0035b709d6aa36fb"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\fft_r2r_1d_run`](../../docs/core_catalog/bindings/audio.lm2#L25128)

  Perform n-point real one-dimensional FFT allocating plan internally _nfft : fft size

  **Call shape [`fft_r2r_1d_run`](../../docs/core_catalog/bindings/audio.lm2#L25128):**

  ```lm2
  audio.dsp\liquid_dsp\fft_r2r_1d_run(input__n input__x input__y input__type input__flags)
  ```

  **C implementation:** [fft_common.proto.c:326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Ffft_common.proto.c&lang=en#line-326)

  Source: [liquid.h:2136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2136) · [LMX adapter: audio.lm2:25116](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25116) · [liquid.h:2155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2155) · [LMX adapter: audio.lm2:25116](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25116)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d72c5790164a3ce9).

  <a id="reading-method-capi_d72c5790164a3ce9"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\fft_run`](../../docs/core_catalog/bindings/audio.lm2#L25394)

  Perform n-point FFT allocating plan internally _nfft : fft size

  **Call shape [`fft_run`](../../docs/core_catalog/bindings/audio.lm2#L25394):**

  ```lm2
  audio.dsp\liquid_dsp\fft_run(input__n input__x input__y input__dir input__flags)
  ```

  **C implementation:** [fft_common.proto.c:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Ffft_common.proto.c&lang=en#line-303)

  Source: [liquid.h:2124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2124) · [LMX adapter: audio.lm2:25382](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25382) · [liquid.h:2155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2155) · [LMX adapter: audio.lm2:25382](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25382)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_50517e5f08d2ce7b).

  <a id="reading-method-capi_50517e5f08d2ce7b"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\fft_shift`](../../docs/core_catalog/bindings/audio.lm2#L21105)

  Perform _n-point FFT shift in O(n) time and O(1) memory

  **Call shape [`fft_shift`](../../docs/core_catalog/bindings/audio.lm2#L21105):**

  ```lm2
  audio.dsp\liquid_dsp\fft_shift(input__x input__n)
  ```

  **C implementation:** [fft_common.proto.c:344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Ffft_common.proto.c&lang=en#line-344)

  Source: [liquid.h:2148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2148) · [LMX adapter: audio.lm2:21097](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21097) · [liquid.h:2155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2155) · [LMX adapter: audio.lm2:21097](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21097)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_03287751a1c2f0f6).

  <a id="reading-method-capi_03287751a1c2f0f6"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\liquid_fftwf_cleanup_wrapper`](../../docs/core_catalog/bindings/audio.lm2#L27503)

  If using fftw library (and not overridden with configuration), clean up planner's persistent data. This must be done outside any methods as fftw uses *static memory* in its planner which cannot be cleaned up if any other function or method in the calling process creates or uses an fftw plan.

  **Call shape [`liquid_fftwf_cleanup_wrapper`](../../docs/core_catalog/bindings/audio.lm2#L27503):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_fftwf_cleanup_wrapper()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  clean up fftw's static plan memory

  </details>

  **C implementation:** [fft_utilities.c:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Ffft_utilities.c&lang=en#line-34)

  Source: [fft_utilities.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Ffft_utilities.c&lang=en#line-33) · [liquid.h:2157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2157) · [LMX adapter: audio.lm2:27489](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27489)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_7068feb76556d86d).

  <a id="reading-method-capi_7068feb76556d86d"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

<a id="family-dsp-fftfilt"></a>
### FFT block filtering

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_h`, `_h_len` | Filter coefficients and their count. |
| `_x`, `_y`, `_n` | Input/output blocks of `_n` samples; `_n` is selected when creating the FFT filter. |
| `_scale` | Output-sample scale: a value for `set_scale`, a result location for `get_scale`. |

- [`audio.dsp\fftfilt_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L6842)

  Copy object including all internal objects and state

  **Call shape [`fftfilt_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L6842):**

  ```lm2
  audio.dsp\liquid_dsp\fftfilt_cccf_copy(input__q)
  ```

  **C implementation:** [fftfilt.proto.c:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffftfilt.proto.c&lang=en#line-101)

  Source: [liquid.h:3830](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3830) · [LMX adapter: audio.lm2:6836](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6836) · [liquid.h:3873](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3873) · [LMX adapter: audio.lm2:6836](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6836)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0e693d1b0bd2e33e).

  <a id="reading-method-capi_0e693d1b0bd2e33e"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\fftfilt_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L21494)

  Create FFT-based FIR filter using external coefficients

  **Call shape [`fftfilt_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L21494):**

  ```lm2
  audio.dsp\liquid_dsp\fftfilt_cccf_create(input__h input__h_len input__n)
  ```

  **C implementation:** [fftfilt.proto.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffftfilt.proto.c&lang=en#line-53)

  Source: [liquid.h:3822](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3822) · [LMX adapter: audio.lm2:21485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21485) · [liquid.h:3873](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3873) · [LMX adapter: audio.lm2:21485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21485)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1ff90db47df193bc).

  <a id="reading-method-capi_1ff90db47df193bc"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\fftfilt_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6852)

  Destroy filter object and free all internal memory

  **Call shape [`fftfilt_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6852):**

  ```lm2
  audio.dsp\liquid_dsp\fftfilt_cccf_destroy(input__q)
  ```

  **C implementation:** [fftfilt.proto.c:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffftfilt.proto.c&lang=en#line-131)

  Source: [liquid.h:3833](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3833) · [LMX adapter: audio.lm2:6846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6846) · [liquid.h:3873](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3873) · [LMX adapter: audio.lm2:6846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6846)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_22adffb204c33061).

  <a id="reading-method-capi_22adffb204c33061"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\fftfilt_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L12201)

  Execute the filter on internal buffer and coefficients given a block of input samples; in-place operation is permitted (_x and _y may point to the same place in memory)

  **Call shape [`fftfilt_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L12201):**

  ```lm2
  audio.dsp\liquid_dsp\fftfilt_cccf_execute(input__q input__x input__y)
  ```

  **C implementation:** [fftfilt.proto.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffftfilt.proto.c&lang=en#line-194)

  Source: [liquid.h:3850](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3850) · [LMX adapter: audio.lm2:12191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12191) · [liquid.h:3873](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3873) · [LMX adapter: audio.lm2:12191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12191)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d748158db96e3c69).

  <a id="reading-method-capi_d748158db96e3c69"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\fftfilt_cccf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L6874)

  Get length of filter object's internal coefficients

  **Call shape [`fftfilt_cccf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L6874):**

  ```lm2
  audio.dsp\liquid_dsp\fftfilt_cccf_get_length(input__q)
  ```

  <a id="worked-capi_e3b5ffac48ce8642"></a>
  **LMX example · `fftfilt_cccf_get_length`**

  Compare the result of `fftfilt_cccf_get_length` with a threshold of 16, including the boundary.

  ```lm2
  measured :uint audio.dsp\liquid_dsp\fftfilt_cccf_get_length(_q)
  atLeast16 :int (measured >= 16)
  ```

  The test is false for 15 and true for 16. The measured value remains available.

  **C implementation:** [fftfilt.proto.c:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffftfilt.proto.c&lang=en#line-257)

  Source: [liquid.h:3860](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3860) · [LMX adapter: audio.lm2:6868](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6868) · [liquid.h:3873](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3873) · [LMX adapter: audio.lm2:6868](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6868)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e3b5ffac48ce8642).

  <a id="reading-method-capi_e3b5ffac48ce8642"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\fftfilt_cccf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L12186)

  Get output scaling for filter

  **Call shape [`fftfilt_cccf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L12186):**

  ```lm2
  audio.dsp\liquid_dsp\fftfilt_cccf_get_scale(input__q input__scale)
  ```

  **C implementation:** [fftfilt.proto.c:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffftfilt.proto.c&lang=en#line-182)

  Source: [liquid.h:3846](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3846) · [LMX adapter: audio.lm2:12178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12178) · [liquid.h:3873](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3873) · [LMX adapter: audio.lm2:12178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12178)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_02c6d247dd9c2064).

  <a id="reading-method-capi_02c6d247dd9c2064"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\fftfilt_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L6858)

  Print filter object information to stdout

  **Call shape [`fftfilt_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L6858):**

  ```lm2
  audio.dsp\liquid_dsp\fftfilt_cccf_print(input__q)
  ```

  **C implementation:** [fftfilt.proto.c:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffftfilt.proto.c&lang=en#line-161)

  Source: [liquid.h:3839](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3839) · [LMX adapter: audio.lm2:6846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6846) · [liquid.h:3873](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3873) · [LMX adapter: audio.lm2:6846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6846)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_bb0c7d6ffa5bad38).

  <a id="reading-method-capi_bb0c7d6ffa5bad38"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\fftfilt_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L6864)

  Reset filter object's internal buffer

  **Call shape [`fftfilt_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L6864):**

  ```lm2
  audio.dsp\liquid_dsp\fftfilt_cccf_reset(input__q)
  ```

  **C implementation:** [fftfilt.proto.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffftfilt.proto.c&lang=en#line-150)

  Source: [liquid.h:3836](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3836) · [LMX adapter: audio.lm2:6846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6846) · [liquid.h:3873](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3873) · [LMX adapter: audio.lm2:6846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6846)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f22d6884c775a3f3).

  <a id="reading-method-capi_f22d6884c775a3f3"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\fftfilt_cccf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L12173)

  Set output scaling for filter

  **Call shape [`fftfilt_cccf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L12173):**

  ```lm2
  audio.dsp\liquid_dsp\fftfilt_cccf_set_scale(input__q input__scale)
  ```

  **C implementation:** [fftfilt.proto.c:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffftfilt.proto.c&lang=en#line-173)

  Source: [liquid.h:3842](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3842) · [LMX adapter: audio.lm2:12165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12165) · [liquid.h:3873](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3873) · [LMX adapter: audio.lm2:12165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12165)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f4edc6f91eeb8cc7).

  <a id="reading-method-capi_f4edc6f91eeb8cc7"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\fftfilt_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L6885)

  Copy object including all internal objects and state

  **Call shape [`fftfilt_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L6885):**

  ```lm2
  audio.dsp\liquid_dsp\fftfilt_crcf_copy(input__q)
  ```

  **C implementation:** [fftfilt.proto.c:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffftfilt.proto.c&lang=en#line-101)

  Source: [liquid.h:3830](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3830) · [LMX adapter: audio.lm2:6879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6879) · [liquid.h:3868](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3868) · [LMX adapter: audio.lm2:6879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6879)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_191644aafb0dd948).

  <a id="reading-method-capi_191644aafb0dd948"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\fftfilt_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L19795)

  Create FFT-based FIR filter using external coefficients

  **Call shape [`fftfilt_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L19795):**

  ```lm2
  audio.dsp\liquid_dsp\fftfilt_crcf_create(input__h input__h_len input__n)
  ```

  **C implementation:** [fftfilt.proto.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffftfilt.proto.c&lang=en#line-53)

  Source: [liquid.h:3822](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3822) · [LMX adapter: audio.lm2:19786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19786) · [liquid.h:3868](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3868) · [LMX adapter: audio.lm2:19786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19786)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_38c0ac07bf77ac4c).

  <a id="reading-method-capi_38c0ac07bf77ac4c"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\fftfilt_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6895)

  Destroy filter object and free all internal memory

  **Call shape [`fftfilt_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6895):**

  ```lm2
  audio.dsp\liquid_dsp\fftfilt_crcf_destroy(input__q)
  ```

  **C implementation:** [fftfilt.proto.c:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffftfilt.proto.c&lang=en#line-131)

  Source: [liquid.h:3833](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3833) · [LMX adapter: audio.lm2:6889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6889) · [liquid.h:3868](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3868) · [LMX adapter: audio.lm2:6889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6889)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5c6f76b87cf4c0f5).

  <a id="reading-method-capi_5c6f76b87cf4c0f5"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\fftfilt_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L12242)

  Execute the filter on internal buffer and coefficients given a block of input samples; in-place operation is permitted (_x and _y may point to the same place in memory)

  **Call shape [`fftfilt_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L12242):**

  ```lm2
  audio.dsp\liquid_dsp\fftfilt_crcf_execute(input__q input__x input__y)
  ```

  **C implementation:** [fftfilt.proto.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffftfilt.proto.c&lang=en#line-194)

  Source: [liquid.h:3850](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3850) · [LMX adapter: audio.lm2:12232](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12232) · [liquid.h:3868](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3868) · [LMX adapter: audio.lm2:12232](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12232)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_29e05594493185c1).

  <a id="reading-method-capi_29e05594493185c1"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\fftfilt_crcf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L6917)

  Get length of filter object's internal coefficients

  **Call shape [`fftfilt_crcf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L6917):**

  ```lm2
  audio.dsp\liquid_dsp\fftfilt_crcf_get_length(input__q)
  ```

  **C implementation:** [fftfilt.proto.c:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffftfilt.proto.c&lang=en#line-257)

  Source: [liquid.h:3860](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3860) · [LMX adapter: audio.lm2:6911](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6911) · [liquid.h:3868](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3868) · [LMX adapter: audio.lm2:6911](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6911)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_8cf413be09735cc9).

  <a id="reading-method-capi_8cf413be09735cc9"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\fftfilt_crcf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L12227)

  Get output scaling for filter

  **Call shape [`fftfilt_crcf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L12227):**

  ```lm2
  audio.dsp\liquid_dsp\fftfilt_crcf_get_scale(input__q input__scale)
  ```

  **C implementation:** [fftfilt.proto.c:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffftfilt.proto.c&lang=en#line-182)

  Source: [liquid.h:3846](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3846) · [LMX adapter: audio.lm2:12219](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12219) · [liquid.h:3868](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3868) · [LMX adapter: audio.lm2:12219](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12219)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e480641e0979e526).

  <a id="reading-method-capi_e480641e0979e526"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\fftfilt_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L6901)

  Print filter object information to stdout

  **Call shape [`fftfilt_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L6901):**

  ```lm2
  audio.dsp\liquid_dsp\fftfilt_crcf_print(input__q)
  ```

  **C implementation:** [fftfilt.proto.c:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffftfilt.proto.c&lang=en#line-161)

  Source: [liquid.h:3839](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3839) · [LMX adapter: audio.lm2:6889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6889) · [liquid.h:3868](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3868) · [LMX adapter: audio.lm2:6889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6889)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e05f5eaf7360bc8b).

  <a id="reading-method-capi_e05f5eaf7360bc8b"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\fftfilt_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L6907)

  Reset filter object's internal buffer

  **Call shape [`fftfilt_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L6907):**

  ```lm2
  audio.dsp\liquid_dsp\fftfilt_crcf_reset(input__q)
  ```

  **C implementation:** [fftfilt.proto.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffftfilt.proto.c&lang=en#line-150)

  Source: [liquid.h:3836](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3836) · [LMX adapter: audio.lm2:6889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6889) · [liquid.h:3868](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3868) · [LMX adapter: audio.lm2:6889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6889)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_52218d85651defdb).

  <a id="reading-method-capi_52218d85651defdb"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\fftfilt_crcf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L12214)

  Set output scaling for filter

  **Call shape [`fftfilt_crcf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L12214):**

  ```lm2
  audio.dsp\liquid_dsp\fftfilt_crcf_set_scale(input__q input__scale)
  ```

  **C implementation:** [fftfilt.proto.c:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffftfilt.proto.c&lang=en#line-173)

  Source: [liquid.h:3842](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3842) · [LMX adapter: audio.lm2:12206](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12206) · [liquid.h:3868](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3868) · [LMX adapter: audio.lm2:12206](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12206)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5b20502e0dca4f85).

  <a id="reading-method-capi_5b20502e0dca4f85"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\fftfilt_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L6928)

  Copy object including all internal objects and state

  **Call shape [`fftfilt_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L6928):**

  ```lm2
  audio.dsp\liquid_dsp\fftfilt_rrrf_copy(input__q)
  ```

  **C implementation:** [fftfilt.proto.c:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffftfilt.proto.c&lang=en#line-101)

  Source: [liquid.h:3830](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3830) · [LMX adapter: audio.lm2:6922](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6922) · [liquid.h:3863](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3863) · [LMX adapter: audio.lm2:6922](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6922)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_7f6b286de282662a).

  <a id="reading-method-capi_7f6b286de282662a"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\fftfilt_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L19808)

  Create FFT-based FIR filter using external coefficients

  **Call shape [`fftfilt_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L19808):**

  ```lm2
  audio.dsp\liquid_dsp\fftfilt_rrrf_create(input__h input__h_len input__n)
  ```

  **C implementation:** [fftfilt.proto.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffftfilt.proto.c&lang=en#line-53)

  Source: [liquid.h:3822](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3822) · [LMX adapter: audio.lm2:19799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19799) · [liquid.h:3863](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3863) · [LMX adapter: audio.lm2:19799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19799)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b1a715e55c4b3205).

  <a id="reading-method-capi_b1a715e55c4b3205"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\fftfilt_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6938)

  Destroy filter object and free all internal memory

  **Call shape [`fftfilt_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6938):**

  ```lm2
  audio.dsp\liquid_dsp\fftfilt_rrrf_destroy(input__q)
  ```

  **C implementation:** [fftfilt.proto.c:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffftfilt.proto.c&lang=en#line-131)

  Source: [liquid.h:3833](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3833) · [LMX adapter: audio.lm2:6932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6932) · [liquid.h:3863](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3863) · [LMX adapter: audio.lm2:6932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6932)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9ff0d2e679deab40).

  <a id="reading-method-capi_9ff0d2e679deab40"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\fftfilt_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L12283)

  Execute the filter on internal buffer and coefficients given a block of input samples; in-place operation is permitted (_x and _y may point to the same place in memory)

  **Call shape [`fftfilt_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L12283):**

  ```lm2
  audio.dsp\liquid_dsp\fftfilt_rrrf_execute(input__q input__x input__y)
  ```

  **C implementation:** [fftfilt.proto.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffftfilt.proto.c&lang=en#line-194)

  Source: [liquid.h:3850](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3850) · [LMX adapter: audio.lm2:12273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12273) · [liquid.h:3863](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3863) · [LMX adapter: audio.lm2:12273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12273)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d7c095d63f01d121).

  <a id="reading-method-capi_d7c095d63f01d121"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\fftfilt_rrrf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L6960)

  Get length of filter object's internal coefficients

  **Call shape [`fftfilt_rrrf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L6960):**

  ```lm2
  audio.dsp\liquid_dsp\fftfilt_rrrf_get_length(input__q)
  ```

  **C implementation:** [fftfilt.proto.c:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffftfilt.proto.c&lang=en#line-257)

  Source: [liquid.h:3860](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3860) · [LMX adapter: audio.lm2:6954](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6954) · [liquid.h:3863](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3863) · [LMX adapter: audio.lm2:6954](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6954)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_46dfce3a324c4bdc).

  <a id="reading-method-capi_46dfce3a324c4bdc"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\fftfilt_rrrf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L12268)

  Get output scaling for filter

  **Call shape [`fftfilt_rrrf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L12268):**

  ```lm2
  audio.dsp\liquid_dsp\fftfilt_rrrf_get_scale(input__q input__scale)
  ```

  **C implementation:** [fftfilt.proto.c:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffftfilt.proto.c&lang=en#line-182)

  Source: [liquid.h:3846](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3846) · [LMX adapter: audio.lm2:12260](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12260) · [liquid.h:3863](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3863) · [LMX adapter: audio.lm2:12260](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12260)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d78d57271357559d).

  <a id="reading-method-capi_d78d57271357559d"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\fftfilt_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L6944)

  Print filter object information to stdout

  **Call shape [`fftfilt_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L6944):**

  ```lm2
  audio.dsp\liquid_dsp\fftfilt_rrrf_print(input__q)
  ```

  **C implementation:** [fftfilt.proto.c:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffftfilt.proto.c&lang=en#line-161)

  Source: [liquid.h:3839](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3839) · [LMX adapter: audio.lm2:6932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6932) · [liquid.h:3863](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3863) · [LMX adapter: audio.lm2:6932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6932)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_87d0d504389c96c5).

  <a id="reading-method-capi_87d0d504389c96c5"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\fftfilt_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L6950)

  Reset filter object's internal buffer

  **Call shape [`fftfilt_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L6950):**

  ```lm2
  audio.dsp\liquid_dsp\fftfilt_rrrf_reset(input__q)
  ```

  **C implementation:** [fftfilt.proto.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffftfilt.proto.c&lang=en#line-150)

  Source: [liquid.h:3836](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3836) · [LMX adapter: audio.lm2:6932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6932) · [liquid.h:3863](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3863) · [LMX adapter: audio.lm2:6932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6932)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_cc2ca9a46b1c7709).

  <a id="reading-method-capi_cc2ca9a46b1c7709"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\fftfilt_rrrf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L12255)

  Set output scaling for filter

  **Call shape [`fftfilt_rrrf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L12255):**

  ```lm2
  audio.dsp\liquid_dsp\fftfilt_rrrf_set_scale(input__q input__scale)
  ```

  **C implementation:** [fftfilt.proto.c:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffftfilt.proto.c&lang=en#line-173)

  Source: [liquid.h:3842](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3842) · [LMX adapter: audio.lm2:12247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12247) · [liquid.h:3863](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3863) · [LMX adapter: audio.lm2:12247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12247)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c19a843cd2173d8f).

  <a id="reading-method-capi_c19a843cd2173d8f"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

<a id="family-dsp-spgram"></a>
### Spectrum estimation

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_nfft`, `_window_len`, `_delay`, `_wtype` | FFT size, window length, sample hop between spectra and window type. |
| `_x`, `_n` | Input samples and block sample count. |
| `_psd` | Array of `_nfft` spectral-density values; `get_psd` returns dB and `get_psd_mag` linear values. |
| `_alpha` | Spectral-estimate accumulation/smoothing coefficient. |
| `_freq`, `_rate` | Center frequency and sample rate used to label the scale. |
| `_filename` | Spectrogram-output settings: filename, formatting commands, image size and number of retained time slices. |

- [`audio.dsp\spgramcf_clear`](../../docs/core_catalog/bindings/audio.lm2#L29401)

  Clears the internal state of the object, but not the internal buffer

  **Call shape [`spgramcf_clear`](../../docs/core_catalog/bindings/audio.lm2#L29401):**

  ```lm2
  audio.dsp\liquid_dsp\spgramcf_clear(input__q)
  ```

  **C implementation:** [spgram.proto.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=en#line-230)

  Source: [liquid.h:2215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2215) · [LMX adapter: audio.lm2:29394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29394) · [liquid.h:2333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2333) · [LMX adapter: audio.lm2:29394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29394)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_01d57ca092fc6f0e).

  <a id="reading-method-capi_01d57ca092fc6f0e"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\spgramcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L29379)

  Copy object including all internal objects and state

  **Call shape [`spgramcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L29379):**

  ```lm2
  audio.dsp\liquid_dsp\spgramcf_copy(input__q)
  ```

  **C implementation:** [spgram.proto.c:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=en#line-172)

  Source: [liquid.h:2209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2209) · [LMX adapter: audio.lm2:29372](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29372) · [liquid.h:2333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2333) · [LMX adapter: audio.lm2:29372](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29372)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c3db74b34e02afc3).

  <a id="reading-method-capi_c3db74b34e02afc3"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\spgramcf_create`](../../docs/core_catalog/bindings/audio.lm2#L24856)

  Create spgram object, fully defined

  **Call shape [`spgramcf_create`](../../docs/core_catalog/bindings/audio.lm2#L24856):**

  ```lm2
  audio.dsp\liquid_dsp\spgramcf_create(input__nfft input__wtype input__window_len input__delay)
  ```

  **C implementation:** [spgram.proto.c:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=en#line-80)

  Source: [liquid.h:2193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2193) · [LMX adapter: audio.lm2:24845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24845) · [liquid.h:2333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2333) · [LMX adapter: audio.lm2:24845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24845)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_dea34966cf4c1cf8).

  <a id="reading-method-capi_dea34966cf4c1cf8"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\spgramcf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L31047)

  Create default spgram object of a particular transform size using the Kaiser-Bessel window (LIQUID_WINDOW_KAISER), a window length equal to _nfft/2, and a delay of _nfft/4

  **Call shape [`spgramcf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L31047):**

  ```lm2
  audio.dsp\liquid_dsp\spgramcf_create_default(input__nfft)
  ```

  **C implementation:** [spgram.proto.c:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=en#line-162)

  Source: [liquid.h:2203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2203) · [LMX adapter: audio.lm2:31040](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31040) · [liquid.h:2333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2333) · [LMX adapter: audio.lm2:31040](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31040)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ce1b2f962390313e).

  <a id="reading-method-capi_ce1b2f962390313e"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\spgramcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L29408)

  Destroy spgram object, freeing all internally-allocated memory

  **Call shape [`spgramcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L29408):**

  ```lm2
  audio.dsp\liquid_dsp\spgramcf_destroy(input__q)
  ```

  **C implementation:** [spgram.proto.c:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=en#line-210)

  Source: [liquid.h:2212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2212) · [LMX adapter: audio.lm2:29394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29394) · [liquid.h:2333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2333) · [LMX adapter: audio.lm2:29394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29394)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_8532e3db225085b8).

  <a id="reading-method-capi_8532e3db225085b8"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\spgramcf_estimate_psd`](../../docs/core_catalog/bindings/audio.lm2#L25486)

  Estimate spectrum on input signal (create temporary object for convenience

  **Call shape [`spgramcf_estimate_psd`](../../docs/core_catalog/bindings/audio.lm2#L25486):**

  ```lm2
  audio.dsp\liquid_dsp\spgramcf_estimate_psd(input__nfft input__x input__n input__psd)
  ```

  **C implementation:** [spgram.proto.c:545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=en#line-545)

  Source: [liquid.h:2322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2322) · [LMX adapter: audio.lm2:25474](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25474) · [liquid.h:2333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2333) · [LMX adapter: audio.lm2:25474](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25474)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d980392f7cd8ddf1).

  <a id="reading-method-capi_d980392f7cd8ddf1"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\spgramcf_export_gnuplot`](../../docs/core_catalog/bindings/audio.lm2#L23343)

  Export stand-alone gnuplot file for plotting output spectrum, returning 0 on success, anything other than 0 for failure

  **Call shape [`spgramcf_export_gnuplot`](../../docs/core_catalog/bindings/audio.lm2#L23343):**

  ```lm2
  audio.dsp\liquid_dsp\spgramcf_export_gnuplot(input__q input__filename)
  ```

  **C implementation:** [spgram.proto.c:486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=en#line-486)

  Source: [liquid.h:2315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2315) · [LMX adapter: audio.lm2:23334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23334) · [liquid.h:2333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2333) · [LMX adapter: audio.lm2:23334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23334)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_72dc37234e9c51ce).

  <a id="reading-method-capi_72dc37234e9c51ce"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\spgramcf_get_alpha`](../../docs/core_catalog/bindings/audio.lm2#L29390)

  Get the filter bandwidth for accumulating independent transform squared magnitude outputs.

  **Call shape [`spgramcf_get_alpha`](../../docs/core_catalog/bindings/audio.lm2#L29390):**

  ```lm2
  audio.dsp\liquid_dsp\spgramcf_get_alpha(input__q)
  ```

  **C implementation:** [spgram.proto.c:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=en#line-363)

  Source: [liquid.h:2243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2243) · [LMX adapter: audio.lm2:29383](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29383) · [liquid.h:2333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2333) · [LMX adapter: audio.lm2:29383](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29383)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_71e4e72d4346e5a4).

  <a id="reading-method-capi_71e4e72d4346e5a4"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\spgramcf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L29441)

  Get delay between transforms

  **Call shape [`spgramcf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L29441):**

  ```lm2
  audio.dsp\liquid_dsp\spgramcf_get_delay(input__q)
  ```

  **C implementation:** [spgram.proto.c:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=en#line-327)

  Source: [liquid.h:2267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2267) · [LMX adapter: audio.lm2:29434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29434) · [liquid.h:2333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2333) · [LMX adapter: audio.lm2:29434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29434)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_105a9e4bfe694543).

  <a id="reading-method-capi_105a9e4bfe694543"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\spgramcf_get_nfft`](../../docs/core_catalog/bindings/audio.lm2#L29448)

  Get transform (FFT) size

  **Call shape [`spgramcf_get_nfft`](../../docs/core_catalog/bindings/audio.lm2#L29448):**

  ```lm2
  audio.dsp\liquid_dsp\spgramcf_get_nfft(input__q)
  ```

  **C implementation:** [spgram.proto.c:315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=en#line-315)

  Source: [liquid.h:2261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2261) · [LMX adapter: audio.lm2:29434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29434) · [liquid.h:2333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2333) · [LMX adapter: audio.lm2:29434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29434)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ac8b3f0fbd33c658).

  <a id="reading-method-capi_ac8b3f0fbd33c658"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\spgramcf_get_num_samples`](../../docs/core_catalog/bindings/audio.lm2#L29466)

  Get number of samples processed since reset

  **Call shape [`spgramcf_get_num_samples`](../../docs/core_catalog/bindings/audio.lm2#L29466):**

  ```lm2
  audio.dsp\liquid_dsp\spgramcf_get_num_samples(input__q)
  ```

  **C implementation:** [spgram.proto.c:339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=en#line-339)

  Source: [liquid.h:2273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2273) · [LMX adapter: audio.lm2:29459](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29459) · [liquid.h:2333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2333) · [LMX adapter: audio.lm2:29459](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29459)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c3ca41acb082e711).

  <a id="reading-method-capi_c3ca41acb082e711"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\spgramcf_get_num_samples_total`](../../docs/core_catalog/bindings/audio.lm2#L29473)

  Get number of samples processed since object was created

  **Call shape [`spgramcf_get_num_samples_total`](../../docs/core_catalog/bindings/audio.lm2#L29473):**

  ```lm2
  audio.dsp\liquid_dsp\spgramcf_get_num_samples_total(input__q)
  ```

  **C implementation:** [spgram.proto.c:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=en#line-345)

  Source: [liquid.h:2276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2276) · [LMX adapter: audio.lm2:29459](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29459) · [liquid.h:2333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2333) · [LMX adapter: audio.lm2:29459](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29459)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d2bfac8ac4004515).

  <a id="reading-method-capi_d2bfac8ac4004515"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\spgramcf_get_num_transforms`](../../docs/core_catalog/bindings/audio.lm2#L29480)

  Get number of transforms processed since reset

  **Call shape [`spgramcf_get_num_transforms`](../../docs/core_catalog/bindings/audio.lm2#L29480):**

  ```lm2
  audio.dsp\liquid_dsp\spgramcf_get_num_transforms(input__q)
  ```

  **C implementation:** [spgram.proto.c:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=en#line-351)

  Source: [liquid.h:2279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2279) · [LMX adapter: audio.lm2:29459](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29459) · [liquid.h:2333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2333) · [LMX adapter: audio.lm2:29459](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29459)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_738742fffe75dc10).

  <a id="reading-method-capi_738742fffe75dc10"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\spgramcf_get_num_transforms_total`](../../docs/core_catalog/bindings/audio.lm2#L29487)

  Get number of transforms processed since object was created

  **Call shape [`spgramcf_get_num_transforms_total`](../../docs/core_catalog/bindings/audio.lm2#L29487):**

  ```lm2
  audio.dsp\liquid_dsp\spgramcf_get_num_transforms_total(input__q)
  ```

  **C implementation:** [spgram.proto.c:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=en#line-357)

  Source: [liquid.h:2282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2282) · [LMX adapter: audio.lm2:29459](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29459) · [liquid.h:2333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2333) · [LMX adapter: audio.lm2:29459](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29459)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_06d58b8ae5e4f00c).

  <a id="reading-method-capi_06d58b8ae5e4f00c"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\spgramcf_get_psd`](../../docs/core_catalog/bindings/audio.lm2#L23411)

  Compute spectral periodogram output (fft-shifted values in dB) from current buffer contents

  **Call shape [`spgramcf_get_psd`](../../docs/core_catalog/bindings/audio.lm2#L23411):**

  ```lm2
  audio.dsp\liquid_dsp\spgramcf_get_psd(input__q input__psd)
  ```

  **C implementation:** [spgram.proto.c:468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=en#line-468)

  Source: [liquid.h:2308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2308) · [LMX adapter: audio.lm2:23403](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23403) · [liquid.h:2333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2333) · [LMX adapter: audio.lm2:23403](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23403)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ebf4d6bb821cb066).

  <a id="reading-method-capi_ebf4d6bb821cb066"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\spgramcf_get_psd_mag`](../../docs/core_catalog/bindings/audio.lm2#L23418)

  Compute spectral periodogram output (fft-shifted values, linear) from current buffer contents

  **Call shape [`spgramcf_get_psd_mag`](../../docs/core_catalog/bindings/audio.lm2#L23418):**

  ```lm2
  audio.dsp\liquid_dsp\spgramcf_get_psd_mag(input__q input__psd)
  ```

  **C implementation:** [spgram.proto.c:448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=en#line-448)

  Source: [liquid.h:2301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2301) · [LMX adapter: audio.lm2:23403](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23403) · [liquid.h:2333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2333) · [LMX adapter: audio.lm2:23403](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23403)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_21e764c6d4d6474c).

  <a id="reading-method-capi_21e764c6d4d6474c"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\spgramcf_get_window_len`](../../docs/core_catalog/bindings/audio.lm2#L29455)

  Get length of input tapering window

  **Call shape [`spgramcf_get_window_len`](../../docs/core_catalog/bindings/audio.lm2#L29455):**

  ```lm2
  audio.dsp\liquid_dsp\spgramcf_get_window_len(input__q)
  ```

  **C implementation:** [spgram.proto.c:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=en#line-321)

  Source: [liquid.h:2264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2264) · [LMX adapter: audio.lm2:29434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29434) · [liquid.h:2333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2333) · [LMX adapter: audio.lm2:29434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29434)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c61636140911f9d2).

  <a id="reading-method-capi_c61636140911f9d2"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\spgramcf_get_wtype`](../../docs/core_catalog/bindings/audio.lm2#L29415)

  Get window type used for spectral estimation

  **Call shape [`spgramcf_get_wtype`](../../docs/core_catalog/bindings/audio.lm2#L29415):**

  ```lm2
  audio.dsp\liquid_dsp\spgramcf_get_wtype(input__q)
  ```

  **C implementation:** [spgram.proto.c:333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=en#line-333)

  Source: [liquid.h:2270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2270) · [LMX adapter: audio.lm2:29394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29394) · [liquid.h:2333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2333) · [LMX adapter: audio.lm2:29394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29394)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5d232447288faaee).

  <a id="reading-method-capi_5d232447288faaee"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\spgramcf_print`](../../docs/core_catalog/bindings/audio.lm2#L29422)

  Print internal state of the object to stdout

  **Call shape [`spgramcf_print`](../../docs/core_catalog/bindings/audio.lm2#L29422):**

  ```lm2
  audio.dsp\liquid_dsp\spgramcf_print(input__q)
  ```

  **C implementation:** [spgram.proto.c:264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=en#line-264)

  Source: [liquid.h:2222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2222) · [LMX adapter: audio.lm2:29394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29394) · [liquid.h:2333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2333) · [LMX adapter: audio.lm2:29394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29394)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_8e77db3457087312).

  <a id="reading-method-capi_8e77db3457087312"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\spgramcf_push`](../../docs/core_catalog/bindings/audio.lm2#L23398)

  Push a single sample into the object, executing internal transform as necessary.

  **Call shape [`spgramcf_push`](../../docs/core_catalog/bindings/audio.lm2#L23398):**

  ```lm2
  audio.dsp\liquid_dsp\spgramcf_push(input__q input__x)
  ```

  **C implementation:** [spgram.proto.c:371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=en#line-371)

  Source: [liquid.h:2285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2285) · [LMX adapter: audio.lm2:23390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23390) · [liquid.h:2333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2333) · [LMX adapter: audio.lm2:23390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23390)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_70773bad459c7c97).

  <a id="reading-method-capi_70773bad459c7c97"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\spgramcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L29430)

  Reset the object to its original state completely. This effectively executes the clear() method and then resets the internal buffer

  **Call shape [`spgramcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L29430):**

  ```lm2
  audio.dsp\liquid_dsp\spgramcf_reset(input__q)
  ```

  **C implementation:** [spgram.proto.c:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=en#line-249)

  Source: [liquid.h:2218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2218) · [LMX adapter: audio.lm2:29394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29394) · [liquid.h:2333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2333) · [LMX adapter: audio.lm2:29394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29394)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d3c15f587737a1bb).

  <a id="reading-method-capi_d3c15f587737a1bb"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\spgramcf_set_alpha`](../../docs/core_catalog/bindings/audio.lm2#L23359)

  Set the filter bandwidth for accumulating independent transform squared magnitude outputs. This is used to compute a running time-average power spectral density output. The value of _alpha determines how the power spectral estimate is accumulated across transforms and can range from 0 to 1 with a special case of -1 to accumulate infinitely. Setting _alpha to 0 minimizes the bandwidth and the PSD estimate will never update. Setting _alpha to 1 forces the object to always use the most recent spectral estimate. Setting _alpha to -1 is a special case to enable infinite spectral accumulation.

  **Call shape [`spgramcf_set_alpha`](../../docs/core_catalog/bindings/audio.lm2#L23359):**

  ```lm2
  audio.dsp\liquid_dsp\spgramcf_set_alpha(input__q input__alpha)
  ```

  **C implementation:** [spgram.proto.c:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=en#line-272)

  Source: [liquid.h:2225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2225) · [LMX adapter: audio.lm2:23348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23348) · [liquid.h:2333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2333) · [LMX adapter: audio.lm2:23348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23348)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c3a778247cd285bf).

  <a id="reading-method-capi_c3a778247cd285bf"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\spgramcf_set_freq`](../../docs/core_catalog/bindings/audio.lm2#L23372)

  Set the center frequency of the received signal. This is for display purposes only when generating the output image.

  **Call shape [`spgramcf_set_freq`](../../docs/core_catalog/bindings/audio.lm2#L23372):**

  ```lm2
  audio.dsp\liquid_dsp\spgramcf_set_freq(input__q input__freq)
  ```

  **C implementation:** [spgram.proto.c:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=en#line-295)

  Source: [liquid.h:2247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2247) · [LMX adapter: audio.lm2:23363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23363) · [liquid.h:2333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2333) · [LMX adapter: audio.lm2:23363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23363)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c365f3b5274c71ef).

  <a id="reading-method-capi_c365f3b5274c71ef"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\spgramcf_set_rate`](../../docs/core_catalog/bindings/audio.lm2#L23385)

  Set the sample rate (frequency) of the received signal. This is for display purposes only when generating the output image.

  **Call shape [`spgramcf_set_rate`](../../docs/core_catalog/bindings/audio.lm2#L23385):**

  ```lm2
  audio.dsp\liquid_dsp\spgramcf_set_rate(input__q input__rate)
  ```

  **C implementation:** [spgram.proto.c:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=en#line-303)

  Source: [liquid.h:2254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2254) · [LMX adapter: audio.lm2:23376](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23376) · [liquid.h:2333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2333) · [LMX adapter: audio.lm2:23376](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23376)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_eefc709c9c0c327a).

  <a id="reading-method-capi_eefc709c9c0c327a"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\spgramcf_write`](../../docs/core_catalog/bindings/audio.lm2#L23433)

  Write a block of samples to the object, executing internal transform as necessary.

  **Call shape [`spgramcf_write`](../../docs/core_catalog/bindings/audio.lm2#L23433):**

  ```lm2
  audio.dsp\liquid_dsp\spgramcf_write(input__q input__x input__n)
  ```

  **C implementation:** [spgram.proto.c:396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=en#line-396)

  Source: [liquid.h:2292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2292) · [LMX adapter: audio.lm2:23423](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23423) · [liquid.h:2333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2333) · [LMX adapter: audio.lm2:23423](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23423)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_66e9ab499b3a4d64).

  <a id="reading-method-capi_66e9ab499b3a4d64"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\spgramf_clear`](../../docs/core_catalog/bindings/audio.lm2#L29521)

  Clears the internal state of the object, but not the internal buffer

  **Call shape [`spgramf_clear`](../../docs/core_catalog/bindings/audio.lm2#L29521):**

  ```lm2
  audio.dsp\liquid_dsp\spgramf_clear(input__q)
  ```

  **C implementation:** [spgram.proto.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=en#line-230)

  Source: [liquid.h:2215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2215) · [LMX adapter: audio.lm2:29514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29514) · [liquid.h:2338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2338) · [LMX adapter: audio.lm2:29514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29514)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_53d1cdeaef07da21).

  <a id="reading-method-capi_53d1cdeaef07da21"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\spgramf_copy`](../../docs/core_catalog/bindings/audio.lm2#L29499)

  Copy object including all internal objects and state

  **Call shape [`spgramf_copy`](../../docs/core_catalog/bindings/audio.lm2#L29499):**

  ```lm2
  audio.dsp\liquid_dsp\spgramf_copy(input__q)
  ```

  **C implementation:** [spgram.proto.c:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=en#line-172)

  Source: [liquid.h:2209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2209) · [LMX adapter: audio.lm2:29492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29492) · [liquid.h:2338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2338) · [LMX adapter: audio.lm2:29492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29492)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1b1256c0474952b6).

  <a id="reading-method-capi_1b1256c0474952b6"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\spgramf_create`](../../docs/core_catalog/bindings/audio.lm2#L24871)

  Create spgram object, fully defined

  **Call shape [`spgramf_create`](../../docs/core_catalog/bindings/audio.lm2#L24871):**

  ```lm2
  audio.dsp\liquid_dsp\spgramf_create(input__nfft input__wtype input__window_len input__delay)
  ```

  **C implementation:** [spgram.proto.c:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=en#line-80)

  Source: [liquid.h:2193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2193) · [LMX adapter: audio.lm2:24860](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24860) · [liquid.h:2338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2338) · [LMX adapter: audio.lm2:24860](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24860)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6acc08ab12bbddf9).

  <a id="reading-method-capi_6acc08ab12bbddf9"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\spgramf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L31058)

  Create default spgram object of a particular transform size using the Kaiser-Bessel window (LIQUID_WINDOW_KAISER), a window length equal to _nfft/2, and a delay of _nfft/4

  **Call shape [`spgramf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L31058):**

  ```lm2
  audio.dsp\liquid_dsp\spgramf_create_default(input__nfft)
  ```

  **C implementation:** [spgram.proto.c:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=en#line-162)

  Source: [liquid.h:2203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2203) · [LMX adapter: audio.lm2:31051](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31051) · [liquid.h:2338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2338) · [LMX adapter: audio.lm2:31051](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31051)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a684c954ce9e4092).

  <a id="reading-method-capi_a684c954ce9e4092"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\spgramf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L29528)

  Destroy spgram object, freeing all internally-allocated memory

  **Call shape [`spgramf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L29528):**

  ```lm2
  audio.dsp\liquid_dsp\spgramf_destroy(input__q)
  ```

  **C implementation:** [spgram.proto.c:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=en#line-210)

  Source: [liquid.h:2212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2212) · [LMX adapter: audio.lm2:29514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29514) · [liquid.h:2338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2338) · [LMX adapter: audio.lm2:29514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29514)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_cb214a5523814c2b).

  <a id="reading-method-capi_cb214a5523814c2b"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\spgramf_estimate_psd`](../../docs/core_catalog/bindings/audio.lm2#L25236)

  Estimate spectrum on input signal (create temporary object for convenience

  **Call shape [`spgramf_estimate_psd`](../../docs/core_catalog/bindings/audio.lm2#L25236):**

  ```lm2
  audio.dsp\liquid_dsp\spgramf_estimate_psd(input__nfft input__x input__n input__psd)
  ```

  **C implementation:** [spgram.proto.c:545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=en#line-545)

  Source: [liquid.h:2322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2322) · [LMX adapter: audio.lm2:25224](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25224) · [liquid.h:2338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2338) · [LMX adapter: audio.lm2:25224](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25224)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_91f2271cdd6c93ce).

  <a id="reading-method-capi_91f2271cdd6c93ce"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\spgramf_export_gnuplot`](../../docs/core_catalog/bindings/audio.lm2#L23447)

  Export stand-alone gnuplot file for plotting output spectrum, returning 0 on success, anything other than 0 for failure

  **Call shape [`spgramf_export_gnuplot`](../../docs/core_catalog/bindings/audio.lm2#L23447):**

  ```lm2
  audio.dsp\liquid_dsp\spgramf_export_gnuplot(input__q input__filename)
  ```

  **C implementation:** [spgram.proto.c:486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=en#line-486)

  Source: [liquid.h:2315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2315) · [LMX adapter: audio.lm2:23438](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23438) · [liquid.h:2338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2338) · [LMX adapter: audio.lm2:23438](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23438)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_459277fc7615c63f).

  <a id="reading-method-capi_459277fc7615c63f"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\spgramf_get_alpha`](../../docs/core_catalog/bindings/audio.lm2#L29510)

  Get the filter bandwidth for accumulating independent transform squared magnitude outputs.

  **Call shape [`spgramf_get_alpha`](../../docs/core_catalog/bindings/audio.lm2#L29510):**

  ```lm2
  audio.dsp\liquid_dsp\spgramf_get_alpha(input__q)
  ```

  **C implementation:** [spgram.proto.c:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=en#line-363)

  Source: [liquid.h:2243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2243) · [LMX adapter: audio.lm2:29503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29503) · [liquid.h:2338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2338) · [LMX adapter: audio.lm2:29503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29503)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9283bb64ec8399eb).

  <a id="reading-method-capi_9283bb64ec8399eb"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\spgramf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L29561)

  Get delay between transforms

  **Call shape [`spgramf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L29561):**

  ```lm2
  audio.dsp\liquid_dsp\spgramf_get_delay(input__q)
  ```

  **C implementation:** [spgram.proto.c:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=en#line-327)

  Source: [liquid.h:2267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2267) · [LMX adapter: audio.lm2:29554](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29554) · [liquid.h:2338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2338) · [LMX adapter: audio.lm2:29554](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29554)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c6d9e893d51a0dd5).

  <a id="reading-method-capi_c6d9e893d51a0dd5"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\spgramf_get_nfft`](../../docs/core_catalog/bindings/audio.lm2#L29568)

  Get transform (FFT) size

  **Call shape [`spgramf_get_nfft`](../../docs/core_catalog/bindings/audio.lm2#L29568):**

  ```lm2
  audio.dsp\liquid_dsp\spgramf_get_nfft(input__q)
  ```

  **C implementation:** [spgram.proto.c:315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=en#line-315)

  Source: [liquid.h:2261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2261) · [LMX adapter: audio.lm2:29554](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29554) · [liquid.h:2338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2338) · [LMX adapter: audio.lm2:29554](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29554)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5814761dd73f879d).

  <a id="reading-method-capi_5814761dd73f879d"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\spgramf_get_num_samples`](../../docs/core_catalog/bindings/audio.lm2#L29586)

  Get number of samples processed since reset

  **Call shape [`spgramf_get_num_samples`](../../docs/core_catalog/bindings/audio.lm2#L29586):**

  ```lm2
  audio.dsp\liquid_dsp\spgramf_get_num_samples(input__q)
  ```

  **C implementation:** [spgram.proto.c:339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=en#line-339)

  Source: [liquid.h:2273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2273) · [LMX adapter: audio.lm2:29579](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29579) · [liquid.h:2338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2338) · [LMX adapter: audio.lm2:29579](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29579)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_294db714bd6a5ab8).

  <a id="reading-method-capi_294db714bd6a5ab8"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\spgramf_get_num_samples_total`](../../docs/core_catalog/bindings/audio.lm2#L29593)

  Get number of samples processed since object was created

  **Call shape [`spgramf_get_num_samples_total`](../../docs/core_catalog/bindings/audio.lm2#L29593):**

  ```lm2
  audio.dsp\liquid_dsp\spgramf_get_num_samples_total(input__q)
  ```

  **C implementation:** [spgram.proto.c:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=en#line-345)

  Source: [liquid.h:2276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2276) · [LMX adapter: audio.lm2:29579](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29579) · [liquid.h:2338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2338) · [LMX adapter: audio.lm2:29579](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29579)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3f8918569d6a5d42).

  <a id="reading-method-capi_3f8918569d6a5d42"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\spgramf_get_num_transforms`](../../docs/core_catalog/bindings/audio.lm2#L29600)

  Get number of transforms processed since reset

  **Call shape [`spgramf_get_num_transforms`](../../docs/core_catalog/bindings/audio.lm2#L29600):**

  ```lm2
  audio.dsp\liquid_dsp\spgramf_get_num_transforms(input__q)
  ```

  **C implementation:** [spgram.proto.c:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=en#line-351)

  Source: [liquid.h:2279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2279) · [LMX adapter: audio.lm2:29579](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29579) · [liquid.h:2338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2338) · [LMX adapter: audio.lm2:29579](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29579)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_336cdba750ba0491).

  <a id="reading-method-capi_336cdba750ba0491"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\spgramf_get_num_transforms_total`](../../docs/core_catalog/bindings/audio.lm2#L29607)

  Get number of transforms processed since object was created

  **Call shape [`spgramf_get_num_transforms_total`](../../docs/core_catalog/bindings/audio.lm2#L29607):**

  ```lm2
  audio.dsp\liquid_dsp\spgramf_get_num_transforms_total(input__q)
  ```

  **C implementation:** [spgram.proto.c:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=en#line-357)

  Source: [liquid.h:2282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2282) · [LMX adapter: audio.lm2:29579](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29579) · [liquid.h:2338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2338) · [LMX adapter: audio.lm2:29579](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29579)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_bf5488adb2045ef0).

  <a id="reading-method-capi_bf5488adb2045ef0"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\spgramf_get_psd`](../../docs/core_catalog/bindings/audio.lm2#L23514)

  Compute spectral periodogram output (fft-shifted values in dB) from current buffer contents

  **Call shape [`spgramf_get_psd`](../../docs/core_catalog/bindings/audio.lm2#L23514):**

  ```lm2
  audio.dsp\liquid_dsp\spgramf_get_psd(input__q input__psd)
  ```

  **C implementation:** [spgram.proto.c:468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=en#line-468)

  Source: [liquid.h:2308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2308) · [LMX adapter: audio.lm2:23506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23506) · [liquid.h:2338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2338) · [LMX adapter: audio.lm2:23506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23506)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_da20570aab48b5b7).

  <a id="reading-method-capi_da20570aab48b5b7"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\spgramf_get_psd_mag`](../../docs/core_catalog/bindings/audio.lm2#L23521)

  Compute spectral periodogram output (fft-shifted values, linear) from current buffer contents

  **Call shape [`spgramf_get_psd_mag`](../../docs/core_catalog/bindings/audio.lm2#L23521):**

  ```lm2
  audio.dsp\liquid_dsp\spgramf_get_psd_mag(input__q input__psd)
  ```

  **C implementation:** [spgram.proto.c:448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=en#line-448)

  Source: [liquid.h:2301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2301) · [LMX adapter: audio.lm2:23506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23506) · [liquid.h:2338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2338) · [LMX adapter: audio.lm2:23506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23506)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a255ad34aef6236b).

  <a id="reading-method-capi_a255ad34aef6236b"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\spgramf_get_window_len`](../../docs/core_catalog/bindings/audio.lm2#L29575)

  Get length of input tapering window

  **Call shape [`spgramf_get_window_len`](../../docs/core_catalog/bindings/audio.lm2#L29575):**

  ```lm2
  audio.dsp\liquid_dsp\spgramf_get_window_len(input__q)
  ```

  <a id="worked-capi_38f904b866f1a039"></a>
  **LMX example · `spgramf_get_window_len`**

  Compare the result of `spgramf_get_window_len` with a threshold of 16, including the boundary.

  ```lm2
  measured :uint audio.dsp\liquid_dsp\spgramf_get_window_len(_q)
  atLeast16 :int (measured >= 16)
  ```

  The test is false for 15 and true for 16. The measured value remains available.

  **C implementation:** [spgram.proto.c:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=en#line-321)

  Source: [liquid.h:2264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2264) · [LMX adapter: audio.lm2:29554](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29554) · [liquid.h:2338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2338) · [LMX adapter: audio.lm2:29554](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29554)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_38f904b866f1a039).

  <a id="reading-method-capi_38f904b866f1a039"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\spgramf_get_wtype`](../../docs/core_catalog/bindings/audio.lm2#L29535)

  Get window type used for spectral estimation

  **Call shape [`spgramf_get_wtype`](../../docs/core_catalog/bindings/audio.lm2#L29535):**

  ```lm2
  audio.dsp\liquid_dsp\spgramf_get_wtype(input__q)
  ```

  **C implementation:** [spgram.proto.c:333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=en#line-333)

  Source: [liquid.h:2270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2270) · [LMX adapter: audio.lm2:29514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29514) · [liquid.h:2338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2338) · [LMX adapter: audio.lm2:29514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29514)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a2cc43138e901210).

  <a id="reading-method-capi_a2cc43138e901210"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\spgramf_print`](../../docs/core_catalog/bindings/audio.lm2#L29542)

  Print internal state of the object to stdout

  **Call shape [`spgramf_print`](../../docs/core_catalog/bindings/audio.lm2#L29542):**

  ```lm2
  audio.dsp\liquid_dsp\spgramf_print(input__q)
  ```

  **C implementation:** [spgram.proto.c:264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=en#line-264)

  Source: [liquid.h:2222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2222) · [LMX adapter: audio.lm2:29514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29514) · [liquid.h:2338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2338) · [LMX adapter: audio.lm2:29514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29514)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d811b1361521ba0b).

  <a id="reading-method-capi_d811b1361521ba0b"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\spgramf_push`](../../docs/core_catalog/bindings/audio.lm2#L23501)

  Push a single sample into the object, executing internal transform as necessary.

  **Call shape [`spgramf_push`](../../docs/core_catalog/bindings/audio.lm2#L23501):**

  ```lm2
  audio.dsp\liquid_dsp\spgramf_push(input__q input__x)
  ```

  **C implementation:** [spgram.proto.c:371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=en#line-371)

  Source: [liquid.h:2285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2285) · [LMX adapter: audio.lm2:23493](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23493) · [liquid.h:2338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2338) · [LMX adapter: audio.lm2:23493](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23493)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_404d8977051f863e).

  <a id="reading-method-capi_404d8977051f863e"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\spgramf_reset`](../../docs/core_catalog/bindings/audio.lm2#L29550)

  Reset the object to its original state completely. This effectively executes the clear() method and then resets the internal buffer

  **Call shape [`spgramf_reset`](../../docs/core_catalog/bindings/audio.lm2#L29550):**

  ```lm2
  audio.dsp\liquid_dsp\spgramf_reset(input__q)
  ```

  **C implementation:** [spgram.proto.c:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=en#line-249)

  Source: [liquid.h:2218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2218) · [LMX adapter: audio.lm2:29514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29514) · [liquid.h:2338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2338) · [LMX adapter: audio.lm2:29514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29514)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f38accd45df14b92).

  <a id="reading-method-capi_f38accd45df14b92"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\spgramf_set_alpha`](../../docs/core_catalog/bindings/audio.lm2#L23463)

  Set the filter bandwidth for accumulating independent transform squared magnitude outputs. This is used to compute a running time-average power spectral density output. The value of _alpha determines how the power spectral estimate is accumulated across transforms and can range from 0 to 1 with a special case of -1 to accumulate infinitely. Setting _alpha to 0 minimizes the bandwidth and the PSD estimate will never update. Setting _alpha to 1 forces the object to always use the most recent spectral estimate. Setting _alpha to -1 is a special case to enable infinite spectral accumulation.

  **Call shape [`spgramf_set_alpha`](../../docs/core_catalog/bindings/audio.lm2#L23463):**

  ```lm2
  audio.dsp\liquid_dsp\spgramf_set_alpha(input__q input__alpha)
  ```

  **C implementation:** [spgram.proto.c:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=en#line-272)

  Source: [liquid.h:2225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2225) · [LMX adapter: audio.lm2:23452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23452) · [liquid.h:2338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2338) · [LMX adapter: audio.lm2:23452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23452)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_72c7d99a481faf59).

  <a id="reading-method-capi_72c7d99a481faf59"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\spgramf_set_freq`](../../docs/core_catalog/bindings/audio.lm2#L23476)

  Set the center frequency of the received signal. This is for display purposes only when generating the output image.

  **Call shape [`spgramf_set_freq`](../../docs/core_catalog/bindings/audio.lm2#L23476):**

  ```lm2
  audio.dsp\liquid_dsp\spgramf_set_freq(input__q input__freq)
  ```

  **C implementation:** [spgram.proto.c:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=en#line-295)

  Source: [liquid.h:2247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2247) · [LMX adapter: audio.lm2:23467](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23467) · [liquid.h:2338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2338) · [LMX adapter: audio.lm2:23467](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23467)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ff9e4e38d4ea72a1).

  <a id="reading-method-capi_ff9e4e38d4ea72a1"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\spgramf_set_rate`](../../docs/core_catalog/bindings/audio.lm2#L23489)

  Set the sample rate (frequency) of the received signal. This is for display purposes only when generating the output image.

  **Call shape [`spgramf_set_rate`](../../docs/core_catalog/bindings/audio.lm2#L23489):**

  ```lm2
  audio.dsp\liquid_dsp\spgramf_set_rate(input__q input__rate)
  ```

  **C implementation:** [spgram.proto.c:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=en#line-303)

  Source: [liquid.h:2254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2254) · [LMX adapter: audio.lm2:23480](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23480) · [liquid.h:2338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2338) · [LMX adapter: audio.lm2:23480](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23480)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3b8a2ca2345f2cf1).

  <a id="reading-method-capi_3b8a2ca2345f2cf1"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\spgramf_write`](../../docs/core_catalog/bindings/audio.lm2#L23536)

  Write a block of samples to the object, executing internal transform as necessary.

  **Call shape [`spgramf_write`](../../docs/core_catalog/bindings/audio.lm2#L23536):**

  ```lm2
  audio.dsp\liquid_dsp\spgramf_write(input__q input__x input__n)
  ```

  **C implementation:** [spgram.proto.c:396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=en#line-396)

  Source: [liquid.h:2292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2292) · [LMX adapter: audio.lm2:23526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23526) · [liquid.h:2338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2338) · [LMX adapter: audio.lm2:23526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23526)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_00b87f64af54de08).

  <a id="reading-method-capi_00b87f64af54de08"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

<a id="family-dsp-spwaterfall"></a>
### Spectrum over time

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_nfft`, `_window_len`, `_delay`, `_wtype` | FFT size, window length, sample hop between spectra and window type. |
| `_x`, `_n` | Input samples and block sample count. |
| `_freq`, `_rate` | Center frequency and sample rate used to label the scale. |
| `_base`, `_commands`, `_width`, `_height`, `_time` | Spectrogram-output settings: filename, formatting commands, image size and number of retained time slices. |

- [`audio.dsp\spwaterfallcf_clear`](../../docs/core_catalog/bindings/audio.lm2#L29638)

  Clears the internal state of the object, but not the internal buffer

  **Call shape [`spwaterfallcf_clear`](../../docs/core_catalog/bindings/audio.lm2#L29638):**

  ```lm2
  audio.dsp\liquid_dsp\spwaterfallcf_clear(input__q)
  ```

  **C implementation:** [spwaterfall.proto.c:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=en#line-178)

  Source: [liquid.h:2480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2480) · [LMX adapter: audio.lm2:29632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29632) · [liquid.h:2563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2563) · [LMX adapter: audio.lm2:29632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29632)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_aa695aa70faf842e).

  <a id="reading-method-capi_aa695aa70faf842e"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\spwaterfallcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L29618)

  Copy object including all internal objects and state

  **Call shape [`spwaterfallcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L29618):**

  ```lm2
  audio.dsp\liquid_dsp\spwaterfallcf_copy(input__q)
  ```

  **C implementation:** [spwaterfall.proto.c:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=en#line-134)

  Source: [liquid.h:2474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2474) · [LMX adapter: audio.lm2:29612](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29612) · [liquid.h:2563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2563) · [LMX adapter: audio.lm2:29612](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29612)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_db966a30738ee074).

  <a id="reading-method-capi_db966a30738ee074"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\spwaterfallcf_create`](../../docs/core_catalog/bindings/audio.lm2#L24888)

  Create spwaterfall object, fully defined

  **Call shape [`spwaterfallcf_create`](../../docs/core_catalog/bindings/audio.lm2#L24888):**

  ```lm2
  audio.dsp\liquid_dsp\spwaterfallcf_create(input__nfft input__wtype input__window_len input__delay input__time)
  ```

  **C implementation:** [spwaterfall.proto.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=en#line-73)

  Source: [liquid.h:2456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2456) · [LMX adapter: audio.lm2:24876](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24876) · [liquid.h:2563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2563) · [LMX adapter: audio.lm2:24876](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24876)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_fe1ba1d2fa0d30f1).

  <a id="reading-method-capi_fe1ba1d2fa0d30f1"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\spwaterfallcf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L31005)

  Create default spwaterfall object (Kaiser-Bessel window)

  **Call shape [`spwaterfallcf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L31005):**

  ```lm2
  audio.dsp\liquid_dsp\spwaterfallcf_create_default(input__nfft input__time)
  ```

  **C implementation:** [spwaterfall.proto.c:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=en#line-122)

  Source: [liquid.h:2468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2468) · [LMX adapter: audio.lm2:30998](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30998) · [liquid.h:2563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2563) · [LMX adapter: audio.lm2:30998](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30998)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0a9451a6cc887e07).

  <a id="reading-method-capi_0a9451a6cc887e07"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\spwaterfallcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L29644)

  Destroy spwaterfall object, freeing all internally-allocated memory

  **Call shape [`spwaterfallcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L29644):**

  ```lm2
  audio.dsp\liquid_dsp\spwaterfallcf_destroy(input__q)
  ```

  **C implementation:** [spwaterfall.proto.c:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=en#line-162)

  Source: [liquid.h:2477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2477) · [LMX adapter: audio.lm2:29632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29632) · [liquid.h:2563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2563) · [LMX adapter: audio.lm2:29632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29632)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_df5458cd22320585).

  <a id="reading-method-capi_df5458cd22320585"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\spwaterfallcf_export`](../../docs/core_catalog/bindings/audio.lm2#L23549)

  Export set of files for plotting

  **Call shape [`spwaterfallcf_export`](../../docs/core_catalog/bindings/audio.lm2#L23549):**

  ```lm2
  audio.dsp\liquid_dsp\spwaterfallcf_export(input__q input__base)
  ```

  **C implementation:** [spwaterfall.proto.c:331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=en#line-331)

  Source: [liquid.h:2556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2556) · [LMX adapter: audio.lm2:23541](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23541) · [liquid.h:2563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2563) · [LMX adapter: audio.lm2:23541](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23541)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f8302632e9739349).

  <a id="reading-method-capi_f8302632e9739349"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\spwaterfallcf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L29673)

  Get delay between transforms used in spectral estimation

  **Call shape [`spwaterfallcf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L29673):**

  ```lm2
  audio.dsp\liquid_dsp\spwaterfallcf_get_delay(input__q)
  ```

  **C implementation:** [spwaterfall.proto.c:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=en#line-227)

  Source: [liquid.h:2502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2502) · [LMX adapter: audio.lm2:29667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29667) · [liquid.h:2563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2563) · [LMX adapter: audio.lm2:29667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29667)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5bccf116635d7b23).

  <a id="reading-method-capi_5bccf116635d7b23"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\spwaterfallcf_get_num_freq`](../../docs/core_catalog/bindings/audio.lm2#L29679)

  Get FFT size (columns in PSD output)

  **Call shape [`spwaterfallcf_get_num_freq`](../../docs/core_catalog/bindings/audio.lm2#L29679):**

  ```lm2
  audio.dsp\liquid_dsp\spwaterfallcf_get_num_freq(input__q)
  ```

  **C implementation:** [spwaterfall.proto.c:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=en#line-209)

  Source: [liquid.h:2493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2493) · [LMX adapter: audio.lm2:29667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29667) · [liquid.h:2563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2563) · [LMX adapter: audio.lm2:29667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29667)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_214b82c6796f8fc6).

  <a id="reading-method-capi_214b82c6796f8fc6"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\spwaterfallcf_get_num_samples_total`](../../docs/core_catalog/bindings/audio.lm2#L29701)

  Get number of samples processed since object was created

  **Call shape [`spwaterfallcf_get_num_samples_total`](../../docs/core_catalog/bindings/audio.lm2#L29701):**

  ```lm2
  audio.dsp\liquid_dsp\spwaterfallcf_get_num_samples_total(input__q)
  ```

  **C implementation:** [spwaterfall.proto.c:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=en#line-203)

  Source: [liquid.h:2490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2490) · [LMX adapter: audio.lm2:29695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29695) · [liquid.h:2563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2563) · [LMX adapter: audio.lm2:29695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29695)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_45f4c7fb46b5b621).

  <a id="reading-method-capi_45f4c7fb46b5b621"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\spwaterfallcf_get_num_time`](../../docs/core_catalog/bindings/audio.lm2#L29685)

  Get number of accumulated FFTs (rows in PSD output)

  **Call shape [`spwaterfallcf_get_num_time`](../../docs/core_catalog/bindings/audio.lm2#L29685):**

  ```lm2
  audio.dsp\liquid_dsp\spwaterfallcf_get_num_time(input__q)
  ```

  **C implementation:** [spwaterfall.proto.c:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=en#line-215)

  Source: [liquid.h:2496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2496) · [LMX adapter: audio.lm2:29667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29667) · [liquid.h:2563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2563) · [LMX adapter: audio.lm2:29667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29667)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2ff4b52f349bbe3f).

  <a id="reading-method-capi_2ff4b52f349bbe3f"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\spwaterfallcf_get_psd`](../../docs/core_catalog/bindings/audio.lm2#L29628)

  Get power spectral density (PSD), size: nfft x time

  **Call shape [`spwaterfallcf_get_psd`](../../docs/core_catalog/bindings/audio.lm2#L29628):**

  ```lm2
  audio.dsp\liquid_dsp\spwaterfallcf_get_psd(input__q)
  ```

  **C implementation:** [spwaterfall.proto.c:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=en#line-239)

  Source: [liquid.h:2508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2508) · [LMX adapter: audio.lm2:29622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29622) · [liquid.h:2563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2563) · [LMX adapter: audio.lm2:29622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29622)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_25b128b1b174af49).

  <a id="reading-method-capi_25b128b1b174af49"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\spwaterfallcf_get_window_len`](../../docs/core_catalog/bindings/audio.lm2#L29691)

  Get window length used in spectral estimation

  **Call shape [`spwaterfallcf_get_window_len`](../../docs/core_catalog/bindings/audio.lm2#L29691):**

  ```lm2
  audio.dsp\liquid_dsp\spwaterfallcf_get_window_len(input__q)
  ```

  **C implementation:** [spwaterfall.proto.c:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=en#line-221)

  Source: [liquid.h:2499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2499) · [LMX adapter: audio.lm2:29667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29667) · [liquid.h:2563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2563) · [LMX adapter: audio.lm2:29667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29667)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a23fc6ae1c0ed948).

  <a id="reading-method-capi_a23fc6ae1c0ed948"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\spwaterfallcf_get_wtype`](../../docs/core_catalog/bindings/audio.lm2#L29650)

  Get window type used in spectral estimation

  **Call shape [`spwaterfallcf_get_wtype`](../../docs/core_catalog/bindings/audio.lm2#L29650):**

  ```lm2
  audio.dsp\liquid_dsp\spwaterfallcf_get_wtype(input__q)
  ```

  **C implementation:** [spwaterfall.proto.c:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=en#line-233)

  Source: [liquid.h:2505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2505) · [LMX adapter: audio.lm2:29632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29632) · [liquid.h:2563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2563) · [LMX adapter: audio.lm2:29632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29632)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_bfb3946a6e919f71).

  <a id="reading-method-capi_bfb3946a6e919f71"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\spwaterfallcf_print`](../../docs/core_catalog/bindings/audio.lm2#L29656)

  Print internal state of the object to stdout

  **Call shape [`spwaterfallcf_print`](../../docs/core_catalog/bindings/audio.lm2#L29656):**

  ```lm2
  audio.dsp\liquid_dsp\spwaterfallcf_print(input__q)
  ```

  **C implementation:** [spwaterfall.proto.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=en#line-196)

  Source: [liquid.h:2487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2487) · [LMX adapter: audio.lm2:29632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29632) · [liquid.h:2563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2563) · [LMX adapter: audio.lm2:29632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29632)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ab556dbfac7d0e64).

  <a id="reading-method-capi_ab556dbfac7d0e64"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\spwaterfallcf_push`](../../docs/core_catalog/bindings/audio.lm2#L23601)

  Push a single sample into the object, executing internal transform as necessary.

  **Call shape [`spwaterfallcf_push`](../../docs/core_catalog/bindings/audio.lm2#L23601):**

  ```lm2
  audio.dsp\liquid_dsp\spwaterfallcf_push(input__q input__x)
  ```

  **C implementation:** [spwaterfall.proto.c:302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=en#line-302)

  Source: [liquid.h:2540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2540) · [LMX adapter: audio.lm2:23593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23593) · [liquid.h:2563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2563) · [LMX adapter: audio.lm2:23593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23593)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_597a80c52dbf4348).

  <a id="reading-method-capi_597a80c52dbf4348"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\spwaterfallcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L29663)

  Reset the object to its original state completely. This effectively executes the clear() method and then resets the internal buffer

  **Call shape [`spwaterfallcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L29663):**

  ```lm2
  audio.dsp\liquid_dsp\spwaterfallcf_reset(input__q)
  ```

  **C implementation:** [spwaterfall.proto.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=en#line-187)

  Source: [liquid.h:2483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2483) · [LMX adapter: audio.lm2:29632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29632) · [liquid.h:2563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2563) · [LMX adapter: audio.lm2:29632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29632)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a702741dc04d2a8a).

  <a id="reading-method-capi_a702741dc04d2a8a"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\spwaterfallcf_set_commands`](../../docs/core_catalog/bindings/audio.lm2#L23561)

  Set commands for executing directly before 'plot' statement.

  **Call shape [`spwaterfallcf_set_commands`](../../docs/core_catalog/bindings/audio.lm2#L23561):**

  ```lm2
  audio.dsp\liquid_dsp\spwaterfallcf_set_commands(input__q input__commands)
  ```

  **C implementation:** [spwaterfall.proto.c:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=en#line-275)

  Source: [liquid.h:2534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2534) · [LMX adapter: audio.lm2:23553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23553) · [liquid.h:2563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2563) · [LMX adapter: audio.lm2:23553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23553)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d5bd0548b7b31bd3).

  <a id="reading-method-capi_d5bd0548b7b31bd3"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\spwaterfallcf_set_dims`](../../docs/core_catalog/bindings/audio.lm2#L23630)

  Set the canvas size. This is for display purposes only when generating the output image.

  **Call shape [`spwaterfallcf_set_dims`](../../docs/core_catalog/bindings/audio.lm2#L23630):**

  ```lm2
  audio.dsp\liquid_dsp\spwaterfallcf_set_dims(input__q input__width input__height)
  ```

  **C implementation:** [spwaterfall.proto.c:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=en#line-265)

  Source: [liquid.h:2525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2525) · [LMX adapter: audio.lm2:23621](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23621) · [liquid.h:2563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2563) · [LMX adapter: audio.lm2:23621](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23621)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3184edecb43f0192).

  <a id="reading-method-capi_3184edecb43f0192"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\spwaterfallcf_set_freq`](../../docs/core_catalog/bindings/audio.lm2#L23575)

  Set the center frequency of the received signal. This is for display purposes only when generating the output image.

  **Call shape [`spwaterfallcf_set_freq`](../../docs/core_catalog/bindings/audio.lm2#L23575):**

  ```lm2
  audio.dsp\liquid_dsp\spwaterfallcf_set_freq(input__q input__freq)
  ```

  **C implementation:** [spwaterfall.proto.c:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=en#line-245)

  Source: [liquid.h:2511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2511) · [LMX adapter: audio.lm2:23566](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23566) · [liquid.h:2563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2563) · [LMX adapter: audio.lm2:23566](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23566)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1418d7612d579519).

  <a id="reading-method-capi_1418d7612d579519"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\spwaterfallcf_set_rate`](../../docs/core_catalog/bindings/audio.lm2#L23588)

  Set the sample rate (frequency) of the received signal. This is for display purposes only when generating the output image.

  **Call shape [`spwaterfallcf_set_rate`](../../docs/core_catalog/bindings/audio.lm2#L23588):**

  ```lm2
  audio.dsp\liquid_dsp\spwaterfallcf_set_rate(input__q input__rate)
  ```

  **C implementation:** [spwaterfall.proto.c:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=en#line-253)

  Source: [liquid.h:2518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2518) · [LMX adapter: audio.lm2:23579](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23579) · [liquid.h:2563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2563) · [LMX adapter: audio.lm2:23579](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23579)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c3d035ff1c452fab).

  <a id="reading-method-capi_c3d035ff1c452fab"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\spwaterfallcf_write`](../../docs/core_catalog/bindings/audio.lm2#L23616)

  Write a block of samples to the object, executing internal transform as necessary.

  **Call shape [`spwaterfallcf_write`](../../docs/core_catalog/bindings/audio.lm2#L23616):**

  ```lm2
  audio.dsp\liquid_dsp\spwaterfallcf_write(input__q input__x input__n)
  ```

  **C implementation:** [spwaterfall.proto.c:317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=en#line-317)

  Source: [liquid.h:2547](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2547) · [LMX adapter: audio.lm2:23606](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23606) · [liquid.h:2563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2563) · [LMX adapter: audio.lm2:23606](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23606)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_90c997c5d9dc5835).

  <a id="reading-method-capi_90c997c5d9dc5835"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\spwaterfallf_clear`](../../docs/core_catalog/bindings/audio.lm2#L29732)

  Clears the internal state of the object, but not the internal buffer

  **Call shape [`spwaterfallf_clear`](../../docs/core_catalog/bindings/audio.lm2#L29732):**

  ```lm2
  audio.dsp\liquid_dsp\spwaterfallf_clear(input__q)
  ```

  **C implementation:** [spwaterfall.proto.c:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=en#line-178)

  Source: [liquid.h:2480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2480) · [LMX adapter: audio.lm2:29726](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29726) · [liquid.h:2568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2568) · [LMX adapter: audio.lm2:29726](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29726)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_eaf57cd9984a5bd7).

  <a id="reading-method-capi_eaf57cd9984a5bd7"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\spwaterfallf_copy`](../../docs/core_catalog/bindings/audio.lm2#L29712)

  Copy object including all internal objects and state

  **Call shape [`spwaterfallf_copy`](../../docs/core_catalog/bindings/audio.lm2#L29712):**

  ```lm2
  audio.dsp\liquid_dsp\spwaterfallf_copy(input__q)
  ```

  **C implementation:** [spwaterfall.proto.c:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=en#line-134)

  Source: [liquid.h:2474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2474) · [LMX adapter: audio.lm2:29706](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29706) · [liquid.h:2568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2568) · [LMX adapter: audio.lm2:29706](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29706)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_07e32b6cd61376d8).

  <a id="reading-method-capi_07e32b6cd61376d8"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\spwaterfallf_create`](../../docs/core_catalog/bindings/audio.lm2#L24904)

  Create spwaterfall object, fully defined

  **Call shape [`spwaterfallf_create`](../../docs/core_catalog/bindings/audio.lm2#L24904):**

  ```lm2
  audio.dsp\liquid_dsp\spwaterfallf_create(input__nfft input__wtype input__window_len input__delay input__time)
  ```

  **C implementation:** [spwaterfall.proto.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=en#line-73)

  Source: [liquid.h:2456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2456) · [LMX adapter: audio.lm2:24892](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24892) · [liquid.h:2568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2568) · [LMX adapter: audio.lm2:24892](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24892)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_65971249dcc76731).

  <a id="reading-method-capi_65971249dcc76731"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\spwaterfallf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L31016)

  Create default spwaterfall object (Kaiser-Bessel window)

  **Call shape [`spwaterfallf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L31016):**

  ```lm2
  audio.dsp\liquid_dsp\spwaterfallf_create_default(input__nfft input__time)
  ```

  **C implementation:** [spwaterfall.proto.c:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=en#line-122)

  Source: [liquid.h:2468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2468) · [LMX adapter: audio.lm2:31009](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31009) · [liquid.h:2568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2568) · [LMX adapter: audio.lm2:31009](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31009)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_354a93103c6175f2).

  <a id="reading-method-capi_354a93103c6175f2"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\spwaterfallf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L29738)

  Destroy spwaterfall object, freeing all internally-allocated memory

  **Call shape [`spwaterfallf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L29738):**

  ```lm2
  audio.dsp\liquid_dsp\spwaterfallf_destroy(input__q)
  ```

  **C implementation:** [spwaterfall.proto.c:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=en#line-162)

  Source: [liquid.h:2477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2477) · [LMX adapter: audio.lm2:29726](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29726) · [liquid.h:2568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2568) · [LMX adapter: audio.lm2:29726](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29726)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c45ca892b61a4c38).

  <a id="reading-method-capi_c45ca892b61a4c38"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\spwaterfallf_export`](../../docs/core_catalog/bindings/audio.lm2#L23643)

  Export set of files for plotting

  **Call shape [`spwaterfallf_export`](../../docs/core_catalog/bindings/audio.lm2#L23643):**

  ```lm2
  audio.dsp\liquid_dsp\spwaterfallf_export(input__q input__base)
  ```

  **C implementation:** [spwaterfall.proto.c:331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=en#line-331)

  Source: [liquid.h:2556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2556) · [LMX adapter: audio.lm2:23635](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23635) · [liquid.h:2568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2568) · [LMX adapter: audio.lm2:23635](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23635)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d1826826a9e04553).

  <a id="reading-method-capi_d1826826a9e04553"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\spwaterfallf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L29767)

  Get delay between transforms used in spectral estimation

  **Call shape [`spwaterfallf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L29767):**

  ```lm2
  audio.dsp\liquid_dsp\spwaterfallf_get_delay(input__q)
  ```

  **C implementation:** [spwaterfall.proto.c:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=en#line-227)

  Source: [liquid.h:2502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2502) · [LMX adapter: audio.lm2:29761](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29761) · [liquid.h:2568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2568) · [LMX adapter: audio.lm2:29761](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29761)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2ad83922a0057e6d).

  <a id="reading-method-capi_2ad83922a0057e6d"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\spwaterfallf_get_num_freq`](../../docs/core_catalog/bindings/audio.lm2#L29773)

  Get FFT size (columns in PSD output)

  **Call shape [`spwaterfallf_get_num_freq`](../../docs/core_catalog/bindings/audio.lm2#L29773):**

  ```lm2
  audio.dsp\liquid_dsp\spwaterfallf_get_num_freq(input__q)
  ```

  <a id="worked-capi_b0db5670f139b53f"></a>
  **LMX example · `spwaterfallf_get_num_freq`**

  Compare the result of `spwaterfallf_get_num_freq` with a threshold of 16, including the boundary.

  ```lm2
  measured :uint audio.dsp\liquid_dsp\spwaterfallf_get_num_freq(_q)
  atLeast16 :int (measured >= 16)
  ```

  The test is false for 15 and true for 16. The measured value remains available.

  **C implementation:** [spwaterfall.proto.c:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=en#line-209)

  Source: [liquid.h:2493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2493) · [LMX adapter: audio.lm2:29761](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29761) · [liquid.h:2568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2568) · [LMX adapter: audio.lm2:29761](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29761)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b0db5670f139b53f).

  <a id="reading-method-capi_b0db5670f139b53f"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\spwaterfallf_get_num_samples_total`](../../docs/core_catalog/bindings/audio.lm2#L29795)

  Get number of samples processed since object was created

  **Call shape [`spwaterfallf_get_num_samples_total`](../../docs/core_catalog/bindings/audio.lm2#L29795):**

  ```lm2
  audio.dsp\liquid_dsp\spwaterfallf_get_num_samples_total(input__q)
  ```

  **C implementation:** [spwaterfall.proto.c:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=en#line-203)

  Source: [liquid.h:2490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2490) · [LMX adapter: audio.lm2:29789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29789) · [liquid.h:2568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2568) · [LMX adapter: audio.lm2:29789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29789)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_09bce4a3982425ab).

  <a id="reading-method-capi_09bce4a3982425ab"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\spwaterfallf_get_num_time`](../../docs/core_catalog/bindings/audio.lm2#L29779)

  Get number of accumulated FFTs (rows in PSD output)

  **Call shape [`spwaterfallf_get_num_time`](../../docs/core_catalog/bindings/audio.lm2#L29779):**

  ```lm2
  audio.dsp\liquid_dsp\spwaterfallf_get_num_time(input__q)
  ```

  **C implementation:** [spwaterfall.proto.c:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=en#line-215)

  Source: [liquid.h:2496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2496) · [LMX adapter: audio.lm2:29761](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29761) · [liquid.h:2568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2568) · [LMX adapter: audio.lm2:29761](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29761)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6da609505bda31e1).

  <a id="reading-method-capi_6da609505bda31e1"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\spwaterfallf_get_psd`](../../docs/core_catalog/bindings/audio.lm2#L29722)

  Get power spectral density (PSD), size: nfft x time

  **Call shape [`spwaterfallf_get_psd`](../../docs/core_catalog/bindings/audio.lm2#L29722):**

  ```lm2
  audio.dsp\liquid_dsp\spwaterfallf_get_psd(input__q)
  ```

  **C implementation:** [spwaterfall.proto.c:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=en#line-239)

  Source: [liquid.h:2508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2508) · [LMX adapter: audio.lm2:29716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29716) · [liquid.h:2568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2568) · [LMX adapter: audio.lm2:29716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29716)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2cdf5b58ceaea65d).

  <a id="reading-method-capi_2cdf5b58ceaea65d"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\spwaterfallf_get_window_len`](../../docs/core_catalog/bindings/audio.lm2#L29785)

  Get window length used in spectral estimation

  **Call shape [`spwaterfallf_get_window_len`](../../docs/core_catalog/bindings/audio.lm2#L29785):**

  ```lm2
  audio.dsp\liquid_dsp\spwaterfallf_get_window_len(input__q)
  ```

  **C implementation:** [spwaterfall.proto.c:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=en#line-221)

  Source: [liquid.h:2499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2499) · [LMX adapter: audio.lm2:29761](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29761) · [liquid.h:2568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2568) · [LMX adapter: audio.lm2:29761](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29761)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6ab6cd14982b15cd).

  <a id="reading-method-capi_6ab6cd14982b15cd"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\spwaterfallf_get_wtype`](../../docs/core_catalog/bindings/audio.lm2#L29744)

  Get window type used in spectral estimation

  **Call shape [`spwaterfallf_get_wtype`](../../docs/core_catalog/bindings/audio.lm2#L29744):**

  ```lm2
  audio.dsp\liquid_dsp\spwaterfallf_get_wtype(input__q)
  ```

  **C implementation:** [spwaterfall.proto.c:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=en#line-233)

  Source: [liquid.h:2505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2505) · [LMX adapter: audio.lm2:29726](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29726) · [liquid.h:2568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2568) · [LMX adapter: audio.lm2:29726](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29726)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f2f5c75a3f6bc867).

  <a id="reading-method-capi_f2f5c75a3f6bc867"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\spwaterfallf_print`](../../docs/core_catalog/bindings/audio.lm2#L29750)

  Print internal state of the object to stdout

  **Call shape [`spwaterfallf_print`](../../docs/core_catalog/bindings/audio.lm2#L29750):**

  ```lm2
  audio.dsp\liquid_dsp\spwaterfallf_print(input__q)
  ```

  **C implementation:** [spwaterfall.proto.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=en#line-196)

  Source: [liquid.h:2487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2487) · [LMX adapter: audio.lm2:29726](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29726) · [liquid.h:2568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2568) · [LMX adapter: audio.lm2:29726](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29726)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2067373f1d8bf1ba).

  <a id="reading-method-capi_2067373f1d8bf1ba"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\spwaterfallf_push`](../../docs/core_catalog/bindings/audio.lm2#L23694)

  Push a single sample into the object, executing internal transform as necessary.

  **Call shape [`spwaterfallf_push`](../../docs/core_catalog/bindings/audio.lm2#L23694):**

  ```lm2
  audio.dsp\liquid_dsp\spwaterfallf_push(input__q input__x)
  ```

  **C implementation:** [spwaterfall.proto.c:302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=en#line-302)

  Source: [liquid.h:2540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2540) · [LMX adapter: audio.lm2:23686](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23686) · [liquid.h:2568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2568) · [LMX adapter: audio.lm2:23686](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23686)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_94193981ade9ddcf).

  <a id="reading-method-capi_94193981ade9ddcf"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\spwaterfallf_reset`](../../docs/core_catalog/bindings/audio.lm2#L29757)

  Reset the object to its original state completely. This effectively executes the clear() method and then resets the internal buffer

  **Call shape [`spwaterfallf_reset`](../../docs/core_catalog/bindings/audio.lm2#L29757):**

  ```lm2
  audio.dsp\liquid_dsp\spwaterfallf_reset(input__q)
  ```

  **C implementation:** [spwaterfall.proto.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=en#line-187)

  Source: [liquid.h:2483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2483) · [LMX adapter: audio.lm2:29726](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29726) · [liquid.h:2568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2568) · [LMX adapter: audio.lm2:29726](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29726)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_992f9b298fbb7144).

  <a id="reading-method-capi_992f9b298fbb7144"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\spwaterfallf_set_commands`](../../docs/core_catalog/bindings/audio.lm2#L23655)

  Set commands for executing directly before 'plot' statement.

  **Call shape [`spwaterfallf_set_commands`](../../docs/core_catalog/bindings/audio.lm2#L23655):**

  ```lm2
  audio.dsp\liquid_dsp\spwaterfallf_set_commands(input__q input__commands)
  ```

  **C implementation:** [spwaterfall.proto.c:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=en#line-275)

  Source: [liquid.h:2534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2534) · [LMX adapter: audio.lm2:23647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23647) · [liquid.h:2568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2568) · [LMX adapter: audio.lm2:23647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23647)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ac940a2fcb0c658c).

  <a id="reading-method-capi_ac940a2fcb0c658c"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\spwaterfallf_set_dims`](../../docs/core_catalog/bindings/audio.lm2#L23723)

  Set the canvas size. This is for display purposes only when generating the output image.

  **Call shape [`spwaterfallf_set_dims`](../../docs/core_catalog/bindings/audio.lm2#L23723):**

  ```lm2
  audio.dsp\liquid_dsp\spwaterfallf_set_dims(input__q input__width input__height)
  ```

  **C implementation:** [spwaterfall.proto.c:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=en#line-265)

  Source: [liquid.h:2525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2525) · [LMX adapter: audio.lm2:23714](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23714) · [liquid.h:2568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2568) · [LMX adapter: audio.lm2:23714](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23714)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_849244f5dd243a73).

  <a id="reading-method-capi_849244f5dd243a73"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\spwaterfallf_set_freq`](../../docs/core_catalog/bindings/audio.lm2#L23669)

  Set the center frequency of the received signal. This is for display purposes only when generating the output image.

  **Call shape [`spwaterfallf_set_freq`](../../docs/core_catalog/bindings/audio.lm2#L23669):**

  ```lm2
  audio.dsp\liquid_dsp\spwaterfallf_set_freq(input__q input__freq)
  ```

  **C implementation:** [spwaterfall.proto.c:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=en#line-245)

  Source: [liquid.h:2511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2511) · [LMX adapter: audio.lm2:23660](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23660) · [liquid.h:2568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2568) · [LMX adapter: audio.lm2:23660](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23660)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e29a38e6b1fefab0).

  <a id="reading-method-capi_e29a38e6b1fefab0"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\spwaterfallf_set_rate`](../../docs/core_catalog/bindings/audio.lm2#L23682)

  Set the sample rate (frequency) of the received signal. This is for display purposes only when generating the output image.

  **Call shape [`spwaterfallf_set_rate`](../../docs/core_catalog/bindings/audio.lm2#L23682):**

  ```lm2
  audio.dsp\liquid_dsp\spwaterfallf_set_rate(input__q input__rate)
  ```

  **C implementation:** [spwaterfall.proto.c:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=en#line-253)

  Source: [liquid.h:2518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2518) · [LMX adapter: audio.lm2:23673](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23673) · [liquid.h:2568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2568) · [LMX adapter: audio.lm2:23673](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23673)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5c632846911db041).

  <a id="reading-method-capi_5c632846911db041"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\spwaterfallf_write`](../../docs/core_catalog/bindings/audio.lm2#L23709)

  Write a block of samples to the object, executing internal transform as necessary.

  **Call shape [`spwaterfallf_write`](../../docs/core_catalog/bindings/audio.lm2#L23709):**

  ```lm2
  audio.dsp\liquid_dsp\spwaterfallf_write(input__q input__x input__n)
  ```

  **C implementation:** [spwaterfall.proto.c:317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=en#line-317)

  Source: [liquid.h:2547](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2547) · [LMX adapter: audio.lm2:23699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23699) · [liquid.h:2568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2568) · [LMX adapter: audio.lm2:23699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23699)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_44c9f9f77d924e18).

  <a id="reading-method-capi_44c9f9f77d924e18"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

[All operator groups](../operators.en.md) · [Signal processing](audio-dsp.en.md)
