# Spectral transforms

Spectral transforms — the liquid-dsp library.

[All operator groups](../operators.en.md) · [Signal processing](audio-dsp.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `audio\dsp`.

FFT converts a block between time and frequency representations. Spectrum analyzers accumulate estimates across successive blocks; spectrogram and waterfall operations also relate the spectrum to time.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| liquid-dsp | [Help](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lm2) · [Example](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#example) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L4720) | Streaming filters, modulation, resampling and signal-processing primitives. |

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

- [`audio\dsp\asgramcf_autoscale_disable`](../../docs/core_catalog/bindings/audio.lm2#L5227)

  Disable automatic display scaling based on noise floor estimation

  **Call shape [`asgramcf_autoscale_disable`](../../docs/core_catalog/bindings/audio.lm2#L5227):**

  ```lm2
  audio\dsp\liquid_dsp\asgramcf_autoscale_disable(input__q)
  ```

  **C implementation:** [asgram.proto.c:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fasgram.proto.c&lang=en#line-137)

  Source: [liquid.h:2377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2377) · [LMX adapter: audio.lm2:5221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5221) · [liquid.h:2428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2428) · [LMX adapter: audio.lm2:5221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5221)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_428ca2c7d43b819d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:2428 (liquid_dsp: asgramcf_autoscale_disable)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2428) · [LMX adapter: audio.lm2:5221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5221)

- [`audio\dsp\asgramcf_autoscale_enable`](../../docs/core_catalog/bindings/audio.lm2#L5233)

  Enable automatic display scaling based on noise floor estimation

  **Call shape [`asgramcf_autoscale_enable`](../../docs/core_catalog/bindings/audio.lm2#L5233):**

  ```lm2
  audio\dsp\liquid_dsp\asgramcf_autoscale_enable(input__q)
  ```

  **C implementation:** [asgram.proto.c:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fasgram.proto.c&lang=en#line-130)

  Source: [liquid.h:2374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2374) · [LMX adapter: audio.lm2:5221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5221) · [liquid.h:2428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2428) · [LMX adapter: audio.lm2:5221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5221)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e87d8b230d85c91d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:2428 (liquid_dsp: asgramcf_autoscale_enable)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2428) · [LMX adapter: audio.lm2:5221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5221)

- [`audio\dsp\asgramcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L5217)

  Copy object including all internal objects and state

  **Call shape [`asgramcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L5217):**

  ```lm2
  audio\dsp\liquid_dsp\asgramcf_copy(input__q)
  ```

  **C implementation:** [asgram.proto.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fasgram.proto.c&lang=en#line-85)

  Source: [liquid.h:2365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2365) · [LMX adapter: audio.lm2:5211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5211) · [liquid.h:2428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2428) · [LMX adapter: audio.lm2:5211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5211)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b753a3c055cb6de2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:2428 (liquid_dsp: asgramcf_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2428) · [LMX adapter: audio.lm2:5211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5211)

- [`audio\dsp\asgramcf_create`](../../docs/core_catalog/bindings/audio.lm2#L31027)

  Create asgram object with size _nfft

  **Call shape [`asgramcf_create`](../../docs/core_catalog/bindings/audio.lm2#L31027):**

  ```lm2
  audio\dsp\liquid_dsp\asgramcf_create(input__nfft)
  ```

  **C implementation:** [asgram.proto.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fasgram.proto.c&lang=en#line-54)

  Source: [liquid.h:2361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2361) · [LMX adapter: audio.lm2:31021](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31021) · [liquid.h:2428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2428) · [LMX adapter: audio.lm2:31021](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31021)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f08c4af111f090c8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:2428 (liquid_dsp: asgramcf_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2428) · [LMX adapter: audio.lm2:31021](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31021)

- [`audio\dsp\asgramcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5239)

  Destroy asgram object, freeing all internally-allocated memory

  **Call shape [`asgramcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5239):**

  ```lm2
  audio\dsp\liquid_dsp\asgramcf_destroy(input__q)
  ```

  **C implementation:** [asgram.proto.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fasgram.proto.c&lang=en#line-109)

  Source: [liquid.h:2368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2368) · [LMX adapter: audio.lm2:5221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5221) · [liquid.h:2428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2428) · [LMX adapter: audio.lm2:5221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5221)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e80207c2cf98e1d9).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:2428 (liquid_dsp: asgramcf_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2428) · [LMX adapter: audio.lm2:5221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5221)

- [`audio\dsp\asgramcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L10066)

  Compute spectral periodogram output from current buffer contents and return the ascii character string to display along with the peak value and its frequency location

  **Call shape [`asgramcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L10066):**

  ```lm2
  audio\dsp\liquid_dsp\asgramcf_execute(input__q input__ascii input__peakval input__peakfreq)
  ```

  **C implementation:** [asgram.proto.c:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fasgram.proto.c&lang=en#line-209)

  Source: [liquid.h:2412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2412) · [LMX adapter: audio.lm2:10054](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10054) · [liquid.h:2428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2428) · [LMX adapter: audio.lm2:10054](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10054)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_7fb065d737ce9a81).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:2428 (liquid_dsp: asgramcf_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2428) · [LMX adapter: audio.lm2:10054](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10054)

- [`audio\dsp\asgramcf_print`](../../docs/core_catalog/bindings/audio.lm2#L5245)

  Compute spectral periodogram output from current buffer contents and print standard format to stdout

  **Call shape [`asgramcf_print`](../../docs/core_catalog/bindings/audio.lm2#L5245):**

  ```lm2
  audio\dsp\liquid_dsp\asgramcf_print(input__q)
  ```

  **C implementation:** [asgram.proto.c:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fasgram.proto.c&lang=en#line-279)

  Source: [liquid.h:2424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2424) · [LMX adapter: audio.lm2:5221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5221) · [liquid.h:2428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2428) · [LMX adapter: audio.lm2:5221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5221)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3eefc1b52e9dd21d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:2428 (liquid_dsp: asgramcf_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2428) · [LMX adapter: audio.lm2:5221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5221)

- [`audio\dsp\asgramcf_push`](../../docs/core_catalog/bindings/audio.lm2#L10049)

  Push a single sample into the asgram object, executing internal transform as necessary.

  **Call shape [`asgramcf_push`](../../docs/core_catalog/bindings/audio.lm2#L10049):**

  ```lm2
  audio\dsp\liquid_dsp\asgramcf_push(input__q input__x)
  ```

  **C implementation:** [asgram.proto.c:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fasgram.proto.c&lang=en#line-185)

  Source: [liquid.h:2396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2396) · [LMX adapter: audio.lm2:10041](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10041) · [liquid.h:2428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2428) · [LMX adapter: audio.lm2:10041](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10041)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5d98526aa7228682).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:2428 (liquid_dsp: asgramcf_push)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2428) · [LMX adapter: audio.lm2:10041](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10041)

- [`audio\dsp\asgramcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L5251)

  Reset the internal state of the asgram object

  **Call shape [`asgramcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L5251):**

  ```lm2
  audio\dsp\liquid_dsp\asgramcf_reset(input__q)
  ```

  **C implementation:** [asgram.proto.c:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fasgram.proto.c&lang=en#line-124)

  Source: [liquid.h:2371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2371) · [LMX adapter: audio.lm2:5221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5221) · [liquid.h:2428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2428) · [LMX adapter: audio.lm2:5221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5221)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2b7304ebb311c7b6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:2428 (liquid_dsp: asgramcf_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2428) · [LMX adapter: audio.lm2:5221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5221)

- [`audio\dsp\asgramcf_set_display`](../../docs/core_catalog/bindings/audio.lm2#L10022)

  Set the display's 10 characters for output string starting from the weakest and ending with the strongest

  **Call shape [`asgramcf_set_display`](../../docs/core_catalog/bindings/audio.lm2#L10022):**

  ```lm2
  audio\dsp\liquid_dsp\asgramcf_set_display(input__q input__ascii)
  ```

  **C implementation:** [asgram.proto.c:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fasgram.proto.c&lang=en#line-166)

  Source: [liquid.h:2389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2389) · [LMX adapter: audio.lm2:10014](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10014) · [liquid.h:2428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2428) · [LMX adapter: audio.lm2:10014](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10014)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c5ea3bd5455f81e3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:2428 (liquid_dsp: asgramcf_set_display)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2428) · [LMX adapter: audio.lm2:10014](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10014)

- [`audio\dsp\asgramcf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L10036)

  Set the scale and offset for spectrogram in terms of dB for display purposes

  **Call shape [`asgramcf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L10036):**

  ```lm2
  audio\dsp\liquid_dsp\asgramcf_set_scale(input__q input__ref input__div)
  ```

  **C implementation:** [asgram.proto.c:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fasgram.proto.c&lang=en#line-147)

  Source: [liquid.h:2380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2380) · [LMX adapter: audio.lm2:10027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10027) · [liquid.h:2428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2428) · [LMX adapter: audio.lm2:10027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10027)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f8fa44d6ad9781d3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:2428 (liquid_dsp: asgramcf_set_scale)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2428) · [LMX adapter: audio.lm2:10027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10027)

- [`audio\dsp\asgramcf_write`](../../docs/core_catalog/bindings/audio.lm2#L10081)

  Write a block of samples to the asgram object, executing internal transforms as necessary.

  **Call shape [`asgramcf_write`](../../docs/core_catalog/bindings/audio.lm2#L10081):**

  ```lm2
  audio\dsp\liquid_dsp\asgramcf_write(input__q input__x input__n)
  ```

  **C implementation:** [asgram.proto.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fasgram.proto.c&lang=en#line-196)

  Source: [liquid.h:2403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2403) · [LMX adapter: audio.lm2:10071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10071) · [liquid.h:2428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2428) · [LMX adapter: audio.lm2:10071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10071)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0d6c880f55645ce2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:2428 (liquid_dsp: asgramcf_write)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2428) · [LMX adapter: audio.lm2:10071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10071)

- [`audio\dsp\asgramf_autoscale_disable`](../../docs/core_catalog/bindings/audio.lm2#L5272)

  Disable automatic display scaling based on noise floor estimation

  **Call shape [`asgramf_autoscale_disable`](../../docs/core_catalog/bindings/audio.lm2#L5272):**

  ```lm2
  audio\dsp\liquid_dsp\asgramf_autoscale_disable(input__q)
  ```

  **C implementation:** [asgram.proto.c:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fasgram.proto.c&lang=en#line-137)

  Source: [liquid.h:2377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2377) · [LMX adapter: audio.lm2:5266](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5266) · [liquid.h:2433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2433) · [LMX adapter: audio.lm2:5266](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5266)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1dbb708d3c61d4ad).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:2433 (liquid_dsp: asgramf_autoscale_disable)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2433) · [LMX adapter: audio.lm2:5266](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5266)

- [`audio\dsp\asgramf_autoscale_enable`](../../docs/core_catalog/bindings/audio.lm2#L5278)

  Enable automatic display scaling based on noise floor estimation

  **Call shape [`asgramf_autoscale_enable`](../../docs/core_catalog/bindings/audio.lm2#L5278):**

  ```lm2
  audio\dsp\liquid_dsp\asgramf_autoscale_enable(input__q)
  ```

  **C implementation:** [asgram.proto.c:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fasgram.proto.c&lang=en#line-130)

  Source: [liquid.h:2374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2374) · [LMX adapter: audio.lm2:5266](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5266) · [liquid.h:2433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2433) · [LMX adapter: audio.lm2:5266](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5266)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_aa0ea775c6fbf8b8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:2433 (liquid_dsp: asgramf_autoscale_enable)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2433) · [LMX adapter: audio.lm2:5266](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5266)

- [`audio\dsp\asgramf_copy`](../../docs/core_catalog/bindings/audio.lm2#L5262)

  Copy object including all internal objects and state

  **Call shape [`asgramf_copy`](../../docs/core_catalog/bindings/audio.lm2#L5262):**

  ```lm2
  audio\dsp\liquid_dsp\asgramf_copy(input__q)
  ```

  <a id="worked-capi_e7d30974669dabfa"></a>
  **LMX example · `asgramf_copy`**

  Collect the inputs of `asgramf_copy` in one method description.

  ```lm2
  ReadAsgramfCopy:
      _q :audio\dsp\liquid_dsp\asgramf
      return: audio\dsp\liquid_dsp\asgramf
      run:
          return: audio\dsp\liquid_dsp\asgramf_copy(_q)
  ```

  Calling `run` yields a `asgramf` value that another method of the same input type can receive.

  **C implementation:** [asgram.proto.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fasgram.proto.c&lang=en#line-85)

  Source: [liquid.h:2365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2365) · [LMX adapter: audio.lm2:5256](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5256) · [liquid.h:2433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2433) · [LMX adapter: audio.lm2:5256](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5256)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e7d30974669dabfa).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:2433 (liquid_dsp: asgramf_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2433) · [LMX adapter: audio.lm2:5256](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5256)

- [`audio\dsp\asgramf_create`](../../docs/core_catalog/bindings/audio.lm2#L31037)

  Create asgram object with size _nfft

  **Call shape [`asgramf_create`](../../docs/core_catalog/bindings/audio.lm2#L31037):**

  ```lm2
  audio\dsp\liquid_dsp\asgramf_create(input__nfft)
  ```

  **C implementation:** [asgram.proto.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fasgram.proto.c&lang=en#line-54)

  Source: [liquid.h:2361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2361) · [LMX adapter: audio.lm2:31031](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31031) · [liquid.h:2433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2433) · [LMX adapter: audio.lm2:31031](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31031)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_41d6a48860aaa795).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:2433 (liquid_dsp: asgramf_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2433) · [LMX adapter: audio.lm2:31031](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31031)

- [`audio\dsp\asgramf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5284)

  Destroy asgram object, freeing all internally-allocated memory

  **Call shape [`asgramf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5284):**

  ```lm2
  audio\dsp\liquid_dsp\asgramf_destroy(input__q)
  ```

  **C implementation:** [asgram.proto.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fasgram.proto.c&lang=en#line-109)

  Source: [liquid.h:2368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2368) · [LMX adapter: audio.lm2:5266](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5266) · [liquid.h:2433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2433) · [LMX adapter: audio.lm2:5266](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5266)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_33693d269813584e).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:2433 (liquid_dsp: asgramf_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2433) · [LMX adapter: audio.lm2:5266](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5266)

- [`audio\dsp\asgramf_execute`](../../docs/core_catalog/bindings/audio.lm2#L10138)

  Compute spectral periodogram output from current buffer contents and return the ascii character string to display along with the peak value and its frequency location

  **Call shape [`asgramf_execute`](../../docs/core_catalog/bindings/audio.lm2#L10138):**

  ```lm2
  audio\dsp\liquid_dsp\asgramf_execute(input__q input__ascii input__peakval input__peakfreq)
  ```

  **C implementation:** [asgram.proto.c:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fasgram.proto.c&lang=en#line-209)

  Source: [liquid.h:2412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2412) · [LMX adapter: audio.lm2:10126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10126) · [liquid.h:2433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2433) · [LMX adapter: audio.lm2:10126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10126)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_71b362e6ab8bc7bf).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:2433 (liquid_dsp: asgramf_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2433) · [LMX adapter: audio.lm2:10126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10126)

- [`audio\dsp\asgramf_print`](../../docs/core_catalog/bindings/audio.lm2#L5290)

  Compute spectral periodogram output from current buffer contents and print standard format to stdout

  **Call shape [`asgramf_print`](../../docs/core_catalog/bindings/audio.lm2#L5290):**

  ```lm2
  audio\dsp\liquid_dsp\asgramf_print(input__q)
  ```

  **C implementation:** [asgram.proto.c:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fasgram.proto.c&lang=en#line-279)

  Source: [liquid.h:2424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2424) · [LMX adapter: audio.lm2:5266](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5266) · [liquid.h:2433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2433) · [LMX adapter: audio.lm2:5266](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5266)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_55d8a1a693c52e28).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:2433 (liquid_dsp: asgramf_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2433) · [LMX adapter: audio.lm2:5266](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5266)

- [`audio\dsp\asgramf_push`](../../docs/core_catalog/bindings/audio.lm2#L10107)

  Push a single sample into the asgram object, executing internal transform as necessary.

  **Call shape [`asgramf_push`](../../docs/core_catalog/bindings/audio.lm2#L10107):**

  ```lm2
  audio\dsp\liquid_dsp\asgramf_push(input__q input__x)
  ```

  **C implementation:** [asgram.proto.c:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fasgram.proto.c&lang=en#line-185)

  Source: [liquid.h:2396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2396) · [LMX adapter: audio.lm2:10099](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10099) · [liquid.h:2433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2433) · [LMX adapter: audio.lm2:10099](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10099)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ac7ae770b40a648c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:2433 (liquid_dsp: asgramf_push)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2433) · [LMX adapter: audio.lm2:10099](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10099)

- [`audio\dsp\asgramf_reset`](../../docs/core_catalog/bindings/audio.lm2#L5296)

  Reset the internal state of the asgram object

  **Call shape [`asgramf_reset`](../../docs/core_catalog/bindings/audio.lm2#L5296):**

  ```lm2
  audio\dsp\liquid_dsp\asgramf_reset(input__q)
  ```

  **C implementation:** [asgram.proto.c:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fasgram.proto.c&lang=en#line-124)

  Source: [liquid.h:2371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2371) · [LMX adapter: audio.lm2:5266](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5266) · [liquid.h:2433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2433) · [LMX adapter: audio.lm2:5266](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5266)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9a0b89ff3962357b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:2433 (liquid_dsp: asgramf_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2433) · [LMX adapter: audio.lm2:5266](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5266)

- [`audio\dsp\asgramf_set_display`](../../docs/core_catalog/bindings/audio.lm2#L10094)

  Set the display's 10 characters for output string starting from the weakest and ending with the strongest

  **Call shape [`asgramf_set_display`](../../docs/core_catalog/bindings/audio.lm2#L10094):**

  ```lm2
  audio\dsp\liquid_dsp\asgramf_set_display(input__q input__ascii)
  ```

  **C implementation:** [asgram.proto.c:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fasgram.proto.c&lang=en#line-166)

  Source: [liquid.h:2389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2389) · [LMX adapter: audio.lm2:10086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10086) · [liquid.h:2433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2433) · [LMX adapter: audio.lm2:10086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10086)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_105a320a62faabf4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:2433 (liquid_dsp: asgramf_set_display)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2433) · [LMX adapter: audio.lm2:10086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10086)

- [`audio\dsp\asgramf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L10121)

  Set the scale and offset for spectrogram in terms of dB for display purposes

  **Call shape [`asgramf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L10121):**

  ```lm2
  audio\dsp\liquid_dsp\asgramf_set_scale(input__q input__ref input__div)
  ```

  **C implementation:** [asgram.proto.c:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fasgram.proto.c&lang=en#line-147)

  Source: [liquid.h:2380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2380) · [LMX adapter: audio.lm2:10112](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10112) · [liquid.h:2433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2433) · [LMX adapter: audio.lm2:10112](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10112)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_7b565ca63f1608c0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:2433 (liquid_dsp: asgramf_set_scale)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2433) · [LMX adapter: audio.lm2:10112](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10112)

- [`audio\dsp\asgramf_write`](../../docs/core_catalog/bindings/audio.lm2#L10153)

  Write a block of samples to the asgram object, executing internal transforms as necessary.

  **Call shape [`asgramf_write`](../../docs/core_catalog/bindings/audio.lm2#L10153):**

  ```lm2
  audio\dsp\liquid_dsp\asgramf_write(input__q input__x input__n)
  ```

  **C implementation:** [asgram.proto.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fasgram.proto.c&lang=en#line-196)

  Source: [liquid.h:2403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2403) · [LMX adapter: audio.lm2:10143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10143) · [liquid.h:2433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2433) · [LMX adapter: audio.lm2:10143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10143)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_50bb99f50c28e0e2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:2433 (liquid_dsp: asgramf_write)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2433) · [LMX adapter: audio.lm2:10143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10143)

<a id="family-dsp-fft"></a>
### Fourier transforms

| Arguments | Meaning and use |
| --- | --- |
| `_p` | Prepared FFT plan retained between executions. |
| `_n`, `_x`, `_y` | Transform length and input/output arrays of the appropriate type. |
| `_dir`, `_type`, `_flags` | FFT direction or real-transform type, and planning flags. |

- [`audio\dsp\fft_create_plan`](../../docs/core_catalog/bindings/audio.lm2#L25379)

  **Call shape [`fft_create_plan`](../../docs/core_catalog/bindings/audio.lm2#L25379):**

  ```lm2
  audio\dsp\liquid_dsp\fft_create_plan(input__n input__x input__y input__dir input__flags)
  ```

  **C implementation:** [fft_common.proto.c:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Ffft_common.proto.c&lang=en#line-123)

  Source: [liquid.h:2155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2155) · [LMX adapter: audio.lm2:25367](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25367)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2513b37350325117).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:2155 (liquid_dsp: fft_create_plan)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2155) · [LMX adapter: audio.lm2:25367](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25367)

- [`audio\dsp\fft_create_plan_r2r_1d`](../../docs/core_catalog/bindings/audio.lm2#L25113)

  **Call shape [`fft_create_plan_r2r_1d`](../../docs/core_catalog/bindings/audio.lm2#L25113):**

  ```lm2
  audio\dsp\liquid_dsp\fft_create_plan_r2r_1d(input__n input__x input__y input__type input__flags)
  ```

  **C implementation:** [fft_r2r_1d.proto.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Ffft_r2r_1d.proto.c&lang=en#line-38)

  Source: [liquid.h:2155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2155) · [LMX adapter: audio.lm2:25101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25101)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_422888000bf8748f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:2155 (liquid_dsp: fft_create_plan_r2r_1d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2155) · [LMX adapter: audio.lm2:25101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25101)

- [`audio\dsp\fft_destroy_plan`](../../docs/core_catalog/bindings/audio.lm2#L6972)

  Destroy transform and free all internally-allocated memory

  **Call shape [`fft_destroy_plan`](../../docs/core_catalog/bindings/audio.lm2#L6972):**

  ```lm2
  audio\dsp\liquid_dsp\fft_destroy_plan(input__p)
  ```

  **C implementation:** [fft_common.proto.c:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Ffft_common.proto.c&lang=en#line-162)

  Source: [liquid.h:2112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2112) · [LMX adapter: audio.lm2:6966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6966) · [liquid.h:2155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2155) · [LMX adapter: audio.lm2:6966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6966)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5bee5b53a0ec3e23).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:2155 (liquid_dsp: fft_destroy_plan)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2155) · [LMX adapter: audio.lm2:6966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6966)

- [`audio\dsp\fft_execute`](../../docs/core_catalog/bindings/audio.lm2#L6978)

  Run the transform on the assigned input buffer and write the result to the assigned output buffer.

  **Call shape [`fft_execute`](../../docs/core_catalog/bindings/audio.lm2#L6978):**

  ```lm2
  audio\dsp\liquid_dsp\fft_execute(input__p)
  ```

  <a id="worked-capi_7f706b2572b7504a"></a>
  **LMX example · `fft_execute`**

  Compare the result of `fft_execute` with a reference value `expected` of the same type.

  ```lm2
  int: observed := audio\dsp\liquid_dsp\fft_execute(_p), matches := observed = expected
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  **C implementation:** [fft_common.proto.c:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Ffft_common.proto.c&lang=en#line-291)

  Source: [liquid.h:2120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2120) · [LMX adapter: audio.lm2:6966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6966) · [liquid.h:2155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2155) · [LMX adapter: audio.lm2:6966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6966)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_7f706b2572b7504a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:2155 (liquid_dsp: fft_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2155) · [LMX adapter: audio.lm2:6966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6966)

- [`audio\dsp\fft_free`](../../docs/core_catalog/bindings/audio.lm2#L28457)

  Free the one-dimensional array allocated by fft_malloc.

  **Call shape [`fft_free`](../../docs/core_catalog/bindings/audio.lm2#L28457):**

  ```lm2
  audio\dsp\liquid_dsp\fft_free(input__x)
  ```

  **C implementation:** [fft_common.proto.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Ffft_common.proto.c&lang=en#line-112)

  Source: [liquid.h:2084](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2084) · [LMX adapter: audio.lm2:28452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28452) · [liquid.h:2155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2155) · [LMX adapter: audio.lm2:28452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28452)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d0d630a56837f614).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:2155 (liquid_dsp: fft_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2155) · [LMX adapter: audio.lm2:28452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28452)

- [`audio\dsp\fft_malloc`](../../docs/core_catalog/bindings/audio.lm2#L30973)

  Allocate a one-dimensional array similar to the ordinary malloc. The implementation may internally align the allocated memory to support some optimizations. Use the result as the input or output array argument to one of the fft_create* methods. As with the ordinary malloc, the result must be typecast to the proper type. Memory allocated by this function must be deallocated by fft_free and not by the ordinary free.

  **Call shape [`fft_malloc`](../../docs/core_catalog/bindings/audio.lm2#L30973):**

  ```lm2
  audio\dsp\liquid_dsp\fft_malloc(input__n)
  ```

  **C implementation:** [fft_common.proto.c:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Ffft_common.proto.c&lang=en#line-105)

  Source: [liquid.h:2074](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2074) · [LMX adapter: audio.lm2:30965](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30965) · [liquid.h:2155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2155) · [LMX adapter: audio.lm2:30965](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30965)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5f7374fe37ea5957).

  **Further reading:** [DevDocs: malloc (related C operation)](https://devdocs.io/c/memory/malloc) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:2155 (liquid_dsp: fft_malloc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2155) · [LMX adapter: audio.lm2:30965](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30965)

- [`audio\dsp\fft_print_plan`](../../docs/core_catalog/bindings/audio.lm2#L6985)

  Print transform plan and internal strategy to stdout. This includes information on the strategy for computing large transforms with many prime factors or with large prime factors.

  **Call shape [`fft_print_plan`](../../docs/core_catalog/bindings/audio.lm2#L6985):**

  ```lm2
  audio\dsp\liquid_dsp\fft_print_plan(input__p)
  ```

  **C implementation:** [fft_common.proto.c:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Ffft_common.proto.c&lang=en#line-203)

  Source: [liquid.h:2115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2115) · [LMX adapter: audio.lm2:6966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6966) · [liquid.h:2155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2155) · [LMX adapter: audio.lm2:6966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6966)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0035b709d6aa36fb).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:2155 (liquid_dsp: fft_print_plan)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2155) · [LMX adapter: audio.lm2:6966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6966)

- [`audio\dsp\fft_r2r_1d_run`](../../docs/core_catalog/bindings/audio.lm2#L25129)

  Perform n-point real one-dimensional FFT allocating plan internally _nfft : fft size

  **Call shape [`fft_r2r_1d_run`](../../docs/core_catalog/bindings/audio.lm2#L25129):**

  ```lm2
  audio\dsp\liquid_dsp\fft_r2r_1d_run(input__n input__x input__y input__type input__flags)
  ```

  **C implementation:** [fft_common.proto.c:326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Ffft_common.proto.c&lang=en#line-326)

  Source: [liquid.h:2136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2136) · [LMX adapter: audio.lm2:25117](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25117) · [liquid.h:2155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2155) · [LMX adapter: audio.lm2:25117](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25117)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d72c5790164a3ce9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:2155 (liquid_dsp: fft_r2r_1d_run)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2155) · [LMX adapter: audio.lm2:25117](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25117)

- [`audio\dsp\fft_run`](../../docs/core_catalog/bindings/audio.lm2#L25395)

  Perform n-point FFT allocating plan internally _nfft : fft size

  **Call shape [`fft_run`](../../docs/core_catalog/bindings/audio.lm2#L25395):**

  ```lm2
  audio\dsp\liquid_dsp\fft_run(input__n input__x input__y input__dir input__flags)
  ```

  **C implementation:** [fft_common.proto.c:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Ffft_common.proto.c&lang=en#line-303)

  Source: [liquid.h:2124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2124) · [LMX adapter: audio.lm2:25383](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25383) · [liquid.h:2155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2155) · [LMX adapter: audio.lm2:25383](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25383)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_50517e5f08d2ce7b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:2155 (liquid_dsp: fft_run)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2155) · [LMX adapter: audio.lm2:25383](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25383)

- [`audio\dsp\fft_shift`](../../docs/core_catalog/bindings/audio.lm2#L21106)

  Perform _n-point FFT shift in O(n) time and O(1) memory

  **Call shape [`fft_shift`](../../docs/core_catalog/bindings/audio.lm2#L21106):**

  ```lm2
  audio\dsp\liquid_dsp\fft_shift(input__x input__n)
  ```

  **C implementation:** [fft_common.proto.c:344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Ffft_common.proto.c&lang=en#line-344)

  Source: [liquid.h:2148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2148) · [LMX adapter: audio.lm2:21098](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21098) · [liquid.h:2155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2155) · [LMX adapter: audio.lm2:21098](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21098)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_03287751a1c2f0f6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:2155 (liquid_dsp: fft_shift)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2155) · [LMX adapter: audio.lm2:21098](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21098)

- [`audio\dsp\liquid_fftwf_cleanup_wrapper`](../../docs/core_catalog/bindings/audio.lm2#L27504)

  If using fftw library (and not overridden with configuration), clean up planner's persistent data. This must be done outside any methods as fftw uses *static memory* in its planner which cannot be cleaned up if any other function or method in the calling process creates or uses an fftw plan.

  **Call shape [`liquid_fftwf_cleanup_wrapper`](../../docs/core_catalog/bindings/audio.lm2#L27504):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_fftwf_cleanup_wrapper()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  clean up fftw's static plan memory

  </details>

  **C implementation:** [fft_utilities.c:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Ffft_utilities.c&lang=en#line-34)

  Source: [fft_utilities.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Ffft_utilities.c&lang=en#line-33) · [liquid.h:2157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2157) · [LMX adapter: audio.lm2:27490](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27490)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_7068feb76556d86d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:2162 (liquid_dsp: liquid_fftwf_cleanup_wrapper)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2162) · [LMX adapter: audio.lm2:27490](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27490)

<a id="family-dsp-fftfilt"></a>
### FFT block filtering

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_h`, `_h_len` | Filter coefficients and their count. |
| `_x`, `_y`, `_n` | Input/output blocks of `_n` samples; `_n` is selected when creating the FFT filter. |
| `_scale` | Output-sample scale: a value for `set_scale`, a result location for `get_scale`. |

- [`audio\dsp\fftfilt_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L6843)

  Copy object including all internal objects and state

  **Call shape [`fftfilt_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L6843):**

  ```lm2
  audio\dsp\liquid_dsp\fftfilt_cccf_copy(input__q)
  ```

  **C implementation:** [fftfilt.proto.c:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffftfilt.proto.c&lang=en#line-101)

  Source: [liquid.h:3830](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3830) · [LMX adapter: audio.lm2:6837](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6837) · [liquid.h:3873](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3873) · [LMX adapter: audio.lm2:6837](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6837)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0e693d1b0bd2e33e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3873 (liquid_dsp: fftfilt_cccf_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3873) · [LMX adapter: audio.lm2:6837](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6837)

- [`audio\dsp\fftfilt_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L21495)

  Create FFT-based FIR filter using external coefficients

  **Call shape [`fftfilt_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L21495):**

  ```lm2
  audio\dsp\liquid_dsp\fftfilt_cccf_create(input__h input__h_len input__n)
  ```

  **C implementation:** [fftfilt.proto.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffftfilt.proto.c&lang=en#line-53)

  Source: [liquid.h:3822](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3822) · [LMX adapter: audio.lm2:21486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21486) · [liquid.h:3873](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3873) · [LMX adapter: audio.lm2:21486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21486)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1ff90db47df193bc).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3873 (liquid_dsp: fftfilt_cccf_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3873) · [LMX adapter: audio.lm2:21486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21486)

- [`audio\dsp\fftfilt_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6853)

  Destroy filter object and free all internal memory

  **Call shape [`fftfilt_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6853):**

  ```lm2
  audio\dsp\liquid_dsp\fftfilt_cccf_destroy(input__q)
  ```

  **C implementation:** [fftfilt.proto.c:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffftfilt.proto.c&lang=en#line-131)

  Source: [liquid.h:3833](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3833) · [LMX adapter: audio.lm2:6847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6847) · [liquid.h:3873](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3873) · [LMX adapter: audio.lm2:6847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6847)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_22adffb204c33061).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3873 (liquid_dsp: fftfilt_cccf_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3873) · [LMX adapter: audio.lm2:6847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6847)

- [`audio\dsp\fftfilt_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L12202)

  Execute the filter on internal buffer and coefficients given a block of input samples; in-place operation is permitted (_x and _y may point to the same place in memory)

  **Call shape [`fftfilt_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L12202):**

  ```lm2
  audio\dsp\liquid_dsp\fftfilt_cccf_execute(input__q input__x input__y)
  ```

  **C implementation:** [fftfilt.proto.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffftfilt.proto.c&lang=en#line-194)

  Source: [liquid.h:3850](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3850) · [LMX adapter: audio.lm2:12192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12192) · [liquid.h:3873](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3873) · [LMX adapter: audio.lm2:12192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12192)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d748158db96e3c69).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3873 (liquid_dsp: fftfilt_cccf_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3873) · [LMX adapter: audio.lm2:12192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12192)

- [`audio\dsp\fftfilt_cccf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L6875)

  Get length of filter object's internal coefficients

  **Call shape [`fftfilt_cccf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L6875):**

  ```lm2
  audio\dsp\liquid_dsp\fftfilt_cccf_get_length(input__q)
  ```

  <a id="worked-capi_e3b5ffac48ce8642"></a>
  **LMX example · `fftfilt_cccf_get_length`**

  Compare the result of `fftfilt_cccf_get_length` with a threshold of 16, including the boundary.

  ```lm2
  measured :uint audio\dsp\liquid_dsp\fftfilt_cccf_get_length(_q)
  atLeast16 :int (measured >= 16)
  ```

  The test is false for 15 and true for 16. The measured value remains available.

  **C implementation:** [fftfilt.proto.c:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffftfilt.proto.c&lang=en#line-257)

  Source: [liquid.h:3860](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3860) · [LMX adapter: audio.lm2:6869](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6869) · [liquid.h:3873](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3873) · [LMX adapter: audio.lm2:6869](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6869)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e3b5ffac48ce8642).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3873 (liquid_dsp: fftfilt_cccf_get_length)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3873) · [LMX adapter: audio.lm2:6869](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6869)

- [`audio\dsp\fftfilt_cccf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L12187)

  Get output scaling for filter

  **Call shape [`fftfilt_cccf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L12187):**

  ```lm2
  audio\dsp\liquid_dsp\fftfilt_cccf_get_scale(input__q input__scale)
  ```

  **C implementation:** [fftfilt.proto.c:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffftfilt.proto.c&lang=en#line-182)

  Source: [liquid.h:3846](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3846) · [LMX adapter: audio.lm2:12179](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12179) · [liquid.h:3873](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3873) · [LMX adapter: audio.lm2:12179](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12179)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_02c6d247dd9c2064).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3873 (liquid_dsp: fftfilt_cccf_get_scale)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3873) · [LMX adapter: audio.lm2:12179](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12179)

- [`audio\dsp\fftfilt_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L6859)

  Print filter object information to stdout

  **Call shape [`fftfilt_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L6859):**

  ```lm2
  audio\dsp\liquid_dsp\fftfilt_cccf_print(input__q)
  ```

  **C implementation:** [fftfilt.proto.c:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffftfilt.proto.c&lang=en#line-161)

  Source: [liquid.h:3839](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3839) · [LMX adapter: audio.lm2:6847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6847) · [liquid.h:3873](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3873) · [LMX adapter: audio.lm2:6847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6847)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_bb0c7d6ffa5bad38).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3873 (liquid_dsp: fftfilt_cccf_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3873) · [LMX adapter: audio.lm2:6847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6847)

- [`audio\dsp\fftfilt_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L6865)

  Reset filter object's internal buffer

  **Call shape [`fftfilt_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L6865):**

  ```lm2
  audio\dsp\liquid_dsp\fftfilt_cccf_reset(input__q)
  ```

  **C implementation:** [fftfilt.proto.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffftfilt.proto.c&lang=en#line-150)

  Source: [liquid.h:3836](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3836) · [LMX adapter: audio.lm2:6847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6847) · [liquid.h:3873](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3873) · [LMX adapter: audio.lm2:6847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6847)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f22d6884c775a3f3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3873 (liquid_dsp: fftfilt_cccf_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3873) · [LMX adapter: audio.lm2:6847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6847)

- [`audio\dsp\fftfilt_cccf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L12174)

  Set output scaling for filter

  **Call shape [`fftfilt_cccf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L12174):**

  ```lm2
  audio\dsp\liquid_dsp\fftfilt_cccf_set_scale(input__q input__scale)
  ```

  **C implementation:** [fftfilt.proto.c:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffftfilt.proto.c&lang=en#line-173)

  Source: [liquid.h:3842](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3842) · [LMX adapter: audio.lm2:12166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12166) · [liquid.h:3873](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3873) · [LMX adapter: audio.lm2:12166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12166)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f4edc6f91eeb8cc7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3873 (liquid_dsp: fftfilt_cccf_set_scale)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3873) · [LMX adapter: audio.lm2:12166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12166)

- [`audio\dsp\fftfilt_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L6886)

  Copy object including all internal objects and state

  **Call shape [`fftfilt_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L6886):**

  ```lm2
  audio\dsp\liquid_dsp\fftfilt_crcf_copy(input__q)
  ```

  **C implementation:** [fftfilt.proto.c:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffftfilt.proto.c&lang=en#line-101)

  Source: [liquid.h:3830](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3830) · [LMX adapter: audio.lm2:6880](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6880) · [liquid.h:3868](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3868) · [LMX adapter: audio.lm2:6880](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6880)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_191644aafb0dd948).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3868 (liquid_dsp: fftfilt_crcf_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3868) · [LMX adapter: audio.lm2:6880](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6880)

- [`audio\dsp\fftfilt_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L19796)

  Create FFT-based FIR filter using external coefficients

  **Call shape [`fftfilt_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L19796):**

  ```lm2
  audio\dsp\liquid_dsp\fftfilt_crcf_create(input__h input__h_len input__n)
  ```

  **C implementation:** [fftfilt.proto.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffftfilt.proto.c&lang=en#line-53)

  Source: [liquid.h:3822](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3822) · [LMX adapter: audio.lm2:19787](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19787) · [liquid.h:3868](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3868) · [LMX adapter: audio.lm2:19787](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19787)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_38c0ac07bf77ac4c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3868 (liquid_dsp: fftfilt_crcf_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3868) · [LMX adapter: audio.lm2:19787](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19787)

- [`audio\dsp\fftfilt_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6896)

  Destroy filter object and free all internal memory

  **Call shape [`fftfilt_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6896):**

  ```lm2
  audio\dsp\liquid_dsp\fftfilt_crcf_destroy(input__q)
  ```

  **C implementation:** [fftfilt.proto.c:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffftfilt.proto.c&lang=en#line-131)

  Source: [liquid.h:3833](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3833) · [LMX adapter: audio.lm2:6890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6890) · [liquid.h:3868](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3868) · [LMX adapter: audio.lm2:6890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6890)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5c6f76b87cf4c0f5).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3868 (liquid_dsp: fftfilt_crcf_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3868) · [LMX adapter: audio.lm2:6890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6890)

- [`audio\dsp\fftfilt_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L12243)

  Execute the filter on internal buffer and coefficients given a block of input samples; in-place operation is permitted (_x and _y may point to the same place in memory)

  **Call shape [`fftfilt_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L12243):**

  ```lm2
  audio\dsp\liquid_dsp\fftfilt_crcf_execute(input__q input__x input__y)
  ```

  **C implementation:** [fftfilt.proto.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffftfilt.proto.c&lang=en#line-194)

  Source: [liquid.h:3850](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3850) · [LMX adapter: audio.lm2:12233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12233) · [liquid.h:3868](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3868) · [LMX adapter: audio.lm2:12233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12233)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_29e05594493185c1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3868 (liquid_dsp: fftfilt_crcf_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3868) · [LMX adapter: audio.lm2:12233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12233)

- [`audio\dsp\fftfilt_crcf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L6918)

  Get length of filter object's internal coefficients

  **Call shape [`fftfilt_crcf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L6918):**

  ```lm2
  audio\dsp\liquid_dsp\fftfilt_crcf_get_length(input__q)
  ```

  **C implementation:** [fftfilt.proto.c:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffftfilt.proto.c&lang=en#line-257)

  Source: [liquid.h:3860](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3860) · [LMX adapter: audio.lm2:6912](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6912) · [liquid.h:3868](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3868) · [LMX adapter: audio.lm2:6912](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6912)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_8cf413be09735cc9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3868 (liquid_dsp: fftfilt_crcf_get_length)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3868) · [LMX adapter: audio.lm2:6912](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6912)

- [`audio\dsp\fftfilt_crcf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L12228)

  Get output scaling for filter

  **Call shape [`fftfilt_crcf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L12228):**

  ```lm2
  audio\dsp\liquid_dsp\fftfilt_crcf_get_scale(input__q input__scale)
  ```

  **C implementation:** [fftfilt.proto.c:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffftfilt.proto.c&lang=en#line-182)

  Source: [liquid.h:3846](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3846) · [LMX adapter: audio.lm2:12220](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12220) · [liquid.h:3868](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3868) · [LMX adapter: audio.lm2:12220](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12220)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e480641e0979e526).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3868 (liquid_dsp: fftfilt_crcf_get_scale)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3868) · [LMX adapter: audio.lm2:12220](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12220)

- [`audio\dsp\fftfilt_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L6902)

  Print filter object information to stdout

  **Call shape [`fftfilt_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L6902):**

  ```lm2
  audio\dsp\liquid_dsp\fftfilt_crcf_print(input__q)
  ```

  **C implementation:** [fftfilt.proto.c:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffftfilt.proto.c&lang=en#line-161)

  Source: [liquid.h:3839](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3839) · [LMX adapter: audio.lm2:6890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6890) · [liquid.h:3868](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3868) · [LMX adapter: audio.lm2:6890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6890)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e05f5eaf7360bc8b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3868 (liquid_dsp: fftfilt_crcf_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3868) · [LMX adapter: audio.lm2:6890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6890)

- [`audio\dsp\fftfilt_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L6908)

  Reset filter object's internal buffer

  **Call shape [`fftfilt_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L6908):**

  ```lm2
  audio\dsp\liquid_dsp\fftfilt_crcf_reset(input__q)
  ```

  **C implementation:** [fftfilt.proto.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffftfilt.proto.c&lang=en#line-150)

  Source: [liquid.h:3836](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3836) · [LMX adapter: audio.lm2:6890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6890) · [liquid.h:3868](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3868) · [LMX adapter: audio.lm2:6890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6890)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_52218d85651defdb).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3868 (liquid_dsp: fftfilt_crcf_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3868) · [LMX adapter: audio.lm2:6890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6890)

- [`audio\dsp\fftfilt_crcf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L12215)

  Set output scaling for filter

  **Call shape [`fftfilt_crcf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L12215):**

  ```lm2
  audio\dsp\liquid_dsp\fftfilt_crcf_set_scale(input__q input__scale)
  ```

  **C implementation:** [fftfilt.proto.c:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffftfilt.proto.c&lang=en#line-173)

  Source: [liquid.h:3842](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3842) · [LMX adapter: audio.lm2:12207](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12207) · [liquid.h:3868](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3868) · [LMX adapter: audio.lm2:12207](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12207)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5b20502e0dca4f85).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3868 (liquid_dsp: fftfilt_crcf_set_scale)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3868) · [LMX adapter: audio.lm2:12207](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12207)

- [`audio\dsp\fftfilt_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L6929)

  Copy object including all internal objects and state

  **Call shape [`fftfilt_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L6929):**

  ```lm2
  audio\dsp\liquid_dsp\fftfilt_rrrf_copy(input__q)
  ```

  **C implementation:** [fftfilt.proto.c:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffftfilt.proto.c&lang=en#line-101)

  Source: [liquid.h:3830](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3830) · [LMX adapter: audio.lm2:6923](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6923) · [liquid.h:3863](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3863) · [LMX adapter: audio.lm2:6923](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6923)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_7f6b286de282662a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3863 (liquid_dsp: fftfilt_rrrf_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3863) · [LMX adapter: audio.lm2:6923](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6923)

- [`audio\dsp\fftfilt_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L19809)

  Create FFT-based FIR filter using external coefficients

  **Call shape [`fftfilt_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L19809):**

  ```lm2
  audio\dsp\liquid_dsp\fftfilt_rrrf_create(input__h input__h_len input__n)
  ```

  **C implementation:** [fftfilt.proto.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffftfilt.proto.c&lang=en#line-53)

  Source: [liquid.h:3822](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3822) · [LMX adapter: audio.lm2:19800](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19800) · [liquid.h:3863](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3863) · [LMX adapter: audio.lm2:19800](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19800)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b1a715e55c4b3205).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3863 (liquid_dsp: fftfilt_rrrf_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3863) · [LMX adapter: audio.lm2:19800](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19800)

- [`audio\dsp\fftfilt_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6939)

  Destroy filter object and free all internal memory

  **Call shape [`fftfilt_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6939):**

  ```lm2
  audio\dsp\liquid_dsp\fftfilt_rrrf_destroy(input__q)
  ```

  **C implementation:** [fftfilt.proto.c:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffftfilt.proto.c&lang=en#line-131)

  Source: [liquid.h:3833](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3833) · [LMX adapter: audio.lm2:6933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6933) · [liquid.h:3863](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3863) · [LMX adapter: audio.lm2:6933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6933)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9ff0d2e679deab40).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3863 (liquid_dsp: fftfilt_rrrf_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3863) · [LMX adapter: audio.lm2:6933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6933)

- [`audio\dsp\fftfilt_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L12284)

  Execute the filter on internal buffer and coefficients given a block of input samples; in-place operation is permitted (_x and _y may point to the same place in memory)

  **Call shape [`fftfilt_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L12284):**

  ```lm2
  audio\dsp\liquid_dsp\fftfilt_rrrf_execute(input__q input__x input__y)
  ```

  **C implementation:** [fftfilt.proto.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffftfilt.proto.c&lang=en#line-194)

  Source: [liquid.h:3850](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3850) · [LMX adapter: audio.lm2:12274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12274) · [liquid.h:3863](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3863) · [LMX adapter: audio.lm2:12274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12274)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d7c095d63f01d121).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3863 (liquid_dsp: fftfilt_rrrf_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3863) · [LMX adapter: audio.lm2:12274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12274)

- [`audio\dsp\fftfilt_rrrf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L6961)

  Get length of filter object's internal coefficients

  **Call shape [`fftfilt_rrrf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L6961):**

  ```lm2
  audio\dsp\liquid_dsp\fftfilt_rrrf_get_length(input__q)
  ```

  **C implementation:** [fftfilt.proto.c:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffftfilt.proto.c&lang=en#line-257)

  Source: [liquid.h:3860](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3860) · [LMX adapter: audio.lm2:6955](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6955) · [liquid.h:3863](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3863) · [LMX adapter: audio.lm2:6955](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6955)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_46dfce3a324c4bdc).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3863 (liquid_dsp: fftfilt_rrrf_get_length)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3863) · [LMX adapter: audio.lm2:6955](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6955)

- [`audio\dsp\fftfilt_rrrf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L12269)

  Get output scaling for filter

  **Call shape [`fftfilt_rrrf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L12269):**

  ```lm2
  audio\dsp\liquid_dsp\fftfilt_rrrf_get_scale(input__q input__scale)
  ```

  **C implementation:** [fftfilt.proto.c:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffftfilt.proto.c&lang=en#line-182)

  Source: [liquid.h:3846](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3846) · [LMX adapter: audio.lm2:12261](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12261) · [liquid.h:3863](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3863) · [LMX adapter: audio.lm2:12261](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12261)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d78d57271357559d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3863 (liquid_dsp: fftfilt_rrrf_get_scale)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3863) · [LMX adapter: audio.lm2:12261](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12261)

- [`audio\dsp\fftfilt_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L6945)

  Print filter object information to stdout

  **Call shape [`fftfilt_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L6945):**

  ```lm2
  audio\dsp\liquid_dsp\fftfilt_rrrf_print(input__q)
  ```

  **C implementation:** [fftfilt.proto.c:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffftfilt.proto.c&lang=en#line-161)

  Source: [liquid.h:3839](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3839) · [LMX adapter: audio.lm2:6933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6933) · [liquid.h:3863](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3863) · [LMX adapter: audio.lm2:6933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6933)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_87d0d504389c96c5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3863 (liquid_dsp: fftfilt_rrrf_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3863) · [LMX adapter: audio.lm2:6933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6933)

- [`audio\dsp\fftfilt_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L6951)

  Reset filter object's internal buffer

  **Call shape [`fftfilt_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L6951):**

  ```lm2
  audio\dsp\liquid_dsp\fftfilt_rrrf_reset(input__q)
  ```

  **C implementation:** [fftfilt.proto.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffftfilt.proto.c&lang=en#line-150)

  Source: [liquid.h:3836](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3836) · [LMX adapter: audio.lm2:6933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6933) · [liquid.h:3863](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3863) · [LMX adapter: audio.lm2:6933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6933)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_cc2ca9a46b1c7709).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3863 (liquid_dsp: fftfilt_rrrf_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3863) · [LMX adapter: audio.lm2:6933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6933)

- [`audio\dsp\fftfilt_rrrf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L12256)

  Set output scaling for filter

  **Call shape [`fftfilt_rrrf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L12256):**

  ```lm2
  audio\dsp\liquid_dsp\fftfilt_rrrf_set_scale(input__q input__scale)
  ```

  **C implementation:** [fftfilt.proto.c:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffftfilt.proto.c&lang=en#line-173)

  Source: [liquid.h:3842](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3842) · [LMX adapter: audio.lm2:12248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12248) · [liquid.h:3863](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3863) · [LMX adapter: audio.lm2:12248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12248)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c19a843cd2173d8f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3863 (liquid_dsp: fftfilt_rrrf_set_scale)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3863) · [LMX adapter: audio.lm2:12248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12248)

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

- [`audio\dsp\spgramcf_clear`](../../docs/core_catalog/bindings/audio.lm2#L29402)

  Clears the internal state of the object, but not the internal buffer

  **Call shape [`spgramcf_clear`](../../docs/core_catalog/bindings/audio.lm2#L29402):**

  ```lm2
  audio\dsp\liquid_dsp\spgramcf_clear(input__q)
  ```

  **C implementation:** [spgram.proto.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=en#line-230)

  Source: [liquid.h:2215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2215) · [LMX adapter: audio.lm2:29395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29395) · [liquid.h:2333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2333) · [LMX adapter: audio.lm2:29395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29395)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_01d57ca092fc6f0e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:2333 (liquid_dsp: spgramcf_clear)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2333) · [LMX adapter: audio.lm2:29395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29395)

- [`audio\dsp\spgramcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L29380)

  Copy object including all internal objects and state

  **Call shape [`spgramcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L29380):**

  ```lm2
  audio\dsp\liquid_dsp\spgramcf_copy(input__q)
  ```

  **C implementation:** [spgram.proto.c:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=en#line-172)

  Source: [liquid.h:2209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2209) · [LMX adapter: audio.lm2:29373](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29373) · [liquid.h:2333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2333) · [LMX adapter: audio.lm2:29373](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29373)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c3db74b34e02afc3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:2333 (liquid_dsp: spgramcf_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2333) · [LMX adapter: audio.lm2:29373](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29373)

- [`audio\dsp\spgramcf_create`](../../docs/core_catalog/bindings/audio.lm2#L24857)

  Create spgram object, fully defined

  **Call shape [`spgramcf_create`](../../docs/core_catalog/bindings/audio.lm2#L24857):**

  ```lm2
  audio\dsp\liquid_dsp\spgramcf_create(input__nfft input__wtype input__window_len input__delay)
  ```

  **C implementation:** [spgram.proto.c:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=en#line-80)

  Source: [liquid.h:2193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2193) · [LMX adapter: audio.lm2:24846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24846) · [liquid.h:2333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2333) · [LMX adapter: audio.lm2:24846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24846)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_dea34966cf4c1cf8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:2333 (liquid_dsp: spgramcf_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2333) · [LMX adapter: audio.lm2:24846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24846)

- [`audio\dsp\spgramcf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L31048)

  Create default spgram object of a particular transform size using the Kaiser-Bessel window (LIQUID_WINDOW_KAISER), a window length equal to _nfft/2, and a delay of _nfft/4

  **Call shape [`spgramcf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L31048):**

  ```lm2
  audio\dsp\liquid_dsp\spgramcf_create_default(input__nfft)
  ```

  **C implementation:** [spgram.proto.c:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=en#line-162)

  Source: [liquid.h:2203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2203) · [LMX adapter: audio.lm2:31041](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31041) · [liquid.h:2333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2333) · [LMX adapter: audio.lm2:31041](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31041)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ce1b2f962390313e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:2333 (liquid_dsp: spgramcf_create_default)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2333) · [LMX adapter: audio.lm2:31041](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31041)

- [`audio\dsp\spgramcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L29409)

  Destroy spgram object, freeing all internally-allocated memory

  **Call shape [`spgramcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L29409):**

  ```lm2
  audio\dsp\liquid_dsp\spgramcf_destroy(input__q)
  ```

  **C implementation:** [spgram.proto.c:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=en#line-210)

  Source: [liquid.h:2212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2212) · [LMX adapter: audio.lm2:29395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29395) · [liquid.h:2333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2333) · [LMX adapter: audio.lm2:29395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29395)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_8532e3db225085b8).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:2333 (liquid_dsp: spgramcf_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2333) · [LMX adapter: audio.lm2:29395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29395)

- [`audio\dsp\spgramcf_estimate_psd`](../../docs/core_catalog/bindings/audio.lm2#L25487)

  Estimate spectrum on input signal (create temporary object for convenience

  **Call shape [`spgramcf_estimate_psd`](../../docs/core_catalog/bindings/audio.lm2#L25487):**

  ```lm2
  audio\dsp\liquid_dsp\spgramcf_estimate_psd(input__nfft input__x input__n input__psd)
  ```

  **C implementation:** [spgram.proto.c:545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=en#line-545)

  Source: [liquid.h:2322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2322) · [LMX adapter: audio.lm2:25475](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25475) · [liquid.h:2333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2333) · [LMX adapter: audio.lm2:25475](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25475)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d980392f7cd8ddf1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:2333 (liquid_dsp: spgramcf_estimate_psd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2333) · [LMX adapter: audio.lm2:25475](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25475)

- [`audio\dsp\spgramcf_export_gnuplot`](../../docs/core_catalog/bindings/audio.lm2#L23344)

  Export stand-alone gnuplot file for plotting output spectrum, returning 0 on success, anything other than 0 for failure

  **Call shape [`spgramcf_export_gnuplot`](../../docs/core_catalog/bindings/audio.lm2#L23344):**

  ```lm2
  audio\dsp\liquid_dsp\spgramcf_export_gnuplot(input__q input__filename)
  ```

  **C implementation:** [spgram.proto.c:486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=en#line-486)

  Source: [liquid.h:2315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2315) · [LMX adapter: audio.lm2:23335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23335) · [liquid.h:2333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2333) · [LMX adapter: audio.lm2:23335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23335)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_72dc37234e9c51ce).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:2333 (liquid_dsp: spgramcf_export_gnuplot)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2333) · [LMX adapter: audio.lm2:23335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23335)

- [`audio\dsp\spgramcf_get_alpha`](../../docs/core_catalog/bindings/audio.lm2#L29391)

  Get the filter bandwidth for accumulating independent transform squared magnitude outputs.

  **Call shape [`spgramcf_get_alpha`](../../docs/core_catalog/bindings/audio.lm2#L29391):**

  ```lm2
  audio\dsp\liquid_dsp\spgramcf_get_alpha(input__q)
  ```

  **C implementation:** [spgram.proto.c:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=en#line-363)

  Source: [liquid.h:2243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2243) · [LMX adapter: audio.lm2:29384](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29384) · [liquid.h:2333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2333) · [LMX adapter: audio.lm2:29384](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29384)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_71e4e72d4346e5a4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:2333 (liquid_dsp: spgramcf_get_alpha)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2333) · [LMX adapter: audio.lm2:29384](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29384)

- [`audio\dsp\spgramcf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L29442)

  Get delay between transforms

  **Call shape [`spgramcf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L29442):**

  ```lm2
  audio\dsp\liquid_dsp\spgramcf_get_delay(input__q)
  ```

  **C implementation:** [spgram.proto.c:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=en#line-327)

  Source: [liquid.h:2267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2267) · [LMX adapter: audio.lm2:29435](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29435) · [liquid.h:2333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2333) · [LMX adapter: audio.lm2:29435](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29435)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_105a9e4bfe694543).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:2333 (liquid_dsp: spgramcf_get_delay)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2333) · [LMX adapter: audio.lm2:29435](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29435)

- [`audio\dsp\spgramcf_get_nfft`](../../docs/core_catalog/bindings/audio.lm2#L29449)

  Get transform (FFT) size

  **Call shape [`spgramcf_get_nfft`](../../docs/core_catalog/bindings/audio.lm2#L29449):**

  ```lm2
  audio\dsp\liquid_dsp\spgramcf_get_nfft(input__q)
  ```

  **C implementation:** [spgram.proto.c:315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=en#line-315)

  Source: [liquid.h:2261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2261) · [LMX adapter: audio.lm2:29435](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29435) · [liquid.h:2333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2333) · [LMX adapter: audio.lm2:29435](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29435)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ac8b3f0fbd33c658).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:2333 (liquid_dsp: spgramcf_get_nfft)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2333) · [LMX adapter: audio.lm2:29435](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29435)

- [`audio\dsp\spgramcf_get_num_samples`](../../docs/core_catalog/bindings/audio.lm2#L29467)

  Get number of samples processed since reset

  **Call shape [`spgramcf_get_num_samples`](../../docs/core_catalog/bindings/audio.lm2#L29467):**

  ```lm2
  audio\dsp\liquid_dsp\spgramcf_get_num_samples(input__q)
  ```

  **C implementation:** [spgram.proto.c:339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=en#line-339)

  Source: [liquid.h:2273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2273) · [LMX adapter: audio.lm2:29460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29460) · [liquid.h:2333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2333) · [LMX adapter: audio.lm2:29460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29460)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c3ca41acb082e711).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:2333 (liquid_dsp: spgramcf_get_num_samples)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2333) · [LMX adapter: audio.lm2:29460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29460)

- [`audio\dsp\spgramcf_get_num_samples_total`](../../docs/core_catalog/bindings/audio.lm2#L29474)

  Get number of samples processed since object was created

  **Call shape [`spgramcf_get_num_samples_total`](../../docs/core_catalog/bindings/audio.lm2#L29474):**

  ```lm2
  audio\dsp\liquid_dsp\spgramcf_get_num_samples_total(input__q)
  ```

  **C implementation:** [spgram.proto.c:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=en#line-345)

  Source: [liquid.h:2276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2276) · [LMX adapter: audio.lm2:29460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29460) · [liquid.h:2333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2333) · [LMX adapter: audio.lm2:29460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29460)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d2bfac8ac4004515).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:2333 (liquid_dsp: spgramcf_get_num_samples_total)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2333) · [LMX adapter: audio.lm2:29460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29460)

- [`audio\dsp\spgramcf_get_num_transforms`](../../docs/core_catalog/bindings/audio.lm2#L29481)

  Get number of transforms processed since reset

  **Call shape [`spgramcf_get_num_transforms`](../../docs/core_catalog/bindings/audio.lm2#L29481):**

  ```lm2
  audio\dsp\liquid_dsp\spgramcf_get_num_transforms(input__q)
  ```

  **C implementation:** [spgram.proto.c:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=en#line-351)

  Source: [liquid.h:2279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2279) · [LMX adapter: audio.lm2:29460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29460) · [liquid.h:2333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2333) · [LMX adapter: audio.lm2:29460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29460)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_738742fffe75dc10).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:2333 (liquid_dsp: spgramcf_get_num_transforms)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2333) · [LMX adapter: audio.lm2:29460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29460)

- [`audio\dsp\spgramcf_get_num_transforms_total`](../../docs/core_catalog/bindings/audio.lm2#L29488)

  Get number of transforms processed since object was created

  **Call shape [`spgramcf_get_num_transforms_total`](../../docs/core_catalog/bindings/audio.lm2#L29488):**

  ```lm2
  audio\dsp\liquid_dsp\spgramcf_get_num_transforms_total(input__q)
  ```

  **C implementation:** [spgram.proto.c:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=en#line-357)

  Source: [liquid.h:2282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2282) · [LMX adapter: audio.lm2:29460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29460) · [liquid.h:2333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2333) · [LMX adapter: audio.lm2:29460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29460)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_06d58b8ae5e4f00c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:2333 (liquid_dsp: spgramcf_get_num_transforms_total)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2333) · [LMX adapter: audio.lm2:29460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29460)

- [`audio\dsp\spgramcf_get_psd`](../../docs/core_catalog/bindings/audio.lm2#L23412)

  Compute spectral periodogram output (fft-shifted values in dB) from current buffer contents

  **Call shape [`spgramcf_get_psd`](../../docs/core_catalog/bindings/audio.lm2#L23412):**

  ```lm2
  audio\dsp\liquid_dsp\spgramcf_get_psd(input__q input__psd)
  ```

  **C implementation:** [spgram.proto.c:468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=en#line-468)

  Source: [liquid.h:2308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2308) · [LMX adapter: audio.lm2:23404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23404) · [liquid.h:2333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2333) · [LMX adapter: audio.lm2:23404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23404)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ebf4d6bb821cb066).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:2333 (liquid_dsp: spgramcf_get_psd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2333) · [LMX adapter: audio.lm2:23404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23404)

- [`audio\dsp\spgramcf_get_psd_mag`](../../docs/core_catalog/bindings/audio.lm2#L23419)

  Compute spectral periodogram output (fft-shifted values, linear) from current buffer contents

  **Call shape [`spgramcf_get_psd_mag`](../../docs/core_catalog/bindings/audio.lm2#L23419):**

  ```lm2
  audio\dsp\liquid_dsp\spgramcf_get_psd_mag(input__q input__psd)
  ```

  **C implementation:** [spgram.proto.c:448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=en#line-448)

  Source: [liquid.h:2301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2301) · [LMX adapter: audio.lm2:23404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23404) · [liquid.h:2333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2333) · [LMX adapter: audio.lm2:23404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23404)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_21e764c6d4d6474c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:2333 (liquid_dsp: spgramcf_get_psd_mag)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2333) · [LMX adapter: audio.lm2:23404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23404)

- [`audio\dsp\spgramcf_get_window_len`](../../docs/core_catalog/bindings/audio.lm2#L29456)

  Get length of input tapering window

  **Call shape [`spgramcf_get_window_len`](../../docs/core_catalog/bindings/audio.lm2#L29456):**

  ```lm2
  audio\dsp\liquid_dsp\spgramcf_get_window_len(input__q)
  ```

  **C implementation:** [spgram.proto.c:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=en#line-321)

  Source: [liquid.h:2264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2264) · [LMX adapter: audio.lm2:29435](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29435) · [liquid.h:2333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2333) · [LMX adapter: audio.lm2:29435](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29435)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c61636140911f9d2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Window function](https://en.wikipedia.org/wiki/Window_function) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:2333 (liquid_dsp: spgramcf_get_window_len)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2333) · [LMX adapter: audio.lm2:29435](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29435)

- [`audio\dsp\spgramcf_get_wtype`](../../docs/core_catalog/bindings/audio.lm2#L29416)

  Get window type used for spectral estimation

  **Call shape [`spgramcf_get_wtype`](../../docs/core_catalog/bindings/audio.lm2#L29416):**

  ```lm2
  audio\dsp\liquid_dsp\spgramcf_get_wtype(input__q)
  ```

  **C implementation:** [spgram.proto.c:333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=en#line-333)

  Source: [liquid.h:2270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2270) · [LMX adapter: audio.lm2:29395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29395) · [liquid.h:2333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2333) · [LMX adapter: audio.lm2:29395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29395)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5d232447288faaee).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:2333 (liquid_dsp: spgramcf_get_wtype)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2333) · [LMX adapter: audio.lm2:29395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29395)

- [`audio\dsp\spgramcf_print`](../../docs/core_catalog/bindings/audio.lm2#L29423)

  Print internal state of the object to stdout

  **Call shape [`spgramcf_print`](../../docs/core_catalog/bindings/audio.lm2#L29423):**

  ```lm2
  audio\dsp\liquid_dsp\spgramcf_print(input__q)
  ```

  **C implementation:** [spgram.proto.c:264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=en#line-264)

  Source: [liquid.h:2222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2222) · [LMX adapter: audio.lm2:29395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29395) · [liquid.h:2333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2333) · [LMX adapter: audio.lm2:29395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29395)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_8e77db3457087312).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:2333 (liquid_dsp: spgramcf_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2333) · [LMX adapter: audio.lm2:29395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29395)

- [`audio\dsp\spgramcf_push`](../../docs/core_catalog/bindings/audio.lm2#L23399)

  Push a single sample into the object, executing internal transform as necessary.

  **Call shape [`spgramcf_push`](../../docs/core_catalog/bindings/audio.lm2#L23399):**

  ```lm2
  audio\dsp\liquid_dsp\spgramcf_push(input__q input__x)
  ```

  **C implementation:** [spgram.proto.c:371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=en#line-371)

  Source: [liquid.h:2285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2285) · [LMX adapter: audio.lm2:23391](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23391) · [liquid.h:2333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2333) · [LMX adapter: audio.lm2:23391](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23391)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_70773bad459c7c97).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:2333 (liquid_dsp: spgramcf_push)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2333) · [LMX adapter: audio.lm2:23391](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23391)

- [`audio\dsp\spgramcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L29431)

  Reset the object to its original state completely. This effectively executes the clear() method and then resets the internal buffer

  **Call shape [`spgramcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L29431):**

  ```lm2
  audio\dsp\liquid_dsp\spgramcf_reset(input__q)
  ```

  **C implementation:** [spgram.proto.c:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=en#line-249)

  Source: [liquid.h:2218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2218) · [LMX adapter: audio.lm2:29395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29395) · [liquid.h:2333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2333) · [LMX adapter: audio.lm2:29395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29395)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d3c15f587737a1bb).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:2333 (liquid_dsp: spgramcf_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2333) · [LMX adapter: audio.lm2:29395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29395)

- [`audio\dsp\spgramcf_set_alpha`](../../docs/core_catalog/bindings/audio.lm2#L23360)

  Set the filter bandwidth for accumulating independent transform squared magnitude outputs. This is used to compute a running time-average power spectral density output. The value of _alpha determines how the power spectral estimate is accumulated across transforms and can range from 0 to 1 with a special case of -1 to accumulate infinitely. Setting _alpha to 0 minimizes the bandwidth and the PSD estimate will never update. Setting _alpha to 1 forces the object to always use the most recent spectral estimate. Setting _alpha to -1 is a special case to enable infinite spectral accumulation.

  **Call shape [`spgramcf_set_alpha`](../../docs/core_catalog/bindings/audio.lm2#L23360):**

  ```lm2
  audio\dsp\liquid_dsp\spgramcf_set_alpha(input__q input__alpha)
  ```

  **C implementation:** [spgram.proto.c:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=en#line-272)

  Source: [liquid.h:2225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2225) · [LMX adapter: audio.lm2:23349](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23349) · [liquid.h:2333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2333) · [LMX adapter: audio.lm2:23349](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23349)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c3a778247cd285bf).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:2333 (liquid_dsp: spgramcf_set_alpha)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2333) · [LMX adapter: audio.lm2:23349](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23349)

- [`audio\dsp\spgramcf_set_freq`](../../docs/core_catalog/bindings/audio.lm2#L23373)

  Set the center frequency of the received signal. This is for display purposes only when generating the output image.

  **Call shape [`spgramcf_set_freq`](../../docs/core_catalog/bindings/audio.lm2#L23373):**

  ```lm2
  audio\dsp\liquid_dsp\spgramcf_set_freq(input__q input__freq)
  ```

  **C implementation:** [spgram.proto.c:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=en#line-295)

  Source: [liquid.h:2247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2247) · [LMX adapter: audio.lm2:23364](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23364) · [liquid.h:2333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2333) · [LMX adapter: audio.lm2:23364](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23364)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c365f3b5274c71ef).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:2333 (liquid_dsp: spgramcf_set_freq)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2333) · [LMX adapter: audio.lm2:23364](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23364)

- [`audio\dsp\spgramcf_set_rate`](../../docs/core_catalog/bindings/audio.lm2#L23386)

  Set the sample rate (frequency) of the received signal. This is for display purposes only when generating the output image.

  **Call shape [`spgramcf_set_rate`](../../docs/core_catalog/bindings/audio.lm2#L23386):**

  ```lm2
  audio\dsp\liquid_dsp\spgramcf_set_rate(input__q input__rate)
  ```

  **C implementation:** [spgram.proto.c:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=en#line-303)

  Source: [liquid.h:2254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2254) · [LMX adapter: audio.lm2:23377](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23377) · [liquid.h:2333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2333) · [LMX adapter: audio.lm2:23377](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23377)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_eefc709c9c0c327a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:2333 (liquid_dsp: spgramcf_set_rate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2333) · [LMX adapter: audio.lm2:23377](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23377)

- [`audio\dsp\spgramcf_write`](../../docs/core_catalog/bindings/audio.lm2#L23434)

  Write a block of samples to the object, executing internal transform as necessary.

  **Call shape [`spgramcf_write`](../../docs/core_catalog/bindings/audio.lm2#L23434):**

  ```lm2
  audio\dsp\liquid_dsp\spgramcf_write(input__q input__x input__n)
  ```

  **C implementation:** [spgram.proto.c:396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=en#line-396)

  Source: [liquid.h:2292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2292) · [LMX adapter: audio.lm2:23424](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23424) · [liquid.h:2333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2333) · [LMX adapter: audio.lm2:23424](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23424)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_66e9ab499b3a4d64).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:2333 (liquid_dsp: spgramcf_write)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2333) · [LMX adapter: audio.lm2:23424](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23424)

- [`audio\dsp\spgramf_clear`](../../docs/core_catalog/bindings/audio.lm2#L29522)

  Clears the internal state of the object, but not the internal buffer

  **Call shape [`spgramf_clear`](../../docs/core_catalog/bindings/audio.lm2#L29522):**

  ```lm2
  audio\dsp\liquid_dsp\spgramf_clear(input__q)
  ```

  **C implementation:** [spgram.proto.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=en#line-230)

  Source: [liquid.h:2215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2215) · [LMX adapter: audio.lm2:29515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29515) · [liquid.h:2338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2338) · [LMX adapter: audio.lm2:29515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29515)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_53d1cdeaef07da21).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:2338 (liquid_dsp: spgramf_clear)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2338) · [LMX adapter: audio.lm2:29515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29515)

- [`audio\dsp\spgramf_copy`](../../docs/core_catalog/bindings/audio.lm2#L29500)

  Copy object including all internal objects and state

  **Call shape [`spgramf_copy`](../../docs/core_catalog/bindings/audio.lm2#L29500):**

  ```lm2
  audio\dsp\liquid_dsp\spgramf_copy(input__q)
  ```

  **C implementation:** [spgram.proto.c:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=en#line-172)

  Source: [liquid.h:2209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2209) · [LMX adapter: audio.lm2:29493](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29493) · [liquid.h:2338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2338) · [LMX adapter: audio.lm2:29493](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29493)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1b1256c0474952b6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:2338 (liquid_dsp: spgramf_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2338) · [LMX adapter: audio.lm2:29493](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29493)

- [`audio\dsp\spgramf_create`](../../docs/core_catalog/bindings/audio.lm2#L24872)

  Create spgram object, fully defined

  **Call shape [`spgramf_create`](../../docs/core_catalog/bindings/audio.lm2#L24872):**

  ```lm2
  audio\dsp\liquid_dsp\spgramf_create(input__nfft input__wtype input__window_len input__delay)
  ```

  **C implementation:** [spgram.proto.c:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=en#line-80)

  Source: [liquid.h:2193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2193) · [LMX adapter: audio.lm2:24861](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24861) · [liquid.h:2338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2338) · [LMX adapter: audio.lm2:24861](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24861)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6acc08ab12bbddf9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:2338 (liquid_dsp: spgramf_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2338) · [LMX adapter: audio.lm2:24861](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24861)

- [`audio\dsp\spgramf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L31059)

  Create default spgram object of a particular transform size using the Kaiser-Bessel window (LIQUID_WINDOW_KAISER), a window length equal to _nfft/2, and a delay of _nfft/4

  **Call shape [`spgramf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L31059):**

  ```lm2
  audio\dsp\liquid_dsp\spgramf_create_default(input__nfft)
  ```

  **C implementation:** [spgram.proto.c:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=en#line-162)

  Source: [liquid.h:2203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2203) · [LMX adapter: audio.lm2:31052](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31052) · [liquid.h:2338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2338) · [LMX adapter: audio.lm2:31052](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31052)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a684c954ce9e4092).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:2338 (liquid_dsp: spgramf_create_default)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2338) · [LMX adapter: audio.lm2:31052](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31052)

- [`audio\dsp\spgramf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L29529)

  Destroy spgram object, freeing all internally-allocated memory

  **Call shape [`spgramf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L29529):**

  ```lm2
  audio\dsp\liquid_dsp\spgramf_destroy(input__q)
  ```

  **C implementation:** [spgram.proto.c:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=en#line-210)

  Source: [liquid.h:2212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2212) · [LMX adapter: audio.lm2:29515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29515) · [liquid.h:2338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2338) · [LMX adapter: audio.lm2:29515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29515)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_cb214a5523814c2b).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:2338 (liquid_dsp: spgramf_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2338) · [LMX adapter: audio.lm2:29515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29515)

- [`audio\dsp\spgramf_estimate_psd`](../../docs/core_catalog/bindings/audio.lm2#L25237)

  Estimate spectrum on input signal (create temporary object for convenience

  **Call shape [`spgramf_estimate_psd`](../../docs/core_catalog/bindings/audio.lm2#L25237):**

  ```lm2
  audio\dsp\liquid_dsp\spgramf_estimate_psd(input__nfft input__x input__n input__psd)
  ```

  **C implementation:** [spgram.proto.c:545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=en#line-545)

  Source: [liquid.h:2322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2322) · [LMX adapter: audio.lm2:25225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25225) · [liquid.h:2338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2338) · [LMX adapter: audio.lm2:25225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25225)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_91f2271cdd6c93ce).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:2338 (liquid_dsp: spgramf_estimate_psd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2338) · [LMX adapter: audio.lm2:25225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25225)

- [`audio\dsp\spgramf_export_gnuplot`](../../docs/core_catalog/bindings/audio.lm2#L23448)

  Export stand-alone gnuplot file for plotting output spectrum, returning 0 on success, anything other than 0 for failure

  **Call shape [`spgramf_export_gnuplot`](../../docs/core_catalog/bindings/audio.lm2#L23448):**

  ```lm2
  audio\dsp\liquid_dsp\spgramf_export_gnuplot(input__q input__filename)
  ```

  **C implementation:** [spgram.proto.c:486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=en#line-486)

  Source: [liquid.h:2315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2315) · [LMX adapter: audio.lm2:23439](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23439) · [liquid.h:2338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2338) · [LMX adapter: audio.lm2:23439](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23439)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_459277fc7615c63f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:2338 (liquid_dsp: spgramf_export_gnuplot)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2338) · [LMX adapter: audio.lm2:23439](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23439)

- [`audio\dsp\spgramf_get_alpha`](../../docs/core_catalog/bindings/audio.lm2#L29511)

  Get the filter bandwidth for accumulating independent transform squared magnitude outputs.

  **Call shape [`spgramf_get_alpha`](../../docs/core_catalog/bindings/audio.lm2#L29511):**

  ```lm2
  audio\dsp\liquid_dsp\spgramf_get_alpha(input__q)
  ```

  **C implementation:** [spgram.proto.c:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=en#line-363)

  Source: [liquid.h:2243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2243) · [LMX adapter: audio.lm2:29504](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29504) · [liquid.h:2338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2338) · [LMX adapter: audio.lm2:29504](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29504)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9283bb64ec8399eb).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:2338 (liquid_dsp: spgramf_get_alpha)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2338) · [LMX adapter: audio.lm2:29504](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29504)

- [`audio\dsp\spgramf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L29562)

  Get delay between transforms

  **Call shape [`spgramf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L29562):**

  ```lm2
  audio\dsp\liquid_dsp\spgramf_get_delay(input__q)
  ```

  **C implementation:** [spgram.proto.c:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=en#line-327)

  Source: [liquid.h:2267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2267) · [LMX adapter: audio.lm2:29555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29555) · [liquid.h:2338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2338) · [LMX adapter: audio.lm2:29555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29555)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c6d9e893d51a0dd5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:2338 (liquid_dsp: spgramf_get_delay)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2338) · [LMX adapter: audio.lm2:29555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29555)

- [`audio\dsp\spgramf_get_nfft`](../../docs/core_catalog/bindings/audio.lm2#L29569)

  Get transform (FFT) size

  **Call shape [`spgramf_get_nfft`](../../docs/core_catalog/bindings/audio.lm2#L29569):**

  ```lm2
  audio\dsp\liquid_dsp\spgramf_get_nfft(input__q)
  ```

  **C implementation:** [spgram.proto.c:315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=en#line-315)

  Source: [liquid.h:2261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2261) · [LMX adapter: audio.lm2:29555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29555) · [liquid.h:2338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2338) · [LMX adapter: audio.lm2:29555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29555)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5814761dd73f879d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:2338 (liquid_dsp: spgramf_get_nfft)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2338) · [LMX adapter: audio.lm2:29555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29555)

- [`audio\dsp\spgramf_get_num_samples`](../../docs/core_catalog/bindings/audio.lm2#L29587)

  Get number of samples processed since reset

  **Call shape [`spgramf_get_num_samples`](../../docs/core_catalog/bindings/audio.lm2#L29587):**

  ```lm2
  audio\dsp\liquid_dsp\spgramf_get_num_samples(input__q)
  ```

  **C implementation:** [spgram.proto.c:339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=en#line-339)

  Source: [liquid.h:2273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2273) · [LMX adapter: audio.lm2:29580](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29580) · [liquid.h:2338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2338) · [LMX adapter: audio.lm2:29580](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29580)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_294db714bd6a5ab8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:2338 (liquid_dsp: spgramf_get_num_samples)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2338) · [LMX adapter: audio.lm2:29580](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29580)

- [`audio\dsp\spgramf_get_num_samples_total`](../../docs/core_catalog/bindings/audio.lm2#L29594)

  Get number of samples processed since object was created

  **Call shape [`spgramf_get_num_samples_total`](../../docs/core_catalog/bindings/audio.lm2#L29594):**

  ```lm2
  audio\dsp\liquid_dsp\spgramf_get_num_samples_total(input__q)
  ```

  **C implementation:** [spgram.proto.c:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=en#line-345)

  Source: [liquid.h:2276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2276) · [LMX adapter: audio.lm2:29580](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29580) · [liquid.h:2338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2338) · [LMX adapter: audio.lm2:29580](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29580)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3f8918569d6a5d42).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:2338 (liquid_dsp: spgramf_get_num_samples_total)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2338) · [LMX adapter: audio.lm2:29580](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29580)

- [`audio\dsp\spgramf_get_num_transforms`](../../docs/core_catalog/bindings/audio.lm2#L29601)

  Get number of transforms processed since reset

  **Call shape [`spgramf_get_num_transforms`](../../docs/core_catalog/bindings/audio.lm2#L29601):**

  ```lm2
  audio\dsp\liquid_dsp\spgramf_get_num_transforms(input__q)
  ```

  **C implementation:** [spgram.proto.c:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=en#line-351)

  Source: [liquid.h:2279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2279) · [LMX adapter: audio.lm2:29580](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29580) · [liquid.h:2338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2338) · [LMX adapter: audio.lm2:29580](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29580)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_336cdba750ba0491).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:2338 (liquid_dsp: spgramf_get_num_transforms)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2338) · [LMX adapter: audio.lm2:29580](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29580)

- [`audio\dsp\spgramf_get_num_transforms_total`](../../docs/core_catalog/bindings/audio.lm2#L29608)

  Get number of transforms processed since object was created

  **Call shape [`spgramf_get_num_transforms_total`](../../docs/core_catalog/bindings/audio.lm2#L29608):**

  ```lm2
  audio\dsp\liquid_dsp\spgramf_get_num_transforms_total(input__q)
  ```

  **C implementation:** [spgram.proto.c:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=en#line-357)

  Source: [liquid.h:2282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2282) · [LMX adapter: audio.lm2:29580](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29580) · [liquid.h:2338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2338) · [LMX adapter: audio.lm2:29580](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29580)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_bf5488adb2045ef0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:2338 (liquid_dsp: spgramf_get_num_transforms_total)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2338) · [LMX adapter: audio.lm2:29580](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29580)

- [`audio\dsp\spgramf_get_psd`](../../docs/core_catalog/bindings/audio.lm2#L23515)

  Compute spectral periodogram output (fft-shifted values in dB) from current buffer contents

  **Call shape [`spgramf_get_psd`](../../docs/core_catalog/bindings/audio.lm2#L23515):**

  ```lm2
  audio\dsp\liquid_dsp\spgramf_get_psd(input__q input__psd)
  ```

  **C implementation:** [spgram.proto.c:468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=en#line-468)

  Source: [liquid.h:2308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2308) · [LMX adapter: audio.lm2:23507](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23507) · [liquid.h:2338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2338) · [LMX adapter: audio.lm2:23507](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23507)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_da20570aab48b5b7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:2338 (liquid_dsp: spgramf_get_psd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2338) · [LMX adapter: audio.lm2:23507](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23507)

- [`audio\dsp\spgramf_get_psd_mag`](../../docs/core_catalog/bindings/audio.lm2#L23522)

  Compute spectral periodogram output (fft-shifted values, linear) from current buffer contents

  **Call shape [`spgramf_get_psd_mag`](../../docs/core_catalog/bindings/audio.lm2#L23522):**

  ```lm2
  audio\dsp\liquid_dsp\spgramf_get_psd_mag(input__q input__psd)
  ```

  **C implementation:** [spgram.proto.c:448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=en#line-448)

  Source: [liquid.h:2301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2301) · [LMX adapter: audio.lm2:23507](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23507) · [liquid.h:2338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2338) · [LMX adapter: audio.lm2:23507](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23507)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a255ad34aef6236b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:2338 (liquid_dsp: spgramf_get_psd_mag)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2338) · [LMX adapter: audio.lm2:23507](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23507)

- [`audio\dsp\spgramf_get_window_len`](../../docs/core_catalog/bindings/audio.lm2#L29576)

  Get length of input tapering window

  **Call shape [`spgramf_get_window_len`](../../docs/core_catalog/bindings/audio.lm2#L29576):**

  ```lm2
  audio\dsp\liquid_dsp\spgramf_get_window_len(input__q)
  ```

  <a id="worked-capi_38f904b866f1a039"></a>
  **LMX example · `spgramf_get_window_len`**

  Compare the result of `spgramf_get_window_len` with a threshold of 16, including the boundary.

  ```lm2
  measured :uint audio\dsp\liquid_dsp\spgramf_get_window_len(_q)
  atLeast16 :int (measured >= 16)
  ```

  The test is false for 15 and true for 16. The measured value remains available.

  **C implementation:** [spgram.proto.c:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=en#line-321)

  Source: [liquid.h:2264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2264) · [LMX adapter: audio.lm2:29555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29555) · [liquid.h:2338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2338) · [LMX adapter: audio.lm2:29555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29555)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_38f904b866f1a039).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Window function](https://en.wikipedia.org/wiki/Window_function) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:2338 (liquid_dsp: spgramf_get_window_len)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2338) · [LMX adapter: audio.lm2:29555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29555)

- [`audio\dsp\spgramf_get_wtype`](../../docs/core_catalog/bindings/audio.lm2#L29536)

  Get window type used for spectral estimation

  **Call shape [`spgramf_get_wtype`](../../docs/core_catalog/bindings/audio.lm2#L29536):**

  ```lm2
  audio\dsp\liquid_dsp\spgramf_get_wtype(input__q)
  ```

  **C implementation:** [spgram.proto.c:333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=en#line-333)

  Source: [liquid.h:2270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2270) · [LMX adapter: audio.lm2:29515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29515) · [liquid.h:2338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2338) · [LMX adapter: audio.lm2:29515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29515)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a2cc43138e901210).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:2338 (liquid_dsp: spgramf_get_wtype)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2338) · [LMX adapter: audio.lm2:29515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29515)

- [`audio\dsp\spgramf_print`](../../docs/core_catalog/bindings/audio.lm2#L29543)

  Print internal state of the object to stdout

  **Call shape [`spgramf_print`](../../docs/core_catalog/bindings/audio.lm2#L29543):**

  ```lm2
  audio\dsp\liquid_dsp\spgramf_print(input__q)
  ```

  **C implementation:** [spgram.proto.c:264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=en#line-264)

  Source: [liquid.h:2222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2222) · [LMX adapter: audio.lm2:29515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29515) · [liquid.h:2338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2338) · [LMX adapter: audio.lm2:29515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29515)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d811b1361521ba0b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:2338 (liquid_dsp: spgramf_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2338) · [LMX adapter: audio.lm2:29515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29515)

- [`audio\dsp\spgramf_push`](../../docs/core_catalog/bindings/audio.lm2#L23502)

  Push a single sample into the object, executing internal transform as necessary.

  **Call shape [`spgramf_push`](../../docs/core_catalog/bindings/audio.lm2#L23502):**

  ```lm2
  audio\dsp\liquid_dsp\spgramf_push(input__q input__x)
  ```

  **C implementation:** [spgram.proto.c:371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=en#line-371)

  Source: [liquid.h:2285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2285) · [LMX adapter: audio.lm2:23494](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23494) · [liquid.h:2338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2338) · [LMX adapter: audio.lm2:23494](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23494)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_404d8977051f863e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:2338 (liquid_dsp: spgramf_push)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2338) · [LMX adapter: audio.lm2:23494](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23494)

- [`audio\dsp\spgramf_reset`](../../docs/core_catalog/bindings/audio.lm2#L29551)

  Reset the object to its original state completely. This effectively executes the clear() method and then resets the internal buffer

  **Call shape [`spgramf_reset`](../../docs/core_catalog/bindings/audio.lm2#L29551):**

  ```lm2
  audio\dsp\liquid_dsp\spgramf_reset(input__q)
  ```

  **C implementation:** [spgram.proto.c:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=en#line-249)

  Source: [liquid.h:2218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2218) · [LMX adapter: audio.lm2:29515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29515) · [liquid.h:2338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2338) · [LMX adapter: audio.lm2:29515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29515)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f38accd45df14b92).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:2338 (liquid_dsp: spgramf_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2338) · [LMX adapter: audio.lm2:29515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29515)

- [`audio\dsp\spgramf_set_alpha`](../../docs/core_catalog/bindings/audio.lm2#L23464)

  Set the filter bandwidth for accumulating independent transform squared magnitude outputs. This is used to compute a running time-average power spectral density output. The value of _alpha determines how the power spectral estimate is accumulated across transforms and can range from 0 to 1 with a special case of -1 to accumulate infinitely. Setting _alpha to 0 minimizes the bandwidth and the PSD estimate will never update. Setting _alpha to 1 forces the object to always use the most recent spectral estimate. Setting _alpha to -1 is a special case to enable infinite spectral accumulation.

  **Call shape [`spgramf_set_alpha`](../../docs/core_catalog/bindings/audio.lm2#L23464):**

  ```lm2
  audio\dsp\liquid_dsp\spgramf_set_alpha(input__q input__alpha)
  ```

  **C implementation:** [spgram.proto.c:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=en#line-272)

  Source: [liquid.h:2225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2225) · [LMX adapter: audio.lm2:23453](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23453) · [liquid.h:2338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2338) · [LMX adapter: audio.lm2:23453](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23453)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_72c7d99a481faf59).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:2338 (liquid_dsp: spgramf_set_alpha)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2338) · [LMX adapter: audio.lm2:23453](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23453)

- [`audio\dsp\spgramf_set_freq`](../../docs/core_catalog/bindings/audio.lm2#L23477)

  Set the center frequency of the received signal. This is for display purposes only when generating the output image.

  **Call shape [`spgramf_set_freq`](../../docs/core_catalog/bindings/audio.lm2#L23477):**

  ```lm2
  audio\dsp\liquid_dsp\spgramf_set_freq(input__q input__freq)
  ```

  **C implementation:** [spgram.proto.c:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=en#line-295)

  Source: [liquid.h:2247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2247) · [LMX adapter: audio.lm2:23468](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23468) · [liquid.h:2338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2338) · [LMX adapter: audio.lm2:23468](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23468)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ff9e4e38d4ea72a1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:2338 (liquid_dsp: spgramf_set_freq)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2338) · [LMX adapter: audio.lm2:23468](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23468)

- [`audio\dsp\spgramf_set_rate`](../../docs/core_catalog/bindings/audio.lm2#L23490)

  Set the sample rate (frequency) of the received signal. This is for display purposes only when generating the output image.

  **Call shape [`spgramf_set_rate`](../../docs/core_catalog/bindings/audio.lm2#L23490):**

  ```lm2
  audio\dsp\liquid_dsp\spgramf_set_rate(input__q input__rate)
  ```

  **C implementation:** [spgram.proto.c:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=en#line-303)

  Source: [liquid.h:2254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2254) · [LMX adapter: audio.lm2:23481](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23481) · [liquid.h:2338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2338) · [LMX adapter: audio.lm2:23481](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23481)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3b8a2ca2345f2cf1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:2338 (liquid_dsp: spgramf_set_rate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2338) · [LMX adapter: audio.lm2:23481](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23481)

- [`audio\dsp\spgramf_write`](../../docs/core_catalog/bindings/audio.lm2#L23537)

  Write a block of samples to the object, executing internal transform as necessary.

  **Call shape [`spgramf_write`](../../docs/core_catalog/bindings/audio.lm2#L23537):**

  ```lm2
  audio\dsp\liquid_dsp\spgramf_write(input__q input__x input__n)
  ```

  **C implementation:** [spgram.proto.c:396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=en#line-396)

  Source: [liquid.h:2292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2292) · [LMX adapter: audio.lm2:23527](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23527) · [liquid.h:2338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2338) · [LMX adapter: audio.lm2:23527](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23527)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_00b87f64af54de08).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:2338 (liquid_dsp: spgramf_write)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2338) · [LMX adapter: audio.lm2:23527](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23527)

<a id="family-dsp-spwaterfall"></a>
### Spectrum over time

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_nfft`, `_window_len`, `_delay`, `_wtype` | FFT size, window length, sample hop between spectra and window type. |
| `_x`, `_n` | Input samples and block sample count. |
| `_freq`, `_rate` | Center frequency and sample rate used to label the scale. |
| `_base`, `_commands`, `_width`, `_height`, `_time` | Spectrogram-output settings: filename, formatting commands, image size and number of retained time slices. |

- [`audio\dsp\spwaterfallcf_clear`](../../docs/core_catalog/bindings/audio.lm2#L29639)

  Clears the internal state of the object, but not the internal buffer

  **Call shape [`spwaterfallcf_clear`](../../docs/core_catalog/bindings/audio.lm2#L29639):**

  ```lm2
  audio\dsp\liquid_dsp\spwaterfallcf_clear(input__q)
  ```

  **C implementation:** [spwaterfall.proto.c:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=en#line-178)

  Source: [liquid.h:2480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2480) · [LMX adapter: audio.lm2:29633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29633) · [liquid.h:2563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2563) · [LMX adapter: audio.lm2:29633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29633)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_aa695aa70faf842e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:2563 (liquid_dsp: spwaterfallcf_clear)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2563) · [LMX adapter: audio.lm2:29633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29633)

- [`audio\dsp\spwaterfallcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L29619)

  Copy object including all internal objects and state

  **Call shape [`spwaterfallcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L29619):**

  ```lm2
  audio\dsp\liquid_dsp\spwaterfallcf_copy(input__q)
  ```

  **C implementation:** [spwaterfall.proto.c:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=en#line-134)

  Source: [liquid.h:2474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2474) · [LMX adapter: audio.lm2:29613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29613) · [liquid.h:2563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2563) · [LMX adapter: audio.lm2:29613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29613)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_db966a30738ee074).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:2563 (liquid_dsp: spwaterfallcf_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2563) · [LMX adapter: audio.lm2:29613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29613)

- [`audio\dsp\spwaterfallcf_create`](../../docs/core_catalog/bindings/audio.lm2#L24889)

  Create spwaterfall object, fully defined

  **Call shape [`spwaterfallcf_create`](../../docs/core_catalog/bindings/audio.lm2#L24889):**

  ```lm2
  audio\dsp\liquid_dsp\spwaterfallcf_create(input__nfft input__wtype input__window_len input__delay input__time)
  ```

  **C implementation:** [spwaterfall.proto.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=en#line-73)

  Source: [liquid.h:2456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2456) · [LMX adapter: audio.lm2:24877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24877) · [liquid.h:2563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2563) · [LMX adapter: audio.lm2:24877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24877)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_fe1ba1d2fa0d30f1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:2563 (liquid_dsp: spwaterfallcf_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2563) · [LMX adapter: audio.lm2:24877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24877)

- [`audio\dsp\spwaterfallcf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L31006)

  Create default spwaterfall object (Kaiser-Bessel window)

  **Call shape [`spwaterfallcf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L31006):**

  ```lm2
  audio\dsp\liquid_dsp\spwaterfallcf_create_default(input__nfft input__time)
  ```

  **C implementation:** [spwaterfall.proto.c:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=en#line-122)

  Source: [liquid.h:2468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2468) · [LMX adapter: audio.lm2:30999](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30999) · [liquid.h:2563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2563) · [LMX adapter: audio.lm2:30999](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30999)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0a9451a6cc887e07).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:2563 (liquid_dsp: spwaterfallcf_create_default)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2563) · [LMX adapter: audio.lm2:30999](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30999)

- [`audio\dsp\spwaterfallcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L29645)

  Destroy spwaterfall object, freeing all internally-allocated memory

  **Call shape [`spwaterfallcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L29645):**

  ```lm2
  audio\dsp\liquid_dsp\spwaterfallcf_destroy(input__q)
  ```

  **C implementation:** [spwaterfall.proto.c:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=en#line-162)

  Source: [liquid.h:2477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2477) · [LMX adapter: audio.lm2:29633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29633) · [liquid.h:2563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2563) · [LMX adapter: audio.lm2:29633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29633)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_df5458cd22320585).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:2563 (liquid_dsp: spwaterfallcf_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2563) · [LMX adapter: audio.lm2:29633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29633)

- [`audio\dsp\spwaterfallcf_export`](../../docs/core_catalog/bindings/audio.lm2#L23550)

  Export set of files for plotting

  **Call shape [`spwaterfallcf_export`](../../docs/core_catalog/bindings/audio.lm2#L23550):**

  ```lm2
  audio\dsp\liquid_dsp\spwaterfallcf_export(input__q input__base)
  ```

  **C implementation:** [spwaterfall.proto.c:331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=en#line-331)

  Source: [liquid.h:2556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2556) · [LMX adapter: audio.lm2:23542](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23542) · [liquid.h:2563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2563) · [LMX adapter: audio.lm2:23542](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23542)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f8302632e9739349).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:2563 (liquid_dsp: spwaterfallcf_export)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2563) · [LMX adapter: audio.lm2:23542](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23542)

- [`audio\dsp\spwaterfallcf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L29674)

  Get delay between transforms used in spectral estimation

  **Call shape [`spwaterfallcf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L29674):**

  ```lm2
  audio\dsp\liquid_dsp\spwaterfallcf_get_delay(input__q)
  ```

  **C implementation:** [spwaterfall.proto.c:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=en#line-227)

  Source: [liquid.h:2502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2502) · [LMX adapter: audio.lm2:29668](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29668) · [liquid.h:2563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2563) · [LMX adapter: audio.lm2:29668](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29668)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5bccf116635d7b23).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:2563 (liquid_dsp: spwaterfallcf_get_delay)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2563) · [LMX adapter: audio.lm2:29668](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29668)

- [`audio\dsp\spwaterfallcf_get_num_freq`](../../docs/core_catalog/bindings/audio.lm2#L29680)

  Get FFT size (columns in PSD output)

  **Call shape [`spwaterfallcf_get_num_freq`](../../docs/core_catalog/bindings/audio.lm2#L29680):**

  ```lm2
  audio\dsp\liquid_dsp\spwaterfallcf_get_num_freq(input__q)
  ```

  **C implementation:** [spwaterfall.proto.c:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=en#line-209)

  Source: [liquid.h:2493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2493) · [LMX adapter: audio.lm2:29668](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29668) · [liquid.h:2563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2563) · [LMX adapter: audio.lm2:29668](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29668)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_214b82c6796f8fc6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:2563 (liquid_dsp: spwaterfallcf_get_num_freq)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2563) · [LMX adapter: audio.lm2:29668](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29668)

- [`audio\dsp\spwaterfallcf_get_num_samples_total`](../../docs/core_catalog/bindings/audio.lm2#L29702)

  Get number of samples processed since object was created

  **Call shape [`spwaterfallcf_get_num_samples_total`](../../docs/core_catalog/bindings/audio.lm2#L29702):**

  ```lm2
  audio\dsp\liquid_dsp\spwaterfallcf_get_num_samples_total(input__q)
  ```

  **C implementation:** [spwaterfall.proto.c:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=en#line-203)

  Source: [liquid.h:2490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2490) · [LMX adapter: audio.lm2:29696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29696) · [liquid.h:2563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2563) · [LMX adapter: audio.lm2:29696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29696)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_45f4c7fb46b5b621).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:2563 (liquid_dsp: spwaterfallcf_get_num_samples_total)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2563) · [LMX adapter: audio.lm2:29696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29696)

- [`audio\dsp\spwaterfallcf_get_num_time`](../../docs/core_catalog/bindings/audio.lm2#L29686)

  Get number of accumulated FFTs (rows in PSD output)

  **Call shape [`spwaterfallcf_get_num_time`](../../docs/core_catalog/bindings/audio.lm2#L29686):**

  ```lm2
  audio\dsp\liquid_dsp\spwaterfallcf_get_num_time(input__q)
  ```

  **C implementation:** [spwaterfall.proto.c:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=en#line-215)

  Source: [liquid.h:2496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2496) · [LMX adapter: audio.lm2:29668](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29668) · [liquid.h:2563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2563) · [LMX adapter: audio.lm2:29668](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29668)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2ff4b52f349bbe3f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:2563 (liquid_dsp: spwaterfallcf_get_num_time)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2563) · [LMX adapter: audio.lm2:29668](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29668)

- [`audio\dsp\spwaterfallcf_get_psd`](../../docs/core_catalog/bindings/audio.lm2#L29629)

  Get power spectral density (PSD), size: nfft x time

  **Call shape [`spwaterfallcf_get_psd`](../../docs/core_catalog/bindings/audio.lm2#L29629):**

  ```lm2
  audio\dsp\liquid_dsp\spwaterfallcf_get_psd(input__q)
  ```

  **C implementation:** [spwaterfall.proto.c:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=en#line-239)

  Source: [liquid.h:2508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2508) · [LMX adapter: audio.lm2:29623](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29623) · [liquid.h:2563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2563) · [LMX adapter: audio.lm2:29623](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29623)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_25b128b1b174af49).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:2563 (liquid_dsp: spwaterfallcf_get_psd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2563) · [LMX adapter: audio.lm2:29623](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29623)

- [`audio\dsp\spwaterfallcf_get_window_len`](../../docs/core_catalog/bindings/audio.lm2#L29692)

  Get window length used in spectral estimation

  **Call shape [`spwaterfallcf_get_window_len`](../../docs/core_catalog/bindings/audio.lm2#L29692):**

  ```lm2
  audio\dsp\liquid_dsp\spwaterfallcf_get_window_len(input__q)
  ```

  **C implementation:** [spwaterfall.proto.c:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=en#line-221)

  Source: [liquid.h:2499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2499) · [LMX adapter: audio.lm2:29668](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29668) · [liquid.h:2563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2563) · [LMX adapter: audio.lm2:29668](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29668)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a23fc6ae1c0ed948).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Window function](https://en.wikipedia.org/wiki/Window_function) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:2563 (liquid_dsp: spwaterfallcf_get_window_len)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2563) · [LMX adapter: audio.lm2:29668](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29668)

- [`audio\dsp\spwaterfallcf_get_wtype`](../../docs/core_catalog/bindings/audio.lm2#L29651)

  Get window type used in spectral estimation

  **Call shape [`spwaterfallcf_get_wtype`](../../docs/core_catalog/bindings/audio.lm2#L29651):**

  ```lm2
  audio\dsp\liquid_dsp\spwaterfallcf_get_wtype(input__q)
  ```

  **C implementation:** [spwaterfall.proto.c:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=en#line-233)

  Source: [liquid.h:2505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2505) · [LMX adapter: audio.lm2:29633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29633) · [liquid.h:2563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2563) · [LMX adapter: audio.lm2:29633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29633)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_bfb3946a6e919f71).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:2563 (liquid_dsp: spwaterfallcf_get_wtype)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2563) · [LMX adapter: audio.lm2:29633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29633)

- [`audio\dsp\spwaterfallcf_print`](../../docs/core_catalog/bindings/audio.lm2#L29657)

  Print internal state of the object to stdout

  **Call shape [`spwaterfallcf_print`](../../docs/core_catalog/bindings/audio.lm2#L29657):**

  ```lm2
  audio\dsp\liquid_dsp\spwaterfallcf_print(input__q)
  ```

  **C implementation:** [spwaterfall.proto.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=en#line-196)

  Source: [liquid.h:2487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2487) · [LMX adapter: audio.lm2:29633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29633) · [liquid.h:2563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2563) · [LMX adapter: audio.lm2:29633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29633)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ab556dbfac7d0e64).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:2563 (liquid_dsp: spwaterfallcf_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2563) · [LMX adapter: audio.lm2:29633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29633)

- [`audio\dsp\spwaterfallcf_push`](../../docs/core_catalog/bindings/audio.lm2#L23602)

  Push a single sample into the object, executing internal transform as necessary.

  **Call shape [`spwaterfallcf_push`](../../docs/core_catalog/bindings/audio.lm2#L23602):**

  ```lm2
  audio\dsp\liquid_dsp\spwaterfallcf_push(input__q input__x)
  ```

  **C implementation:** [spwaterfall.proto.c:302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=en#line-302)

  Source: [liquid.h:2540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2540) · [LMX adapter: audio.lm2:23594](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23594) · [liquid.h:2563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2563) · [LMX adapter: audio.lm2:23594](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23594)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_597a80c52dbf4348).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:2563 (liquid_dsp: spwaterfallcf_push)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2563) · [LMX adapter: audio.lm2:23594](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23594)

- [`audio\dsp\spwaterfallcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L29664)

  Reset the object to its original state completely. This effectively executes the clear() method and then resets the internal buffer

  **Call shape [`spwaterfallcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L29664):**

  ```lm2
  audio\dsp\liquid_dsp\spwaterfallcf_reset(input__q)
  ```

  **C implementation:** [spwaterfall.proto.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=en#line-187)

  Source: [liquid.h:2483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2483) · [LMX adapter: audio.lm2:29633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29633) · [liquid.h:2563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2563) · [LMX adapter: audio.lm2:29633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29633)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a702741dc04d2a8a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:2563 (liquid_dsp: spwaterfallcf_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2563) · [LMX adapter: audio.lm2:29633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29633)

- [`audio\dsp\spwaterfallcf_set_commands`](../../docs/core_catalog/bindings/audio.lm2#L23562)

  Set commands for executing directly before 'plot' statement.

  **Call shape [`spwaterfallcf_set_commands`](../../docs/core_catalog/bindings/audio.lm2#L23562):**

  ```lm2
  audio\dsp\liquid_dsp\spwaterfallcf_set_commands(input__q input__commands)
  ```

  **C implementation:** [spwaterfall.proto.c:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=en#line-275)

  Source: [liquid.h:2534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2534) · [LMX adapter: audio.lm2:23554](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23554) · [liquid.h:2563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2563) · [LMX adapter: audio.lm2:23554](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23554)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d5bd0548b7b31bd3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:2563 (liquid_dsp: spwaterfallcf_set_commands)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2563) · [LMX adapter: audio.lm2:23554](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23554)

- [`audio\dsp\spwaterfallcf_set_dims`](../../docs/core_catalog/bindings/audio.lm2#L23631)

  Set the canvas size. This is for display purposes only when generating the output image.

  **Call shape [`spwaterfallcf_set_dims`](../../docs/core_catalog/bindings/audio.lm2#L23631):**

  ```lm2
  audio\dsp\liquid_dsp\spwaterfallcf_set_dims(input__q input__width input__height)
  ```

  **C implementation:** [spwaterfall.proto.c:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=en#line-265)

  Source: [liquid.h:2525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2525) · [LMX adapter: audio.lm2:23622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23622) · [liquid.h:2563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2563) · [LMX adapter: audio.lm2:23622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23622)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3184edecb43f0192).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:2563 (liquid_dsp: spwaterfallcf_set_dims)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2563) · [LMX adapter: audio.lm2:23622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23622)

- [`audio\dsp\spwaterfallcf_set_freq`](../../docs/core_catalog/bindings/audio.lm2#L23576)

  Set the center frequency of the received signal. This is for display purposes only when generating the output image.

  **Call shape [`spwaterfallcf_set_freq`](../../docs/core_catalog/bindings/audio.lm2#L23576):**

  ```lm2
  audio\dsp\liquid_dsp\spwaterfallcf_set_freq(input__q input__freq)
  ```

  **C implementation:** [spwaterfall.proto.c:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=en#line-245)

  Source: [liquid.h:2511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2511) · [LMX adapter: audio.lm2:23567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23567) · [liquid.h:2563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2563) · [LMX adapter: audio.lm2:23567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23567)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1418d7612d579519).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:2563 (liquid_dsp: spwaterfallcf_set_freq)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2563) · [LMX adapter: audio.lm2:23567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23567)

- [`audio\dsp\spwaterfallcf_set_rate`](../../docs/core_catalog/bindings/audio.lm2#L23589)

  Set the sample rate (frequency) of the received signal. This is for display purposes only when generating the output image.

  **Call shape [`spwaterfallcf_set_rate`](../../docs/core_catalog/bindings/audio.lm2#L23589):**

  ```lm2
  audio\dsp\liquid_dsp\spwaterfallcf_set_rate(input__q input__rate)
  ```

  **C implementation:** [spwaterfall.proto.c:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=en#line-253)

  Source: [liquid.h:2518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2518) · [LMX adapter: audio.lm2:23580](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23580) · [liquid.h:2563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2563) · [LMX adapter: audio.lm2:23580](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23580)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c3d035ff1c452fab).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:2563 (liquid_dsp: spwaterfallcf_set_rate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2563) · [LMX adapter: audio.lm2:23580](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23580)

- [`audio\dsp\spwaterfallcf_write`](../../docs/core_catalog/bindings/audio.lm2#L23617)

  Write a block of samples to the object, executing internal transform as necessary.

  **Call shape [`spwaterfallcf_write`](../../docs/core_catalog/bindings/audio.lm2#L23617):**

  ```lm2
  audio\dsp\liquid_dsp\spwaterfallcf_write(input__q input__x input__n)
  ```

  **C implementation:** [spwaterfall.proto.c:317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=en#line-317)

  Source: [liquid.h:2547](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2547) · [LMX adapter: audio.lm2:23607](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23607) · [liquid.h:2563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2563) · [LMX adapter: audio.lm2:23607](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23607)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_90c997c5d9dc5835).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:2563 (liquid_dsp: spwaterfallcf_write)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2563) · [LMX adapter: audio.lm2:23607](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23607)

- [`audio\dsp\spwaterfallf_clear`](../../docs/core_catalog/bindings/audio.lm2#L29733)

  Clears the internal state of the object, but not the internal buffer

  **Call shape [`spwaterfallf_clear`](../../docs/core_catalog/bindings/audio.lm2#L29733):**

  ```lm2
  audio\dsp\liquid_dsp\spwaterfallf_clear(input__q)
  ```

  **C implementation:** [spwaterfall.proto.c:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=en#line-178)

  Source: [liquid.h:2480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2480) · [LMX adapter: audio.lm2:29727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29727) · [liquid.h:2568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2568) · [LMX adapter: audio.lm2:29727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29727)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_eaf57cd9984a5bd7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:2568 (liquid_dsp: spwaterfallf_clear)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2568) · [LMX adapter: audio.lm2:29727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29727)

- [`audio\dsp\spwaterfallf_copy`](../../docs/core_catalog/bindings/audio.lm2#L29713)

  Copy object including all internal objects and state

  **Call shape [`spwaterfallf_copy`](../../docs/core_catalog/bindings/audio.lm2#L29713):**

  ```lm2
  audio\dsp\liquid_dsp\spwaterfallf_copy(input__q)
  ```

  **C implementation:** [spwaterfall.proto.c:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=en#line-134)

  Source: [liquid.h:2474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2474) · [LMX adapter: audio.lm2:29707](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29707) · [liquid.h:2568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2568) · [LMX adapter: audio.lm2:29707](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29707)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_07e32b6cd61376d8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:2568 (liquid_dsp: spwaterfallf_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2568) · [LMX adapter: audio.lm2:29707](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29707)

- [`audio\dsp\spwaterfallf_create`](../../docs/core_catalog/bindings/audio.lm2#L24905)

  Create spwaterfall object, fully defined

  **Call shape [`spwaterfallf_create`](../../docs/core_catalog/bindings/audio.lm2#L24905):**

  ```lm2
  audio\dsp\liquid_dsp\spwaterfallf_create(input__nfft input__wtype input__window_len input__delay input__time)
  ```

  **C implementation:** [spwaterfall.proto.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=en#line-73)

  Source: [liquid.h:2456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2456) · [LMX adapter: audio.lm2:24893](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24893) · [liquid.h:2568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2568) · [LMX adapter: audio.lm2:24893](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24893)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_65971249dcc76731).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:2568 (liquid_dsp: spwaterfallf_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2568) · [LMX adapter: audio.lm2:24893](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24893)

- [`audio\dsp\spwaterfallf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L31017)

  Create default spwaterfall object (Kaiser-Bessel window)

  **Call shape [`spwaterfallf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L31017):**

  ```lm2
  audio\dsp\liquid_dsp\spwaterfallf_create_default(input__nfft input__time)
  ```

  **C implementation:** [spwaterfall.proto.c:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=en#line-122)

  Source: [liquid.h:2468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2468) · [LMX adapter: audio.lm2:31010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31010) · [liquid.h:2568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2568) · [LMX adapter: audio.lm2:31010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31010)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_354a93103c6175f2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:2568 (liquid_dsp: spwaterfallf_create_default)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2568) · [LMX adapter: audio.lm2:31010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31010)

- [`audio\dsp\spwaterfallf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L29739)

  Destroy spwaterfall object, freeing all internally-allocated memory

  **Call shape [`spwaterfallf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L29739):**

  ```lm2
  audio\dsp\liquid_dsp\spwaterfallf_destroy(input__q)
  ```

  **C implementation:** [spwaterfall.proto.c:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=en#line-162)

  Source: [liquid.h:2477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2477) · [LMX adapter: audio.lm2:29727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29727) · [liquid.h:2568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2568) · [LMX adapter: audio.lm2:29727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29727)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c45ca892b61a4c38).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:2568 (liquid_dsp: spwaterfallf_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2568) · [LMX adapter: audio.lm2:29727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29727)

- [`audio\dsp\spwaterfallf_export`](../../docs/core_catalog/bindings/audio.lm2#L23644)

  Export set of files for plotting

  **Call shape [`spwaterfallf_export`](../../docs/core_catalog/bindings/audio.lm2#L23644):**

  ```lm2
  audio\dsp\liquid_dsp\spwaterfallf_export(input__q input__base)
  ```

  **C implementation:** [spwaterfall.proto.c:331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=en#line-331)

  Source: [liquid.h:2556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2556) · [LMX adapter: audio.lm2:23636](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23636) · [liquid.h:2568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2568) · [LMX adapter: audio.lm2:23636](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23636)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d1826826a9e04553).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:2568 (liquid_dsp: spwaterfallf_export)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2568) · [LMX adapter: audio.lm2:23636](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23636)

- [`audio\dsp\spwaterfallf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L29768)

  Get delay between transforms used in spectral estimation

  **Call shape [`spwaterfallf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L29768):**

  ```lm2
  audio\dsp\liquid_dsp\spwaterfallf_get_delay(input__q)
  ```

  **C implementation:** [spwaterfall.proto.c:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=en#line-227)

  Source: [liquid.h:2502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2502) · [LMX adapter: audio.lm2:29762](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29762) · [liquid.h:2568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2568) · [LMX adapter: audio.lm2:29762](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29762)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2ad83922a0057e6d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:2568 (liquid_dsp: spwaterfallf_get_delay)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2568) · [LMX adapter: audio.lm2:29762](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29762)

- [`audio\dsp\spwaterfallf_get_num_freq`](../../docs/core_catalog/bindings/audio.lm2#L29774)

  Get FFT size (columns in PSD output)

  **Call shape [`spwaterfallf_get_num_freq`](../../docs/core_catalog/bindings/audio.lm2#L29774):**

  ```lm2
  audio\dsp\liquid_dsp\spwaterfallf_get_num_freq(input__q)
  ```

  <a id="worked-capi_b0db5670f139b53f"></a>
  **LMX example · `spwaterfallf_get_num_freq`**

  Compare the result of `spwaterfallf_get_num_freq` with a threshold of 16, including the boundary.

  ```lm2
  measured :uint audio\dsp\liquid_dsp\spwaterfallf_get_num_freq(_q)
  atLeast16 :int (measured >= 16)
  ```

  The test is false for 15 and true for 16. The measured value remains available.

  **C implementation:** [spwaterfall.proto.c:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=en#line-209)

  Source: [liquid.h:2493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2493) · [LMX adapter: audio.lm2:29762](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29762) · [liquid.h:2568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2568) · [LMX adapter: audio.lm2:29762](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29762)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b0db5670f139b53f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:2568 (liquid_dsp: spwaterfallf_get_num_freq)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2568) · [LMX adapter: audio.lm2:29762](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29762)

- [`audio\dsp\spwaterfallf_get_num_samples_total`](../../docs/core_catalog/bindings/audio.lm2#L29796)

  Get number of samples processed since object was created

  **Call shape [`spwaterfallf_get_num_samples_total`](../../docs/core_catalog/bindings/audio.lm2#L29796):**

  ```lm2
  audio\dsp\liquid_dsp\spwaterfallf_get_num_samples_total(input__q)
  ```

  **C implementation:** [spwaterfall.proto.c:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=en#line-203)

  Source: [liquid.h:2490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2490) · [LMX adapter: audio.lm2:29790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29790) · [liquid.h:2568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2568) · [LMX adapter: audio.lm2:29790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29790)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_09bce4a3982425ab).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:2568 (liquid_dsp: spwaterfallf_get_num_samples_total)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2568) · [LMX adapter: audio.lm2:29790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29790)

- [`audio\dsp\spwaterfallf_get_num_time`](../../docs/core_catalog/bindings/audio.lm2#L29780)

  Get number of accumulated FFTs (rows in PSD output)

  **Call shape [`spwaterfallf_get_num_time`](../../docs/core_catalog/bindings/audio.lm2#L29780):**

  ```lm2
  audio\dsp\liquid_dsp\spwaterfallf_get_num_time(input__q)
  ```

  **C implementation:** [spwaterfall.proto.c:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=en#line-215)

  Source: [liquid.h:2496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2496) · [LMX adapter: audio.lm2:29762](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29762) · [liquid.h:2568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2568) · [LMX adapter: audio.lm2:29762](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29762)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6da609505bda31e1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:2568 (liquid_dsp: spwaterfallf_get_num_time)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2568) · [LMX adapter: audio.lm2:29762](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29762)

- [`audio\dsp\spwaterfallf_get_psd`](../../docs/core_catalog/bindings/audio.lm2#L29723)

  Get power spectral density (PSD), size: nfft x time

  **Call shape [`spwaterfallf_get_psd`](../../docs/core_catalog/bindings/audio.lm2#L29723):**

  ```lm2
  audio\dsp\liquid_dsp\spwaterfallf_get_psd(input__q)
  ```

  **C implementation:** [spwaterfall.proto.c:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=en#line-239)

  Source: [liquid.h:2508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2508) · [LMX adapter: audio.lm2:29717](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29717) · [liquid.h:2568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2568) · [LMX adapter: audio.lm2:29717](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29717)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2cdf5b58ceaea65d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:2568 (liquid_dsp: spwaterfallf_get_psd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2568) · [LMX adapter: audio.lm2:29717](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29717)

- [`audio\dsp\spwaterfallf_get_window_len`](../../docs/core_catalog/bindings/audio.lm2#L29786)

  Get window length used in spectral estimation

  **Call shape [`spwaterfallf_get_window_len`](../../docs/core_catalog/bindings/audio.lm2#L29786):**

  ```lm2
  audio\dsp\liquid_dsp\spwaterfallf_get_window_len(input__q)
  ```

  **C implementation:** [spwaterfall.proto.c:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=en#line-221)

  Source: [liquid.h:2499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2499) · [LMX adapter: audio.lm2:29762](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29762) · [liquid.h:2568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2568) · [LMX adapter: audio.lm2:29762](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29762)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6ab6cd14982b15cd).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Window function](https://en.wikipedia.org/wiki/Window_function) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:2568 (liquid_dsp: spwaterfallf_get_window_len)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2568) · [LMX adapter: audio.lm2:29762](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29762)

- [`audio\dsp\spwaterfallf_get_wtype`](../../docs/core_catalog/bindings/audio.lm2#L29745)

  Get window type used in spectral estimation

  **Call shape [`spwaterfallf_get_wtype`](../../docs/core_catalog/bindings/audio.lm2#L29745):**

  ```lm2
  audio\dsp\liquid_dsp\spwaterfallf_get_wtype(input__q)
  ```

  **C implementation:** [spwaterfall.proto.c:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=en#line-233)

  Source: [liquid.h:2505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2505) · [LMX adapter: audio.lm2:29727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29727) · [liquid.h:2568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2568) · [LMX adapter: audio.lm2:29727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29727)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f2f5c75a3f6bc867).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:2568 (liquid_dsp: spwaterfallf_get_wtype)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2568) · [LMX adapter: audio.lm2:29727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29727)

- [`audio\dsp\spwaterfallf_print`](../../docs/core_catalog/bindings/audio.lm2#L29751)

  Print internal state of the object to stdout

  **Call shape [`spwaterfallf_print`](../../docs/core_catalog/bindings/audio.lm2#L29751):**

  ```lm2
  audio\dsp\liquid_dsp\spwaterfallf_print(input__q)
  ```

  **C implementation:** [spwaterfall.proto.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=en#line-196)

  Source: [liquid.h:2487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2487) · [LMX adapter: audio.lm2:29727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29727) · [liquid.h:2568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2568) · [LMX adapter: audio.lm2:29727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29727)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2067373f1d8bf1ba).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:2568 (liquid_dsp: spwaterfallf_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2568) · [LMX adapter: audio.lm2:29727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29727)

- [`audio\dsp\spwaterfallf_push`](../../docs/core_catalog/bindings/audio.lm2#L23695)

  Push a single sample into the object, executing internal transform as necessary.

  **Call shape [`spwaterfallf_push`](../../docs/core_catalog/bindings/audio.lm2#L23695):**

  ```lm2
  audio\dsp\liquid_dsp\spwaterfallf_push(input__q input__x)
  ```

  **C implementation:** [spwaterfall.proto.c:302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=en#line-302)

  Source: [liquid.h:2540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2540) · [LMX adapter: audio.lm2:23687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23687) · [liquid.h:2568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2568) · [LMX adapter: audio.lm2:23687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23687)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_94193981ade9ddcf).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:2568 (liquid_dsp: spwaterfallf_push)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2568) · [LMX adapter: audio.lm2:23687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23687)

- [`audio\dsp\spwaterfallf_reset`](../../docs/core_catalog/bindings/audio.lm2#L29758)

  Reset the object to its original state completely. This effectively executes the clear() method and then resets the internal buffer

  **Call shape [`spwaterfallf_reset`](../../docs/core_catalog/bindings/audio.lm2#L29758):**

  ```lm2
  audio\dsp\liquid_dsp\spwaterfallf_reset(input__q)
  ```

  **C implementation:** [spwaterfall.proto.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=en#line-187)

  Source: [liquid.h:2483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2483) · [LMX adapter: audio.lm2:29727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29727) · [liquid.h:2568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2568) · [LMX adapter: audio.lm2:29727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29727)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_992f9b298fbb7144).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:2568 (liquid_dsp: spwaterfallf_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2568) · [LMX adapter: audio.lm2:29727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29727)

- [`audio\dsp\spwaterfallf_set_commands`](../../docs/core_catalog/bindings/audio.lm2#L23656)

  Set commands for executing directly before 'plot' statement.

  **Call shape [`spwaterfallf_set_commands`](../../docs/core_catalog/bindings/audio.lm2#L23656):**

  ```lm2
  audio\dsp\liquid_dsp\spwaterfallf_set_commands(input__q input__commands)
  ```

  **C implementation:** [spwaterfall.proto.c:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=en#line-275)

  Source: [liquid.h:2534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2534) · [LMX adapter: audio.lm2:23648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23648) · [liquid.h:2568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2568) · [LMX adapter: audio.lm2:23648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23648)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ac940a2fcb0c658c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:2568 (liquid_dsp: spwaterfallf_set_commands)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2568) · [LMX adapter: audio.lm2:23648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23648)

- [`audio\dsp\spwaterfallf_set_dims`](../../docs/core_catalog/bindings/audio.lm2#L23724)

  Set the canvas size. This is for display purposes only when generating the output image.

  **Call shape [`spwaterfallf_set_dims`](../../docs/core_catalog/bindings/audio.lm2#L23724):**

  ```lm2
  audio\dsp\liquid_dsp\spwaterfallf_set_dims(input__q input__width input__height)
  ```

  **C implementation:** [spwaterfall.proto.c:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=en#line-265)

  Source: [liquid.h:2525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2525) · [LMX adapter: audio.lm2:23715](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23715) · [liquid.h:2568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2568) · [LMX adapter: audio.lm2:23715](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23715)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_849244f5dd243a73).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:2568 (liquid_dsp: spwaterfallf_set_dims)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2568) · [LMX adapter: audio.lm2:23715](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23715)

- [`audio\dsp\spwaterfallf_set_freq`](../../docs/core_catalog/bindings/audio.lm2#L23670)

  Set the center frequency of the received signal. This is for display purposes only when generating the output image.

  **Call shape [`spwaterfallf_set_freq`](../../docs/core_catalog/bindings/audio.lm2#L23670):**

  ```lm2
  audio\dsp\liquid_dsp\spwaterfallf_set_freq(input__q input__freq)
  ```

  **C implementation:** [spwaterfall.proto.c:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=en#line-245)

  Source: [liquid.h:2511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2511) · [LMX adapter: audio.lm2:23661](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23661) · [liquid.h:2568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2568) · [LMX adapter: audio.lm2:23661](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23661)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e29a38e6b1fefab0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:2568 (liquid_dsp: spwaterfallf_set_freq)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2568) · [LMX adapter: audio.lm2:23661](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23661)

- [`audio\dsp\spwaterfallf_set_rate`](../../docs/core_catalog/bindings/audio.lm2#L23683)

  Set the sample rate (frequency) of the received signal. This is for display purposes only when generating the output image.

  **Call shape [`spwaterfallf_set_rate`](../../docs/core_catalog/bindings/audio.lm2#L23683):**

  ```lm2
  audio\dsp\liquid_dsp\spwaterfallf_set_rate(input__q input__rate)
  ```

  **C implementation:** [spwaterfall.proto.c:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=en#line-253)

  Source: [liquid.h:2518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2518) · [LMX adapter: audio.lm2:23674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23674) · [liquid.h:2568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2568) · [LMX adapter: audio.lm2:23674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23674)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5c632846911db041).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:2568 (liquid_dsp: spwaterfallf_set_rate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2568) · [LMX adapter: audio.lm2:23674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23674)

- [`audio\dsp\spwaterfallf_write`](../../docs/core_catalog/bindings/audio.lm2#L23710)

  Write a block of samples to the object, executing internal transform as necessary.

  **Call shape [`spwaterfallf_write`](../../docs/core_catalog/bindings/audio.lm2#L23710):**

  ```lm2
  audio\dsp\liquid_dsp\spwaterfallf_write(input__q input__x input__n)
  ```

  **C implementation:** [spwaterfall.proto.c:317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=en#line-317)

  Source: [liquid.h:2547](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2547) · [LMX adapter: audio.lm2:23700](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23700) · [liquid.h:2568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2568) · [LMX adapter: audio.lm2:23700](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23700)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_44c9f9f77d924e18).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:2568 (liquid_dsp: spwaterfallf_write)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2568) · [LMX adapter: audio.lm2:23700](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23700)

[All operator groups](../operators.en.md) · [Signal processing](audio-dsp.en.md)
